#!/usr/bin/env python3
"""
lint_missing_chars.py — 扫描页面常见文本损坏问题。

检查项：
  1. 未闭合的 wikilink：[[ 没有对应 ]]
  2. 未闭合的 LaTeX：$ 数量为奇数（行内公式未闭合）
  3. 引号不平衡：全角 " 与 " 数量不等
  4. frontmatter 中 id 字段含引号（如 id: "感知机"）

用法：
  python3 wiki/scripts/lint_missing_chars.py           # 扫描所有页面
  python3 wiki/scripts/lint_missing_chars.py 感知机    # 只检查特定页面
"""
import re
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)


def check_page(md_file: Path) -> list[tuple[int, str]]:
    """返回 [(行号, 问题描述), ...]"""
    text = md_file.read_text(encoding="utf-8")
    issues = []
    lines = text.split("\n")

    # 1. 未闭合 wikilink（整页统计 [[ 和 ]] 数量）
    open_count = text.count("[[")
    close_count = text.count("]]")
    if open_count != close_count:
        issues.append((0, f"wikilink 不平衡：[[×{open_count} vs ]]×{close_count}"))

    # 2. 引号不平衡（全角）
    left_q = text.count("“")   # "
    right_q = text.count("”")  # "
    if left_q != right_q:
        issues.append((0, f"全角引号不平衡：“×{left_q} vs ”×{right_q}"))

    # 3. frontmatter id 含引号
    fm_end = text.find("---", 3)
    if text.startswith("---") and fm_end > 0:
        fm = text[3:fm_end]
        id_m = re.search(r'^id:\s*["\']', fm, re.MULTILINE)
        if id_m:
            line_no = text[:text.index(id_m.group()) + 3].count("\n") + 1
            issues.append((line_no, f"frontmatter id 字段含引号，建议去掉引号"))

    # 4. 行级：未闭合的 $（行内 LaTeX，奇数个 $ 则未闭合）
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("---") or stripped.startswith("```"):
            continue
        # 只统计行内 $（非 $$）
        singles = re.findall(r'(?<!\$)\$(?!\$)', line)
        if len(singles) % 2 != 0:
            issues.append((i + 1, f"行内 LaTeX $ 未闭合：{line[:60]}"))

    return issues


def main():
    args = sys.argv[1:]
    specific = next((a for a in args if not a.startswith("--")), None)

    if specific:
        slug = specific.replace(".md", "")
        path = PAGES / f"{slug}.md"
        if not path.exists():
            print(f"❌ {slug}.md not found")
            sys.exit(1)
        issues = check_page(path)
        if issues:
            print(f"{slug}.md — {len(issues)} 个问题：")
            for lineno, desc in issues:
                loc = f"line {lineno}" if lineno else "全文"
                print(f"  [{loc}] {desc}")
        else:
            print(f"✓ {slug}: 无问题")
        return

    print("扫描页面文本完整性...")
    all_issues = []
    for md_file in sorted(PAGES.rglob("*.md")):
        issues = check_page(md_file)
        if issues:
            all_issues.append((md_file.stem, issues))

    if not all_issues:
        print(f"✓ 所有页面无文本损坏问题（共扫描 {len(list(PAGES.rglob('*.md')))} 页）")
        return

    total = sum(len(i[1]) for i in all_issues)
    print(f"\n发现 {total} 个问题（{len(all_issues)} 个页面）：")
    for slug, issues in all_issues:
        print(f"\n  {slug}.md:")
        for lineno, desc in issues:
            loc = f"line {lineno}" if lineno else "全文"
            print(f"    [{loc}] {desc}")


if __name__ == "__main__":
    main()
