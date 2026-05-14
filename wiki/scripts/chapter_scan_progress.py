#!/usr/bin/env python3
"""逐章扫描进度追踪工具。

管理按章节系统扫描的知识发现工作流，记录已扫描/待扫描章节。

用法：
  python3 chapter_scan_progress.py status
  python3 chapter_scan_progress.py next
  python3 chapter_scan_progress.py scan [--chapter 三体I-05]
  python3 chapter_scan_progress.py advance
  python3 chapter_scan_progress.py record-found --found 5 --queued 3
  python3 chapter_scan_progress.py reset

参数：
  --pages-dir  页面目录（默认 wiki/public/pages）
  --registry   pages.json 路径（默认 wiki/public/pages.json）
  --progress   进度文件路径（默认 wiki/logs/chapter-scan/progress.json）
  --pattern    章节文件名正则（默认自动检测）
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_DIR = SCRIPT_DIR.parent
DEFAULT_PAGES_DIR = PROJECT_DIR / 'public' / 'pages'
DEFAULT_REGISTRY = PROJECT_DIR / 'public' / 'pages.json'
DEFAULT_PROGRESS = PROJECT_DIR / 'logs' / 'chapter-scan' / 'progress.json'


def detect_chapters(pages_dir):
    """Detect chapter files via frontmatter type=chapter or naming convention."""
    chapters = []
    for f in pages_dir.iterdir():
        if not f.name.endswith('.md'):
            continue
        # Try frontmatter first
        text = f.read_text(encoding='utf-8')
        m = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
        if m:
            fm_text = m.group(1)
            type_m = re.search(r'^type:\s*chapter', fm_text, re.MULTILINE)
            label_m = re.search(r'^label:\s*(.+)', fm_text, re.MULTILINE)
            if type_m and label_m:
                chapters.append((f.stem, label_m.group(1).strip()))
                continue
        # Fallback: filename-based chapter detection via --pattern
    chapters.sort()
    return chapters


def load_progress(progress_path):
    if progress_path.exists():
        with open(progress_path) as f:
            return json.load(f)
    return {
        "next_index": 0,
        "total_chapters": 0,
        "chapters_scanned": [],
        "stats": {"total_missing_found": 0, "total_added_to_queue": 0},
    }


def save_progress(data, progress_path):
    progress_path.parent.mkdir(parents=True, exist_ok=True)
    with open(progress_path, "w") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def extract_wikilinks(md_text):
    """Return set of wikilink targets (without fragment/hash)."""
    targets = set()
    for m in re.finditer(r'\[\[([^\]]+)\]\]', md_text):
        inner = m.group(1)
        target = inner.split('|')[0].strip()
        target = target.split('#')[0].strip()
        if target:
            targets.add(target)
    return targets


def load_alias_index(registry_path):
    with open(registry_path) as f:
        data = json.load(f)
    return data.get("alias_index", {})


# ── Commands ──────────────────────────────────────────────────────────────────

def cmd_status(args, chapters, progress):
    idx = progress.get("next_index", 0)
    scanned = len(progress.get("chapters_scanned", []))
    total = len(chapters)
    pct = 100 * scanned // total if total else 0

    print(f"进度: {scanned}/{total} 章 ({pct}%)")
    if idx < total:
        stem, label = chapters[idx]
        print(f"下一章: [{idx+1}/{total}] {label} ({stem})")
    else:
        print("✓ 全部章节已扫描完毕")
    print(f"累计发现遗漏: {progress['stats'].get('total_missing_found', 0)} 个")
    print(f"累计加入队列: {progress['stats'].get('total_added_to_queue', 0)} 个")


def cmd_next(args, chapters, progress):
    idx = progress.get("next_index", 0)
    if idx >= len(chapters):
        print("ALL_DONE")
        return
    stem, label = chapters[idx]
    print(f"{stem}")


def cmd_scan(args, chapters, progress, pages_dir, registry_path):
    alias_index = load_alias_index(registry_path)

    # Determine which chapter to scan
    if args.chapter:
        match = None
        for stem, label in chapters:
            if stem.startswith(args.chapter) or stem == args.chapter:
                match = (stem, label)
                break
        if not match:
            print(f"ERROR: chapter '{args.chapter}' not found", file=sys.stderr)
            sys.exit(1)
        stem, label = match
    else:
        idx = progress.get("next_index", 0)
        if idx >= len(chapters):
            print("ALL_DONE")
            return
        stem, label = chapters[idx]

    chapter_file = pages_dir / f"{stem}.md"
    if not chapter_file.exists():
        print(f"ERROR: {chapter_file} not found", file=sys.stderr)
        sys.exit(1)

    text = chapter_file.read_text(encoding="utf-8")
    links = extract_wikilinks(text)
    broken = sorted(l for l in links if l not in alias_index)

    print(f"CHAPTER: {stem}")
    print(f"LABEL: {label}")
    print(f"TOTAL_LINKS: {len(links)}")
    print(f"BROKEN_WIKILINKS({len(broken)}): {', '.join(broken) if broken else '(none)'}")
    print("---KNOWN_ENTITIES---")
    for l in sorted(links):
        if l in alias_index:
            print(f"  {l}")
    print("---CHAPTER_TEXT---")
    # Print content (skip frontmatter)
    fm_count = 0
    for line in text.split("\n"):
        if line.strip() == "---":
            fm_count += 1
            continue
        if fm_count < 2:
            continue
        print(line)


def cmd_advance(args, chapters, progress, progress_path):
    idx = progress.get("next_index", 0)
    if idx >= len(chapters):
        print("ALREADY_DONE")
        return
    stem, label = chapters[idx]
    progress.setdefault("chapters_scanned", []).append(stem)
    progress["next_index"] = idx + 1
    save_progress(progress, progress_path)
    print(f"ADVANCED: {label} ({stem}) → index {idx+1}/{len(chapters)}")


def cmd_record_found(args, progress, progress_path):
    progress["stats"]["total_missing_found"] = progress["stats"].get("total_missing_found", 0) + args.found
    progress["stats"]["total_added_to_queue"] = progress["stats"].get("total_added_to_queue", 0) + args.queued
    save_progress(progress, progress_path)
    print(f"STATS_UPDATED: found+{args.found} queued+{args.queued}")


def cmd_reset(args, progress_path):
    if progress_path.exists():
        progress_path.unlink()
    print("RESET: progress cleared")


def main():
    parser = argparse.ArgumentParser(description="逐章扫描进度追踪")
    parser.add_argument('--pages-dir', type=Path, default=DEFAULT_PAGES_DIR)
    parser.add_argument('--registry', type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument('--progress', type=Path, default=DEFAULT_PROGRESS)
    parser.add_argument('--pattern', default=None, help='章节文件名正则（可选）')

    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("status")
    sub.add_parser("next")
    p_scan = sub.add_parser("scan")
    p_scan.add_argument("--chapter", default=None, help="章节前缀")
    sub.add_parser("advance")
    p_rec = sub.add_parser("record-found")
    p_rec.add_argument("--found", type=int, default=0)
    p_rec.add_argument("--queued", type=int, default=0)
    sub.add_parser("reset")

    args = parser.parse_args()
    if not args.cmd:
        parser.print_help()
        return

    chapters = detect_chapters(args.pages_dir)
    progress_path = args.progress
    progress = load_progress(progress_path)

    if args.cmd == "status":
        cmd_status(args, chapters, progress)
    elif args.cmd == "next":
        cmd_next(args, chapters, progress)
    elif args.cmd == "scan":
        cmd_scan(args, chapters, progress, args.pages_dir, args.registry)
    elif args.cmd == "advance":
        cmd_advance(args, chapters, progress, progress_path)
    elif args.cmd == "record-found":
        cmd_record_found(args, progress, progress_path)
    elif args.cmd == "reset":
        cmd_reset(args, progress_path)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
