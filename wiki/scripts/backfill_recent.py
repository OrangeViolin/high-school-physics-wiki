#!/usr/bin/env python3
"""
从 git 历史回填 recent.lite.jsonl / recent.diff.jsonl 和 history/<page>.jsonl（v2 格式）。

扫描 docs/wiki/pages/*.md 的所有 git 提交（时序正序），
对每个 (commit, page) 对生成一条修订记录，写入：
  docs/wiki/history/<page>.jsonl  (per-page，v2 格式 snap/delta)
  docs/wiki/recent.lite.jsonl     (轻量全局日志，滚动窗口)
  docs/wiki/recent.diff.jsonl     (仅 diff line-hash，滚动窗口)

v2 格式：rev_id 为 base62(sha256[:6])，history 使用 snap/delta 结构，
recent.diff 使用 line hash 替代原文。

超出 WINDOW_SIZE 时自动归档到 wiki/logs/recent/。

用法:
    python3 wiki/scripts/backfill_recent.py                     # git log 模式（默认）
    python3 wiki/scripts/backfill_recent.py --mode mtime         # 文件 mtime 模式
    python3 wiki/scripts/backfill_recent.py --mode hybrid        # git + mtime 混合
    python3 wiki/scripts/backfill_recent.py --dry-run           # 只打印，不写文件

RFC-ggs-0024: https://github.com/baojie/memex/issues/162
RFC-lingao-0003: https://github.com/baojie/memex/issues/206 (--mode mtime)
"""
from __future__ import annotations
import argparse, fcntl, hashlib, json, os, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path
from page_utils import get_wiki_root, get_public, get_pages, get_history, get_logs_recent, find_page_file
from v2_history import (
    SNAP_INTERVAL,
    _base62_id, _unique_rev_id, _rebuild_parent_content,
    _load_registries, _resolve_line, _line_hash,
    _compute_delta, _apply_delta,
    _diff, _read_jsonl, _extract_label, _iso,
)

WIKI_ROOT = get_wiki_root()
PUBLIC = get_public(WIKI_ROOT)
PAGES  = get_pages(WIKI_ROOT)
HIST   = get_history(WIKI_ROOT)
RECENT_LITE = PUBLIC / "recent.lite.jsonl"
RECENT_DIFF = PUBLIC / "recent.diff.jsonl"

_public_dir = PUBLIC
LOG_DIR = get_logs_recent(WIKI_ROOT)
LOCK    = LOG_DIR / "recent.lock"

WINDOW_SIZE   = 1000
ARCHIVE_BATCH = 500


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(WIKI_ROOT), *args],
                                   text=True, stderr=subprocess.DEVNULL)


def git_file_at(hash_: str, rel_path: str) -> str | None:
    try:
        return subprocess.check_output(
            ["git", "-C", str(WIKI_ROOT), "show", f"{hash_}:{rel_path}"],
            text=True, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None


def iso(ts_str: str) -> str:
    dt = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S %z")
    return _iso(dt)


def load_existing_recent() -> set[tuple[str, str]]:
    """返回 (page, rev_id) 集合，用于去重（从 recent.lite.jsonl 读取）。"""
    seen: set[tuple[str, str]] = set()
    for path in (RECENT_LITE, RECENT_DIFF):
        if path.exists():
            for line in path.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    e = json.loads(line)
                    if "page" in e and "rev_id" in e:
                        seen.add((e["page"], e["rev_id"]))
                except (json.JSONDecodeError, KeyError):
                    pass
    return seen


def load_existing_history(page: str) -> list[dict]:
    src = find_page_file(page, PAGES)
    if src is None:
        return []
    rel = src.relative_to(PAGES)
    p = HIST / rel.with_suffix(".jsonl")
    if not p.exists():
        return []
    entries = []
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return entries


def _nearest_history(page: str) -> list[dict]:
    """读取页面 history 文件（镜像 pages 分桶结构），返回全部条目。"""
    src = find_page_file(page, PAGES)
    if src is None:
        return []
    rel = src.relative_to(PAGES)
    p = HIST / rel.with_suffix(".jsonl")
    if not p.exists():
        return []
    entries = []
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            entries.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    return entries


def scan_by_mtime(args) -> int:
    """按文件 mtime 扫描 pages 全部分桶，与 history 比对后补 revision 记录。"""
    pages_root = _public_dir / "pages"
    if not pages_root.exists():
        print(f"pages 目录不存在: {pages_root}")
        return 1

    page_files: list[tuple[str, str, float]] = []  # (rel_path, page_name, mtime)
    for root, _dirs, files in os.walk(pages_root):
        for fn in files:
            if not fn.endswith(".md"):
                continue
            rel = Path(root).relative_to(pages_root) / fn
            page = fn[:-3]
            mtime = os.path.getmtime(Path(root) / fn)
            page_files.append((str(rel), page, mtime))

    page_files.sort(key=lambda x: x[2])  # mtime 升序，类似 git log --reverse

    print(f"发现 {len(page_files)} 个页面文件，按 mtime 扫描…")

    existing_recent = load_existing_recent()
    new_lite_entries: list[dict] = []
    new_diff_entries: list[dict] = []
    hist_append: dict[str, list[str]] = {}

    line_index_dir = _public_dir / "line_index"
    line_index_dir.mkdir(parents=True, exist_ok=True)
    regs = _load_registries(line_index_dir)

    for rel_path, page, _mtime in page_files:
        if args.only_page and page != args.only_page:
            continue
        src_path = pages_root / rel_path
        content = src_path.read_text(encoding="utf-8")
        sha = hashlib.sha256(content.encode("utf-8")).hexdigest()
        base_id = _base62_id(sha)

        # — 去重：仅当"和最后一条相同"时跳过（内容未变）
        hist_entries = _nearest_history(page)
        last = hist_entries[-1] if hist_entries else None
        if last and last.get("id") == base_id:
            continue

        # — rev_id 防碰撞：扫全 history，冲突则用 <base>.<n>
        existing_ids = {e.get("id") for e in hist_entries if e.get("id")}
        rid = _unique_rev_id(base_id, existing_ids)

        # — 已在 recent 窗口的精确 (page, rid) 跳过（避免重复 append）
        if (page, rid) in existing_recent:
            continue

        # — 真实 parent content 用于 diff（snap/delta 链回放）
        old_content = _rebuild_parent_content(hist_entries, regs)

        # — v2 history entry（与 git 模式一致的 snap/delta 逻辑）
        size_after    = len(content.encode("utf-8"))
        content_lines = content.splitlines()
        ts_int        = int(datetime.now(timezone.utc).timestamp())
        su_hash       = _line_hash(f"backfill mtime {page}", regs)
        current_ln    = [_line_hash(l, regs) for l in content_lines]

        if not last:
            is_snap = True
        else:
            since_snap = 0
            for e in reversed(hist_entries):
                if e.get("t") == "snap":
                    break
                since_snap += 1
            is_snap = since_snap >= SNAP_INTERVAL

        if is_snap:
            entry = {
                "v": 2, "t": "snap", "id": rid, "ts": ts_int,
                "au": "backfill", "su": su_hash,
                "sz": size_after, "lc": len(current_ln),
                "ln": " ".join(current_ln),
            }
            diff_chunks = _diff(old_content, content)
        else:
            snap_idx = len(hist_entries) - 1
            while snap_idx >= 0 and hist_entries[snap_idx].get("t") != "snap":
                snap_idx -= 1
            parent_ln = (hist_entries[snap_idx]["ln"].split()
                         if snap_idx >= 0 else [])
            for j in range(snap_idx + 1, len(hist_entries)):
                parent_ln = _apply_delta(parent_ln, hist_entries[j].get("dl", []))
            dl   = _compute_delta(parent_ln, current_ln)
            la   = sum(1 for op in dl if op[0] == "ins")
            lr   = sum(1 for op in dl if op[0] == "del")
            lc   = len(parent_ln) + la - lr
            size_before = last.get("sz", 0) if last else 0
            entry = {
                "v": 2, "t": "delta", "id": rid, "ts": ts_int,
                "au": "backfill", "su": su_hash,
                "sz": size_after, "lc": lc,
                "parent": last["id"] if last else None,
                "szb": size_before, "la": la, "lr": lr,
                "dl": dl,
            }
            diff_chunks = _diff(old_content, content)

        # — recent.lite entry
        page_label = _extract_label(content)
        diff_add = sum(1 for d in diff_chunks if d[0] == "+")
        diff_del = sum(1 for d in diff_chunks if d[0] == "-")
        lite_entry = {
            "page":       page,
            **( {"label": page_label} if page_label else {} ),
            "rev_id":     rid,
            "timestamp":  datetime.fromtimestamp(ts_int, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S %z"),
            "author":     "backfill",
            "summary":    f"backfill mtime {page}",
            "size_before": last.get("sz", 0) if last else 0,
            "size":        size_after,
            "diff_add":    diff_add,
            "diff_del":    diff_del,
        }

        diff_for_recent = [
            [op, _line_hash(text, regs)]
            for op, text in diff_chunks
            if op in ("+", "-")
        ]
        diff_entry = {"page": page, "rev_id": rid, "diff": diff_for_recent}

        new_lite_entries.append(lite_entry)
        new_diff_entries.append(diff_entry)
        hist_append.setdefault(page, []).append(
            json.dumps(entry, ensure_ascii=False))

        delta = size_after - (last.get("sz", 0) if last else 0)
        print(f"  + {page}  rev={rid}  size={last.get('sz', 0) if last else 0}→{size_after}"
              f"({' +' if delta >= 0 else ' '}{delta})")

    # — flush line_index（追加）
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

    total_pages = len(hist_append)
    total_revs = len(new_lite_entries)
    print(f"\n共 {total_pages} 个页面，{total_revs} 条修订记录（v2 格式）。")

    if args.dry_run:
        print("--dry-run：不写文件。")
        return 0

    if not new_lite_entries:
        print("无新记录需要写入。")
        return 0

    # — 写 history 文件
    for page, lines in hist_append.items():
        src = find_page_file(page, pages_root)
        if src is None:
            print(f"  ⚠️ 跳过 {page}：页面文件未找到")
            continue
        rel = src.relative_to(pages_root)
        p = HIST / rel.with_suffix(".jsonl")
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    # — 写 recent 文件（flock 保护，含滚动窗口）
    recent_lite = _public_dir / "recent.lite.jsonl"
    recent_diff = _public_dir / "recent.diff.jsonl"
    _public_dir.mkdir(exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        lite_entries = _read_jsonl(recent_lite)
        diff_entries = _read_jsonl(recent_diff)
        lite_entries.extend(new_lite_entries)
        diff_entries.extend(new_diff_entries)
        lite_entries, diff_entries = _rotate_all(lite_entries, diff_entries)
        recent_lite.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in lite_entries) + "\n",
            encoding="utf-8")
        recent_diff.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in diff_entries) + "\n",
            encoding="utf-8")

    print(f"✓ 写入完成：{total_revs} 条记录 → recent.lite.jsonl + recent.diff.jsonl，"
          f"{total_pages} 个 history 文件。")
    return 0


def _rotate_all(lite_entries: list[dict], diff_entries: list[dict]
                ) -> tuple[list[dict], list[dict]]:
    if len(lite_entries) <= WINDOW_SIZE:
        return lite_entries, diff_entries
    batch_lite = lite_entries[:ARCHIVE_BATCH]
    batch_diff = diff_entries[:ARCHIVE_BATCH]
    lite_entries = lite_entries[ARCHIVE_BATCH:]
    diff_entries = diff_entries[ARCHIVE_BATCH:]
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    nums = [int(p.stem.rsplit(".", 1)[1])
            for p in LOG_DIR.glob("recent.*.jsonl")
            if p.stem.rsplit(".", 1)[1].isdigit()]
    n = max(nums) + 1 if nums else 1
    for filename, batch in [(f"recent.lite.{n}.jsonl", batch_lite),
                             (f"recent.diff.{n}.jsonl", batch_diff)]:
        (LOG_DIR / filename).write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in batch) + "\n",
            encoding="utf-8")
    print(f"  [archive] {len(batch_lite)} entries → logs/recent/recent.*.{n}.jsonl")
    return lite_entries, diff_entries


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only-page", default=None,
                    help="只处理指定 page slug（调试 / 局部回填用）")
    ap.add_argument("--public", default=None,
                    help="wiki public 目录（含 pages/、history/）；默认 site/wiki")
    ap.add_argument("--mode", choices=["git", "mtime", "hybrid"], default="git",
                    help="数据源模式：git（默认，git log）/ mtime（文件 mtime）/ hybrid（两者混合）")
    args = ap.parse_args()

    global _public_dir
    if args.public:
        _public_dir = WIKI_ROOT / args.public
    else:
        _public_dir = PUBLIC

    # ── mtime 模式 ────────────────────────────────────────────────────────────
    if args.mode == "mtime":
        return scan_by_mtime(args)

    public_path = str(_public_dir.relative_to(WIKI_ROOT))

    # ── git 模式（含 hybrid 的第一阶段：git log 全量导入）───────────────────────
    raw = git("log", "--reverse", "--format=%H||%ai||%an||%s",
              "--", f"{public_path}/pages/")
    commits = []
    for line in raw.splitlines():
        if "||" not in line:
            continue
        parts = line.split("||", 3)
        if len(parts) == 4:
            commits.append({"hash": parts[0], "ts": parts[1],
                            "author": parts[2], "summary": parts[3]})

    if not commits:
        print("未发现任何相关提交。")
        return 0

    print(f"发现 {len(commits)} 个提交，开始回填（v2 格式）…")

    existing_recent = load_existing_recent()

    new_lite_entries: list[dict] = []
    new_diff_entries: list[dict] = []
    hist_append: dict[str, list[str]] = {}

    line_index_dir = _public_dir / "line_index"
    line_index_dir.mkdir(parents=True, exist_ok=True)
    regs = _load_registries(line_index_dir)

    for c in commits:
        names = git("show", "--name-only", "--diff-filter=AMR",
                    "--format=", c["hash"]).splitlines()
        page_files = [n for n in names
                      if n.startswith(f"{public_path}/pages/") and n.endswith(".md")]

        for rel in page_files:
            page = Path(rel).stem
            if args.only_page and page != args.only_page:
                continue
            content = git_file_at(c["hash"], rel)
            if content is None:
                continue

            sha = hashlib.sha256(content.encode("utf-8")).hexdigest()
            base_id = _base62_id(sha)

            # ── v2 history entry ──────────────────────────────────────────
            hist_entries = load_existing_history(page)
            last = hist_entries[-1] if hist_entries else None

            # 上一条若是 v0 格式，无法延续 snap/delta 链，从 snap 开始
            if last and last.get("v") != 2:
                last = None

            # — 去重：仅当"和最后一条相同"时跳过
            if last and last.get("id") == base_id:
                continue

            # — rev_id 防碰撞：扫全 history，冲突则用 <base>.<n>
            existing_ids = {e.get("id") for e in hist_entries if e.get("id")}
            rid = _unique_rev_id(base_id, existing_ids)

            if (page, rid) in existing_recent:
                continue

            # 获取 parent 内容用于 diff：取"上一次修改该文件的 commit"，
            # 而非 commit^（merge commit 或跨多个不修改该文件的 commit 时错位）
            try:
                prev = git("log", "--format=%H", "-2", c["hash"], "--", rel
                           ).splitlines()
                parent_hash = prev[1] if len(prev) > 1 else None
                old_content = git_file_at(parent_hash, rel) or "" if parent_hash else ""
            except subprocess.CalledProcessError:
                old_content = ""

            size_after    = len(content.encode("utf-8"))
            content_lines = content.splitlines()
            ts_int        = int(
                datetime.strptime(c["ts"], "%Y-%m-%d %H:%M:%S %z").timestamp())
            su_hash       = _line_hash(c["summary"], regs)

            current_ln = [_line_hash(l, regs) for l in content_lines]

            # 决定 snap/delta
            if not last:
                is_snap = True
            else:
                since_snap = 0
                for e in reversed(hist_entries):
                    if e.get("t") == "snap":
                        break
                    since_snap += 1
                is_snap = since_snap >= SNAP_INTERVAL

            if is_snap:
                entry = {
                    "v": 2, "t": "snap", "id": rid, "ts": ts_int,
                    "au": c["author"], "su": su_hash,
                    "sz": size_after, "lc": len(current_ln),
                    "ln": " ".join(current_ln),
                }
                size_before = last.get("sz", 0) if last else 0
                diff_chunks = _diff(old_content, content)
            else:
                # 从最近的 snap 重建 parent line hashes
                snap_idx = len(hist_entries) - 1
                while snap_idx >= 0 and hist_entries[snap_idx].get("t") != "snap":
                    snap_idx -= 1
                parent_ln = (hist_entries[snap_idx]["ln"].split()
                             if snap_idx >= 0 else [])
                for j in range(snap_idx + 1, len(hist_entries)):
                    parent_ln = _apply_delta(parent_ln, hist_entries[j].get("dl", []))

                dl   = _compute_delta(parent_ln, current_ln)
                la   = sum(1 for op in dl if op[0] == "ins")
                lr   = sum(1 for op in dl if op[0] == "del")
                lc   = len(parent_ln) + la - lr
                size_before = last.get("sz", 0) if last else 0
                entry = {
                    "v": 2, "t": "delta", "id": rid, "ts": ts_int,
                    "au": c["author"], "su": su_hash,
                    "sz": size_after, "lc": lc,
                    "parent": last["id"] if last else None,
                    "szb": size_before, "la": la, "lr": lr,
                    "dl": dl,
                }
                # diff 用原文（仅用于 recent.lite 统计）
                parent_lines = [_resolve_line(h, regs) for h in parent_ln]
                parent_content = "\n".join(parent_lines) + "\n" if parent_lines else ""
                diff_chunks = _diff(parent_content, content)

            # ── recent.lite entry（v0 风格字段名，与 record_revision 一致）───
            page_label = _extract_label(content)
            diff_add = sum(1 for d in diff_chunks if d[0] == "+")
            diff_del = sum(1 for d in diff_chunks if d[0] == "-")
            lite_entry = {
                "page":       page,
                **( {"label": page_label} if page_label else {} ),
                "rev_id":     rid,
                "timestamp":  iso(c["ts"]),
                "author":     c["author"],
                "summary":    c["summary"],
                "size_before": size_before,
                "size":        size_after,
                "diff_add":    diff_add,
                "diff_del":    diff_del,
            }

            # ── recent.diff entry（line hash 替代原文）────────────────────
            diff_for_recent = [
                [op, _line_hash(text, regs)]
                for op, text in diff_chunks
                if op in ("+", "-")
            ]
            diff_entry = {"page": page, "rev_id": rid, "diff": diff_for_recent}

            new_lite_entries.append(lite_entry)
            new_diff_entries.append(diff_entry)

            hist_append.setdefault(page, []).append(
                json.dumps(entry, ensure_ascii=False))

            delta = size_after - size_before
            print(f"  + {page}  rev={rid}  size={size_before}→{size_after}"
                  f"({'+' if delta >= 0 else ''}{delta})")

    # ── flush line_index（追加）──────────────────────────────────────────────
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

    total_pages = len(hist_append)
    total_revs = len(new_lite_entries)
    print(f"\n共 {total_pages} 个页面，{total_revs} 条修订记录（v2 格式）。")

    if args.dry_run:
        print("--dry-run：不写文件。")
        return 0

    if not new_lite_entries:
        print("无新记录需要写入。")
        return 0

    # ── 写 history/<page>.jsonl（追加，镜像 pages 分桶结构）─────────────────
    hist_dir = _public_dir / "history"
    pages_root = _public_dir / "pages"
    hist_dir.mkdir(exist_ok=True)
    for page, lines in hist_append.items():
        src = find_page_file(page, pages_root)
        if src is None:
            print(f"  ⚠️ 跳过 {page}：页面文件未找到")
            continue
        rel = src.relative_to(pages_root)
        p = hist_dir / rel.with_suffix(".jsonl")
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    # ── 写 recent.lite.jsonl + recent.diff.jsonl（flock 保护，含滚动窗口）────
    recent_lite = _public_dir / "recent.lite.jsonl"
    recent_diff = _public_dir / "recent.diff.jsonl"
    _public_dir.mkdir(exist_ok=True)
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)

        lite_entries = _read_jsonl(recent_lite)
        diff_entries = _read_jsonl(recent_diff)
        lite_entries.extend(new_lite_entries)
        diff_entries.extend(new_diff_entries)

        lite_entries, diff_entries = _rotate_all(lite_entries, diff_entries)

        recent_lite.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in lite_entries) + "\n",
            encoding="utf-8")
        recent_diff.write_text(
            "\n".join(json.dumps(e, ensure_ascii=False) for e in diff_entries) + "\n",
            encoding="utf-8")

    print(f"✓ 写入完成：{total_revs} 条记录 → recent.lite.jsonl + recent.diff.jsonl，{total_pages} 个 history 文件。")

    # ── hybrid 模式的第二阶段：mtime 增量补漏 ─────────────────────────────────
    if args.mode == "hybrid":
        print("\n=== hybrid 第二阶段：mtime 增量扫描 ===")
        return scan_by_mtime(args)

    return 0


if __name__ == "__main__":
    sys.exit(main())
