#!/usr/bin/env python3
"""record_revision.py — 为 docs/wiki/pages/<page>.md 写入一条修订记录。

产出:
  1. docs/wiki/history/<page>.jsonl        (per-page 索引，JSONL 格式，flock 保护；分桶时为 history/<bucket>/<page>.jsonl)
  2. docs/wiki/recent.lite.jsonl           (轻量全局修订日志，滚动窗口，不含 diff)
  3. docs/wiki/recent.diff.jsonl           (仅 page + rev_id + diff，滚动窗口)
  4. logs/recent/recent.lite.{N}.jsonl / .diff.{N}.jsonl  (归档)

rev_id 格式（v2）: base62(sha256[:6])；v0 格式: YYYYMMDD-HHMMSS-<sha256[:6]>
"""
from __future__ import annotations
import argparse, difflib, fcntl, hashlib, json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path
from page_utils import get_wiki_root, get_public, get_pages, get_history, get_logs_recent, find_page_file

_MEMEX  = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PUBLIC  = get_public(WIKI_ROOT)
PAGES   = get_pages(WIKI_ROOT)
HIST    = get_history(WIKI_ROOT)
RECENT_LITE = PUBLIC / "recent.lite.jsonl"
RECENT_DIFF = PUBLIC / "recent.diff.jsonl"
LOG_DIR = get_logs_recent(WIKI_ROOT)
LOCK    = LOG_DIR / "recent.lock"

WINDOW_SIZE    = 1000   # 每条 recent 文件最多保留行数
ARCHIVE_BATCH  = 500    # 超出后一次归档最旧的条数

HIST_MAX_BYTES     = 20 * 1024 * 1024   # history 文件超过 20 MB 触发归档
HIST_ARCHIVE_BATCH = 50                  # 每次归档最旧的 50 条

# ── v2 line-hash 常量 ─────────────────────────────────────────────────────────
_BASE62    = '0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
MIN_HASH_LEN  = 6
SNAP_INTERVAL = 26   # 每 26 个 delta 插入一个 snap


def _hash_bucket(h: str) -> str:
    return h[0] + format(_BASE62.index(h[1]) % 16, 'x')


def _hex_to_base62(hex_str: str) -> str:
    n = int(hex_str, 16)
    chars = []
    while n:
        chars.append(_BASE62[n % 62])
        n //= 62
    return ''.join(reversed(chars))


def _base62_id(sha256_hex: str) -> str:
    return _hex_to_base62(sha256_hex)[:6]


def _load_registries(line_index_dir: Path) -> dict[str, dict[str, str]]:
    regs: dict[str, dict[str, str]] = {}
    for f in sorted(line_index_dir.glob("*.jsonl")):
        bucket: dict[str, str] = {}
        for raw in f.read_text(encoding="utf-8").splitlines():
            raw = raw.strip()
            if raw:
                entry = json.loads(raw)
                bucket[entry["h"]] = entry["l"]
        regs[f.stem] = bucket
    return regs


def _resolve_line(h: str, regs: dict[str, dict[str, str]]) -> str:
    return regs.get(_hash_bucket(h), {}).get(h, "")


def _line_hash(line: str, regs: dict[str, dict[str, str]]) -> str:
    full   = hashlib.sha256(line.encode("utf-8")).hexdigest()
    b62    = _hex_to_base62(full)
    bucket = _hash_bucket(b62)
    reg    = regs.setdefault(bucket, {})
    for length in range(MIN_HASH_LEN, 17):
        h = b62[:length]
        if h not in reg or reg[h] == line:
            reg[h] = line
            return h
    raise RuntimeError(f"16位仍有碰撞: {line[:60]}")


def _compute_delta(parent_ln: list[str], current_ln: list[str]) -> list[list]:
    import difflib as _dl
    sm = _dl.SequenceMatcher(None, parent_ln, current_ln)
    ops = []
    for tag, i1, i2, j1, j2 in reversed(sm.get_opcodes()):
        if tag == "equal":
            continue
        if tag in ("delete", "replace"):
            for k in reversed(range(i1, i2)):
                ops.append(["del", k])
        if tag in ("insert", "replace"):
            for k in reversed(range(j1, j2)):
                ops.append(["ins", i1, current_ln[k]])
    return ops


def _apply_delta(ln: list[str], dl: list[list]) -> list[str]:
    result = list(ln)
    for op in dl:
        if op[0] == "del":
            del result[op[1]]
        elif op[0] == "ins":
            result.insert(op[1], op[2])
    return result


def _diff(old: str, new: str, context: int = 2) -> list[list[str]]:
    """行级 unified diff，返回 [["+"/"-"/" ", line], ...] 去掉 @@/---/+++ 头。"""
    chunks = []
    for line in difflib.unified_diff(
        old.splitlines(keepends=True),
        new.splitlines(keepends=True),
        n=context,
    ):
        if line.startswith(("--- ", "+++ ", "@@ ")):
            continue
        op = line[0] if line else " "
        text = line[1:].rstrip("\n") if line else ""
        chunks.append([op, text])
    return chunks


def _extract_label(content: str) -> str | None:
    """从页面 frontmatter 中提取 label 字段；无则返回 None。"""
    if not content.startswith("---"):
        return None
    end = content.find("\n---", 3)
    if end == -1:
        return None
    fm = content[3:end]
    m = re.search(r"^label:\s*['\"]?(.+?)['\"]?\s*$", fm, re.MULTILINE)
    return m.group(1).strip() if m else None


def _iso(dt: datetime) -> str:
    s = dt.strftime("%Y-%m-%dT%H:%M:%S%z")
    return s[:-2] + ":" + s[-2:] if not s.endswith("Z") else s


def _read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line:
            try:
                entries.append(json.loads(line))
            except json.JSONDecodeError:
                pass
    return entries


def _rotate_history(page: str, entries: list[dict], file_size: int,
                    page_jsonl: Path) -> tuple[list[dict], bool]:
    """Size-based rotation: archive oldest entries when file exceeds HIST_MAX_BYTES."""
    if not entries or file_size <= HIST_MAX_BYTES:
        return entries, False

    bucket_dir = page_jsonl.parent
    avg_bytes  = file_size / len(entries)
    batch_size = max(1, min(HIST_ARCHIVE_BATCH, int(HIST_MAX_BYTES / avg_bytes)))
    did_rotate = False

    while entries and len(entries) * avg_bytes > HIST_MAX_BYTES:
        batch   = entries[:batch_size]
        entries = entries[batch_size:]
        nums = [int(p.stem.rsplit(".", 1)[1])
                for p in bucket_dir.glob(f"{page}.*.jsonl")
                if p.stem.rsplit(".", 1)[1].isdigit()]
        n = max(nums) + 1 if nums else 1
        archive = bucket_dir / f"{page}.{n}.jsonl"
        archive.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in batch) + "\n",
            encoding="utf-8")
        print(f"  [hist-archive] {len(batch)} entries → history/{archive.relative_to(bucket_dir.parent)}")
        did_rotate = True

    return entries, did_rotate


def _rotate_all(lite_entries: list[dict], diff_entries: list[dict],
                log_dir: Path) -> tuple[list[dict], list[dict]]:
    """超出窗口大小则归档最旧的一批，返回修剪后的列表。"""
    if len(lite_entries) <= WINDOW_SIZE:
        return lite_entries, diff_entries

    batch_lite = lite_entries[:ARCHIVE_BATCH]
    batch_diff = diff_entries[:ARCHIVE_BATCH]
    lite_entries = lite_entries[ARCHIVE_BATCH:]
    diff_entries = diff_entries[ARCHIVE_BATCH:]

    log_dir.mkdir(parents=True, exist_ok=True)
    nums = [int(p.stem.rsplit(".", 1)[1])
            for p in log_dir.glob("recent.*.jsonl")
            if p.stem.rsplit(".", 1)[1].isdigit()]
    n = max(nums) + 1 if nums else 1

    for filename, batch in [(f"recent.lite.{n}.jsonl", batch_lite),
                             (f"recent.diff.{n}.jsonl", batch_diff)]:
        (log_dir / filename).write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in batch) + "\n",
            encoding="utf-8")
    print(f"  [archive] {len(batch_lite)} entries → logs/recent/recent.*.{n}.jsonl")
    return lite_entries, diff_entries


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("page", help="slug（不含 .md）")
    ap.add_argument("--summary", default="")
    ap.add_argument("--author", default="butler")
    ap.add_argument("--action", default="edit", choices=["edit", "delete"])
    ap.add_argument("--timestamp", default=None, help="ISO 时间（默认现在）")
    ap.add_argument("--format", default="v2", choices=["v0", "v2"],
                    help="history 写入格式（默认 v2 line-hash）")
    ap.add_argument("--public", default=None,
                    help="docs/wiki 目录（默认 $WIKI_ROOT/docs/wiki 或 cwd/docs/wiki）")
    ap.add_argument("--line-index-dir", default=None,
                    help="line_index 目录（默认 <public>/line_index）")
    args = ap.parse_args()

    # 路径解析：--public 覆盖默认 PUBLIC，其他路径随之联动
    public      = Path(args.public) if args.public else PUBLIC
    pages_dir   = public / "pages"
    hist_dir    = public / "history"
    recent_lite = public / "recent.lite.jsonl"
    recent_diff = public / "recent.diff.jsonl"
    log_dir     = get_logs_recent(WIKI_ROOT)
    lock_file   = log_dir / "recent.lock"
    line_index  = Path(args.line_index_dir) if args.line_index_dir else public / "line_index"

    page = args.page
    src  = find_page_file(page, pages_dir)
    if src is None:
        print(f"✗ 页面不存在: {page}", file=sys.stderr)
        return 1

    content = src.read_text(encoding="utf-8")
    sha     = hashlib.sha256(content.encode("utf-8")).hexdigest()

    if args.timestamp:
        now = datetime.fromisoformat(args.timestamp)
        if now.tzinfo is None:
            now = now.replace(tzinfo=timezone.utc)
        now = now.astimezone(timezone.utc)
    else:
        now = datetime.now(timezone.utc)

    rev_id = f"{now.strftime('%Y%m%d-%H%M%S')}-{sha[:6]}"
    ts_iso = _iso(now)

    # ── per-page history（flock 排他锁，防并发覆写）────────────────────────────
    hist_dir.mkdir(exist_ok=True)
    rel        = src.relative_to(pages_dir)
    page_jsonl = hist_dir / rel.with_suffix(".jsonl")
    page_jsonl.parent.mkdir(parents=True, exist_ok=True)

    file_size = page_jsonl.stat().st_size if page_jsonl.exists() else 0
    with page_jsonl.open("a+", encoding="utf-8") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        fh.seek(0)
        lines = [l for l in fh.read().splitlines() if l.strip()]
        entries = []
        for l in lines:
            try:
                entries.append(json.loads(l))
            except json.JSONDecodeError:
                pass

        is_v2 = args.format == "v2"
        last  = entries[-1] if entries else None

        # dedup check
        if is_v2:
            if last and last.get("id") == _base62_id(sha):
                print(f"= {page} 内容与 latest 相同，跳过")
                return 0
        else:
            if last and last.get("content_hash") == f"sha256:{sha}":
                print(f"= {page} 内容与 latest 相同，跳过")
                return 0

        entries, did_rotate = _rotate_history(page, entries, file_size, page_jsonl)
        last = entries[-1] if entries else None

        size_after    = len(content.encode("utf-8"))
        content_lines = content.splitlines()

        if is_v2:
            line_index_dir = line_index
            line_index_dir.mkdir(parents=True, exist_ok=True)
            regs = _load_registries(line_index_dir)

            rev_id      = _base62_id(sha)
            ts_int      = int(now.timestamp())
            summary_txt = args.summary or f"{args.author} {args.action}"
            su_hash     = _line_hash(summary_txt, regs)

            current_ln = [_line_hash(l, regs) for l in content_lines]

            since_snap = 0
            for e in reversed(entries):
                if e.get("t") == "snap":
                    break
                since_snap += 1
            is_snap = (not entries) or (since_snap >= SNAP_INTERVAL)

            if is_snap:
                entry = {
                    "v": 2, "t": "snap", "id": rev_id, "ts": ts_int,
                    "au": args.author, "su": su_hash,
                    "sz": size_after, "lc": len(current_ln),
                    "ln": " ".join(current_ln),
                }
                size_before = last.get("sz", 0) if last else 0
                # 重建 parent 内容以计算 diff_chunks（仅用于 recent.lite 统计）
                if not entries:
                    parent_content = ""   # 新建页面：parent 为空
                else:
                    snap_idx = len(entries) - 1
                    while snap_idx >= 0 and entries[snap_idx].get("t") != "snap":
                        snap_idx -= 1
                    parent_ln = (entries[snap_idx]["ln"].split()
                                 if snap_idx >= 0 else [])
                    for j in range(snap_idx + 1, len(entries)):
                        parent_ln = _apply_delta(parent_ln, entries[j]["dl"])
                    parent_lines = [_resolve_line(h, regs) for h in parent_ln]
                    parent_content = "\n".join(parent_lines) + "\n" if parent_lines else ""
                diff_chunks = _diff(parent_content, content)
            else:
                snap_idx = len(entries) - 1
                while snap_idx >= 0 and entries[snap_idx].get("t") != "snap":
                    snap_idx -= 1
                parent_ln = (entries[snap_idx]["ln"].split()
                             if snap_idx >= 0 else [])
                for j in range(snap_idx + 1, len(entries)):
                    parent_ln = _apply_delta(parent_ln, entries[j]["dl"])

                dl   = _compute_delta(parent_ln, current_ln)
                la   = sum(1 for op in dl if op[0] == "ins")
                lr   = sum(1 for op in dl if op[0] == "del")
                lc   = len(parent_ln) + la - lr
                size_before = last.get("sz", 0) if last else 0
                entry = {
                    "v": 2, "t": "delta", "id": rev_id, "ts": ts_int,
                    "au": args.author, "su": su_hash,
                    "sz": size_after, "lc": lc,
                    "parent": last["id"] if last else None,
                    "szb": size_before, "la": la, "lr": lr,
                    "dl": dl,
                }
                parent_lines = [_resolve_line(h, regs) for h in parent_ln]
                parent_content = "\n".join(parent_lines) + "\n" if parent_lines else ""
                diff_chunks = _diff(parent_content, content)

            if args.action == "delete":
                entry["action"] = "delete"

            # flush modified line_index buckets (append-only)
            for bucket, reg in regs.items():
                path = line_index_dir / f"{bucket}.jsonl"
                existing: set[str] = set()
                if path.exists():
                    for raw in path.read_text(encoding="utf-8").splitlines():
                        raw = raw.strip()
                        if raw:
                            existing.add(json.loads(raw)["h"])
                new_lines = [
                    json.dumps({"h": h, "l": l}, ensure_ascii=False)
                    for h, l in sorted(reg.items())
                    if h not in existing
                ]
                if new_lines:
                    with path.open("a", encoding="utf-8") as _f:
                        _f.write("\n".join(new_lines) + "\n")
        else:
            parent_content = last["content"] if last else ""
            size_before    = last["size"] if last else 0
            parent_rev     = last["rev_id"] if last else None

            diff_chunks = _diff(parent_content, content)
            entry = {
                "rev_id":       rev_id,
                "timestamp":    ts_iso,
                "author":       args.author,
                "summary":      args.summary or f"{args.author} {args.action}",
                "parent_rev":   parent_rev,
                "content_hash": f"sha256:{sha}",
                "size_before":  size_before,
                "size":         size_after,
                "content":      content,
                "diff":         diff_chunks,
            }
            if args.action == "delete":
                entry["action"] = "delete"

        if did_rotate:
            fh.seek(0)
            fh.truncate()
            for e in entries:
                fh.write(json.dumps(e, ensure_ascii=False) + "\n")
        else:
            fh.seek(0, 2)
        fh.write(json.dumps(entry, ensure_ascii=False) + "\n")

    # ── recent.lite.jsonl + recent.diff.jsonl（滚动窗口，flock 保护）─────────
    diff_add  = sum(1 for d in diff_chunks if d[0] == "+")
    diff_del  = sum(1 for d in diff_chunks if d[0] == "-")
    page_label = _extract_label(content)

    # recent.lite 始终使用 v0 风格字段（rev_id/timestamp/author/summary），
    # 使 semantic-history 等插件无需感知 history 格式版本。
    if is_v2:
        recent_lite_entry = {
            "page":       page,
            **( {"label": page_label} if page_label else {} ),
            "rev_id":     rev_id,
            "timestamp":  ts_iso,
            "author":     args.author,
            "summary":    summary_txt,
            "size_before": size_before,
            "size":        size_after,
            "diff_add":   diff_add,
            "diff_del":   diff_del,
        }
    else:
        recent_lite_entry = {
            "page": page,
            **{k: v for k, v in entry.items() if k not in ("content", "diff")},
            "diff_add": diff_add,
            "diff_del": diff_del,
        }
    # recent.diff：去上下文行 + v2 格式下行内容改为 line hash（压缩）
    if is_v2:
        diff_for_recent = [
            [op, _line_hash(text, regs)]
            for op, text in diff_chunks
            if op in ("+", "-")
        ]
    else:
        diff_for_recent = [[op, text] for op, text in diff_chunks if op in ("+", "-")]
    recent_diff_entry = {"page": page, "rev_id": rev_id, "diff": diff_for_recent}

    log_dir.mkdir(parents=True, exist_ok=True)
    with open(lock_file, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)

        lite_entries = _read_jsonl(recent_lite)
        diff_entries = _read_jsonl(recent_diff)
        lite_entries.append(recent_lite_entry)
        diff_entries.append(recent_diff_entry)

        lite_entries, diff_entries = _rotate_all(lite_entries, diff_entries, log_dir)

        recent_lite.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in lite_entries) + "\n",
            encoding="utf-8")
        recent_diff.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in diff_entries) + "\n",
            encoding="utf-8")

    delta = size_after - size_before
    print(f"✓ {page} rev={rev_id} size={size_before}→{size_after}({'+' if delta>=0 else ''}{delta}) author={args.author}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
