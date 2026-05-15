#!/usr/bin/env python3
"""
从 git 历史回填 recent.lite.jsonl / recent.diff.jsonl 和 history/<page>.jsonl。

扫描 docs/wiki/pages/*.md 的所有 git 提交（时序正序），
对每个 (commit, page) 对生成一条修订记录，写入：
  wiki/public/history/<page>.jsonl  (per-page)
  wiki/public/recent.lite.jsonl     (轻量全局日志，滚动窗口)
  wiki/public/recent.diff.jsonl     (仅 diff，滚动窗口)

超出 WINDOW_SIZE 时自动归档到 wiki/logs/recent/。

已存在记录的页面/版本会跳过（幂等）。

用法:
    python3 wiki/scripts/backfill_recent.py
    python3 wiki/scripts/backfill_recent.py --dry-run   # 只打印，不写文件
"""
from __future__ import annotations
import argparse, difflib, fcntl, hashlib, json, subprocess, sys
from datetime import datetime, timezone
from pathlib import Path

ROOT   = Path(__file__).resolve().parents[2]
PUBLIC = ROOT / "docs/wiki"               # canonical: git-tracked, served in prod
PAGES  = PUBLIC / "pages"                 # same as wiki/public/pages (hardlinked)
HIST   = PUBLIC / "history"
RECENT_LITE = PUBLIC / "recent.lite.jsonl"
RECENT_DIFF = PUBLIC / "recent.diff.jsonl"

# 可由 --public 覆盖
_public_dir = PUBLIC
LOG_DIR = ROOT / "wiki/logs/recent"
LOCK    = LOG_DIR / "recent.lock"

WINDOW_SIZE   = 1000
ARCHIVE_BATCH = 500


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args],
                                   text=True, stderr=subprocess.DEVNULL)


def git_file_at(hash_: str, rel_path: str) -> str | None:
    try:
        return subprocess.check_output(
            ["git", "-C", str(ROOT), "show", f"{hash_}:{rel_path}"],
            text=True, stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return None


def make_diff(old: str, new: str, context: int = 2) -> list[list[str]]:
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


def iso(ts_str: str) -> str:
    dt = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S %z")
    s = dt.strftime("%Y-%m-%dT%H:%M:%S%z")
    return s[:-2] + ":" + s[-2:]


def rev_id(ts_str: str, content: str) -> str:
    dt = datetime.strptime(ts_str, "%Y-%m-%d %H:%M:%S %z").astimezone(timezone.utc)
    sha = hashlib.sha256(content.encode()).hexdigest()
    return f"{dt.strftime('%Y%m%d-%H%M%S')}-{sha[:6]}"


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
    p = HIST / f"{page}.jsonl"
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
    ap.add_argument("--public", default=None,
                    help="wiki public 目录（含 pages/、history/）；默认 site/wiki")
    args = ap.parse_args()

    global _public_dir
    if args.public:
        _public_dir = ROOT / args.public
    else:
        _public_dir = ROOT / "docs/wiki"
    public_path = str(_public_dir.relative_to(ROOT))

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

    print(f"发现 {len(commits)} 个提交，开始回填…")

    existing_recent = load_existing_recent()

    new_lite_entries: list[dict] = []
    new_diff_entries: list[dict] = []
    hist_append: dict[str, list[str]] = {}

    for c in commits:
        names = git("show", "--name-only", "--diff-filter=AMR",
                    "--format=", c["hash"]).splitlines()
        page_files = [n for n in names
                      if n.startswith(f"{public_path}/pages/") and n.endswith(".md")]

        for rel in page_files:
            page = Path(rel).stem
            content = git_file_at(c["hash"], rel)
            if content is None:
                continue

            rid = rev_id(c["ts"], content)
            sha = hashlib.sha256(content.encode()).hexdigest()

            if (page, rid) in existing_recent:
                continue

            try:
                parent_hash = git("rev-parse", f"{c['hash']}^").strip()
                old_content = git_file_at(parent_hash, rel) or ""
            except subprocess.CalledProcessError:
                old_content = ""

            hist_entries = load_existing_history(page)
            last = hist_entries[-1] if hist_entries else None
            parent_rev = last["rev_id"] if last else None
            size_before = last["size"] if last else 0
            size_after = len(content.encode())
            diff_chunks = make_diff(old_content, content)

            diff_add = sum(1 for d in diff_chunks if d[0] == "+")
            diff_del = sum(1 for d in diff_chunks if d[0] == "-")

            hist_entry = {
                "rev_id":       rid,
                "timestamp":    iso(c["ts"]),
                "author":       c["author"],
                "summary":      c["summary"],
                "parent_rev":   parent_rev,
                "content_hash": f"sha256:{sha}",
                "size_before":  size_before,
                "size":         size_after,
                "content":      content,
                "diff":         diff_chunks,
            }

            new_lite_entries.append({
                "page": page,
                **{k: v for k, v in hist_entry.items() if k not in ("content", "diff")},
                "diff_add": diff_add,
                "diff_del": diff_del,
            })
            new_diff_entries.append({"page": page, "rev_id": rid, "diff": diff_chunks})

            hist_append.setdefault(page, []).append(
                json.dumps(hist_entry, ensure_ascii=False))

            delta = size_after - size_before
            print(f"  + {page}  rev={rid}  size={size_before}→{size_after}"
                  f"({'+' if delta >= 0 else ''}{delta})")

    total_pages = len(hist_append)
    total_revs = len(new_lite_entries)
    print(f"\n共 {total_pages} 个页面，{total_revs} 条修订记录。")

    if args.dry_run:
        print("--dry-run：不写文件。")
        return 0

    if not new_lite_entries:
        print("无新记录需要写入。")
        return 0

    # 写 history/<page>.jsonl（追加）
    hist_dir = _public_dir / "history"
    hist_dir.mkdir(exist_ok=True)
    for page, lines in hist_append.items():
        p = hist_dir / f"{page}.jsonl"
        with p.open("a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")

    # 写 recent.lite.jsonl + recent.diff.jsonl（flock 保护，含滚动窗口）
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
    return 0


if __name__ == "__main__":
    sys.exit(main())
