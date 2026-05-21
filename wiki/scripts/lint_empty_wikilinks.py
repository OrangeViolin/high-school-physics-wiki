#!/usr/bin/env python3
"""
lint_empty_wikilinks.py — 扫描并修复空 wikilink [[]] 及相关引用破损问题。

检查项：
  1. 空 wikilink：[[]]
  2. [[]][[词条]] 连写（两个 wikilink 粘连）

用法：
  python3 wiki/scripts/lint_empty_wikilinks.py          # 扫描
  python3 wiki/scripts/lint_empty_wikilinks.py --fix     # 扫描+修复
  python3 wiki/scripts/lint_empty_wikilinks.py --fix 感知机  # 只修复特定页面
"""
import re
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages, find_page_file

WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)

EMPTY_WIKILINK_RE = re.compile(r'\[\[\]\]')


def scan_pages(pages_dir: Path) -> list[tuple[str, list[str]]]:
    results = []
    for md_file in sorted(pages_dir.rglob("*.md")):
        slug = md_file.stem
        text = md_file.read_text(encoding="utf-8")
        issues = []

        empty_matches = list(EMPTY_WIKILINK_RE.finditer(text))
        if empty_matches:
            for m in empty_matches:
                line_no = text[:m.start()].count("\n") + 1
                ctx_start = max(0, m.start() - 15)
                ctx_end = min(len(text), m.end() + 15)
                ctx = text[ctx_start:ctx_end].replace("\n", " ")
                issues.append(f"line {line_no}: empty [[]] at ...{ctx}...")

        if issues:
            results.append((slug, issues))

    return results


def fix_page(pages_dir: Path, slug: str) -> bool:
    path = find_page_file(slug, pages_dir)
    if path is None or not path.exists():
        return False

    text = path.read_text(encoding="utf-8")
    original = text

    # [[]][[词条]] → [[词条]]
    text = text.replace("[[]][[", "[[")
    # 残留独立 [[]] → 删除
    text = re.sub(r'\[\[\]\]', '', text)

    changed = text != original
    if changed:
        path.write_text(text, encoding="utf-8")
    return changed


def auto_fix_all(pages_dir: Path) -> list[str]:
    fixed = []
    for md_file in sorted(pages_dir.rglob("*.md")):
        slug = md_file.stem
        if fix_page(pages_dir, slug):
            fixed.append(slug)
    return fixed


def main():
    args = sys.argv[1:]
    do_fix = "--fix" in args
    specific = None
    for a in args:
        if a and not a.startswith("--"):
            specific = a

    if specific:
        slug = specific.replace(".md", "")
        path = find_page_file(slug, PAGES)
        if path is None or not path.exists():
            print(f"❌ {slug}.md not found")
            sys.exit(1)
        text = path.read_text(encoding="utf-8")
        original = text
        text = text.replace("[[]][[", "[[")
        text = re.sub(r'\[\[\]\]', '', text)
        if text != original:
            path.write_text(text, encoding="utf-8")
            print(f"✓ {slug}: fixed")
        else:
            print(f"✓ {slug}: no issues")
        return

    print("扫描空 wikilink 问题...")
    results = scan_pages(PAGES)

    if not results:
        print("✓ 所有页面无空 wikilink")
        return

    print(f"\n发现 {len(results)} 个页面有问题：")
    for slug, issues in results:
        print(f"\n  {slug}.md:")
        for iss in issues:
            print(f"    {iss}")

    if do_fix:
        print("\n--- 开始自动修复 ---")
        fixed = auto_fix_all(PAGES)
        print(f"已修复 {len(fixed)} 个页面: {', '.join(fixed)}")
        remaining = scan_pages(PAGES)
        if remaining:
            print(f"\n⚠ 仍有 {len(remaining)} 个页面未能完全修复")
        else:
            print("\n✓ 全部修复完成，零残留")
    else:
        print(f"\n使用 --fix 参数自动修复 ({len(results)} 个页面)")


if __name__ == "__main__":
    main()
