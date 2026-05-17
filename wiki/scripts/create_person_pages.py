#!/usr/bin/env python3
"""create_person_pages.py — 批量为《人工智能简史》中的人物创建 wiki 页面。

用法:
    python3 wiki/scripts/create_person_pages.py [--dry-run] [--limit N] [--start N]

功能:
    1. 解析 wiki/public/pages/人名对照.md 获取所有人名
    2. 在所有章节页面中搜索每个人物的出现位置（含段落编号）
    3. 批量写入页面文件，最后重建一次注册表（避免逐个重建的性能损耗）
"""
from __future__ import annotations
import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages, get_public

_MEMEX = Path(__file__).resolve().parents[2]
WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)
RECORD_REV = _MEMEX / "wiki/scripts/record_revision.py"
BUILD_REG  = _MEMEX / "wiki/scripts/build_registry.py"

CHAPTER_FILES = sorted(PAGES.glob("第*章.md"), key=lambda p: (
    int(re.search(r'第(\d+)章', p.stem).group(1))
))


def load_chapter_segments() -> dict[str, list[tuple[str, str]]]:
    """Load all chapters, return dict: chapter_slug -> [(seg_id, text), ...]"""
    chapters = {}
    for ch_file in CHAPTER_FILES:
        slug = ch_file.stem
        text = ch_file.read_text(encoding="utf-8")
        segs = re.findall(
            r'\[(\d{3}-\d{3})\](.*?)(?=\n\[|\n#{1,4} |\Z)',
            text, re.DOTALL
        )
        chapters[slug] = [(sid, body.strip()) for sid, body in segs]
    total = sum(len(v) for v in chapters.values())
    print(f"  已加载 {len(chapters)} 章，共 {total} 段", file=sys.stderr)
    return chapters


def parse_name_list() -> list[tuple[str, str, str]]:
    """Parse 人名对照.md, return list of (num, chinese_name, english_name)."""
    text = (PAGES / "人名对照.md").read_text(encoding="utf-8")
    pattern = r'\[018-(\d+)\](\S+)\s+(.+?)(?=\n|\Z)'
    matches = re.findall(pattern, text)
    return [(num, cn.strip(), en.strip()) for num, cn, en in matches]


def find_occurrences(
    chinese_name: str,
    chapters: dict[str, list[tuple[str, str]]]
) -> list[tuple[str, str, str]]:
    """Find all segments containing chinese_name.
    Returns list of (chapter_slug, seg_id, snippet).
    """
    results = []
    cn_flat = re.sub(r'\s+', '', chinese_name)

    for slug, segs in chapters.items():
        for seg_id, body in segs:
            flat = re.sub(r'\s+', '', body)
            if cn_flat in flat:
                snippet = extract_snippet(body, chinese_name)
                results.append((slug, seg_id, snippet))
    return results


def extract_snippet(text: str, name: str) -> str:
    """Extract a snippet of text around the name (up to ~100 chars)."""
    text_clean = re.sub(r'\s+', ' ', text).strip()
    m = re.search(re.escape(name), text_clean)
    if m:
        start = max(0, m.start() - 20)
        end = min(len(text_clean), m.end() + 60)
        snippet = text_clean[start:end]
        if start > 0:
            snippet = "…" + snippet
        if end < len(text_clean):
            snippet = snippet + "…"
        return snippet
    return text_clean[:100] + "…"


def make_page_content(
    num: str,
    chinese_name: str,
    english_name: str,
    occurrences: list[tuple[str, str, str]]
) -> str:
    """Generate markdown content for a person page."""
    lines = [
        "---",
        f"id: {chinese_name}",
        "type: person",
        f"label: {chinese_name}",
        f"aliases: [{english_name}]",
        "tags: [人物]",
        'description: ""',
        f"name_list_id: 018-{num}",
        "---",
        "",
        f"## {chinese_name}",
        "",
        f"{english_name}",
        "",
        "## 原文引用",
        "",
    ]
    if occurrences:
        for slug, seg_id, snippet in occurrences:
            lines.append(f"- [[{slug}]] [{seg_id}] {snippet}")
    else:
        lines.append("（原文中未找到此人名的直接引用）")
    lines.append("")
    return "\n".join(lines)


def rebuild_registry() -> None:
    r = subprocess.run(
        [sys.executable, str(BUILD_REG), str(PAGES),
         "--out", str(get_public(WIKI_ROOT) / "pages.json"),
         "--out-lite", str(get_public(WIKI_ROOT) / "pages.lite.json")],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )
    if r.returncode == 0:
        print("  ✓ pages.json + pages.lite.json 已更新", file=sys.stderr)
    else:
        print(f"  ⚠ pages.json 更新失败: {r.stderr.strip()}", file=sys.stderr)


def record_revision(slug: str) -> None:
    subprocess.run(
        [sys.executable, str(RECORD_REV), slug,
         "--summary", f"新增: {slug}",
         "--author", "butler"],
        capture_output=True, text=True, cwd=WIKI_ROOT
    )


def main():
    ap = argparse.ArgumentParser(description="批量创建人物 wiki 页面")
    ap.add_argument("--dry-run", action="store_true", help="只打印，不写文件")
    ap.add_argument("--limit", type=int, default=0, help="最多处理 N 人（0=全部）")
    ap.add_argument("--start", type=int, default=1, help="从第 N 人开始（1-based）")
    args = ap.parse_args()

    print("加载章节段落...", file=sys.stderr)
    chapters = load_chapter_segments()

    print("解析人名表...", file=sys.stderr)
    persons = parse_name_list()
    print(f"  共 {len(persons)} 人", file=sys.stderr)

    subset = persons[args.start - 1:]
    if args.limit:
        subset = subset[:args.limit]

    created = skipped = errors = no_match = 0
    created_slugs = []

    for num, cn, en in subset:
        target = PAGES / f"{cn}.md"
        if target.exists():
            skipped += 1
            continue

        occs = find_occurrences(cn, chapters)
        if not occs:
            no_match += 1

        content = make_page_content(num, cn, en, occs)

        if args.dry_run:
            print(f"  [DRY-RUN] {cn} ({len(occs)} 处引用)")
            created += 1
            continue

        try:
            target.write_text(content, encoding="utf-8")
            record_revision(cn)
            created_slugs.append(cn)
            created += 1
            if created % 50 == 0:
                print(f"  已创建 {created} 个...", file=sys.stderr)
        except Exception as e:
            print(f"  ✗ {cn}: {e}", file=sys.stderr)
            errors += 1

    if not args.dry_run and created_slugs:
        print("重建注册表...", file=sys.stderr)
        rebuild_registry()

    print(f"\n完成: 创建 {created}, 跳过已有 {skipped}, 无引用 {no_match}, 错误 {errors}",
          file=sys.stderr)


if __name__ == "__main__":
    main()
