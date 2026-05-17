#!/usr/bin/env python3
"""
lint_partial_wikilinks.py — 扫描并修复英文单词内部的 wikilink。

检查项：
  单词中间的 wikilink，如 TATTE[[密码学|RSA]]LL、GR[[OSS]]BERG。
  这类链接会将英文单词拆散，应全部避免。

用法：
  python3 wiki/scripts/lint_partial_wikilinks.py              # 扫描所有页面
  python3 wiki/scripts/lint_partial_wikilinks.py --fix        # 扫描+修复
  python3 wiki/scripts/lint_partial_wikilinks.py 词条名       # 只检查特定页面
  python3 wiki/scripts/lint_partial_wikilinks.py --fix 词条名 # 只修复特定页面
"""

import re
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
PAGES = get_pages(WIKI_ROOT)

# 匹配模式：字母 + wikilink + 字母（wikilink 在单词内部）
# 例如：S[[集成电路|IC]]P → S + [[集成电路|IC]] + P
# 例如：GR[[OSS]]BERG → GR + [[OSS]] + BERG
PARTIAL_RE = re.compile(r'(?<=[A-Za-z])\[\[([^\]]+)\]\](?=[A-Za-z])')


def _display_text(link_content: str) -> str:
    """从 [[target|display]] 或 [[target]] 中提取纯文本"""
    if '|' in link_content:
        return link_content.split('|', 1)[1]
    return link_content


def check_page(md_file: Path) -> list[tuple[int, str, str, str]]:
    """返回 [(行号, 链接内容, 被拆散的单词, 上下文)]"""
    text = md_file.read_text(encoding="utf-8")
    issues = []

    for m in PARTIAL_RE.finditer(text):
        line_no = text[:m.start()].count("\n") + 1
        linked = m.group(1)
        display = _display_text(linked)
        ctx_start = max(0, m.start() - 8)
        ctx_end = min(len(text), m.end() + 8)
        ctx = text[ctx_start:ctx_end].replace("\n", " ")

        # 提取被拆散的完整词
        before = re.search(r'[A-Za-z]+\Z', text[max(0, m.start()-15):m.start()])
        after  = re.search(r'\A[A-Za-z]+', text[m.end():m.end()+15])
        word = (before.group() if before else '') + '【' + display + '】' + (after.group() if after else '')

        issues.append((line_no, linked, word, ctx))

    return issues


def fix_page(pages_dir: Path, slug: str) -> bool:
    """修复单个页面的单词内部 wikilink，返回是否修改"""
    path = pages_dir / f"{slug}.md"
    if not path.exists():
        return False

    text = path.read_text(encoding="utf-8")
    original = text

    # 替换逻辑：字母[[target|display]]字母 → 字母display字母
    # 先处理带 pipe 的，再处理不带 pipe 的
    def replace_match(m: re.Match) -> str:
        before = text[max(0, m.start()-1):m.start()]
        after  = text[m.end():m.end()+1]
        left_char = before[-1] if before else ''
        right_char = after[0] if after else ''
        display = _display_text(m.group(1))
        return left_char + display + right_char

    fixed_text = PARTIAL_RE.sub(replace_match, text)
    if fixed_text != original:
        path.write_text(fixed_text, encoding="utf-8")
        return True
    return False


def scan_pages(pages_dir: Path) -> list[tuple[str, list]]:
    """扫描所有有问题页面"""
    results = []
    for md_file in sorted(pages_dir.rglob("*.md")):
        slug = md_file.stem
        # 检查前先读原始内容缓存，防止重复读
        issues = check_page(md_file)
        if issues:
            results.append((slug, issues))
    return results


def auto_fix_all(pages_dir: Path) -> tuple[list[str], int]:
    """批量修复，返回 (修复列表, 修复处总数)"""
    fixed = []
    total_count = 0
    for md_file in sorted(pages_dir.rglob("*.md")):
        slug = md_file.stem
        before = check_page(md_file)
        count_before = len(before)
        if count_before == 0:
            continue
        if fix_page(pages_dir, slug):
            fixed.append(slug)
            total_count += count_before
    return fixed, total_count


def main():
    args = sys.argv[1:]
    do_fix = "--fix" in args
    specific = None
    for a in args:
        if a and not a.startswith("--"):
            specific = a

    if specific:
        slug = specific.replace(".md", "")
        path = PAGES / f"{slug}.md"
        if not path.exists():
            print(f"❌ {slug}.md not found")
            sys.exit(1)

        if do_fix:
            changed = fix_page(PAGES, slug)
            if changed:
                remaining = check_page(path)
                if remaining:
                    print(f"⚠ {slug}: 部分修复，仍有 {len(remaining)} 处残留")
                    for lineno, _, word, ctx in remaining:
                        print(f"  line {lineno}: {word}")
                else:
                    print(f"✓ {slug}: 已修复")
            else:
                print(f"✓ {slug}: 无需要修复的问题")
            return

        issues = check_page(path)
        if issues:
            print(f"{slug}.md — {len(issues)} 个问题：")
            for lineno, _, word, ctx in issues:
                print(f"  line {lineno}: {word}")
                print(f"    上下文: ...{ctx}...")
        else:
            print(f"✓ {slug}: 无问题")
        return

    print("扫描英文单词内部 wikilink 问题...")
    results = scan_pages(PAGES)

    if not results:
        print(f"✓ 所有页面无单词内部 wikilink（共扫描 {len(list(PAGES.rglob('*.md')))} 页）")
        return

    total = sum(len(i[1]) for i in results)
    print(f"\n发现 {total} 个问题（{len(results)} 个页面）：")
    for slug, issues in results[:10]:
        print(f"\n  {slug}.md ({len(issues)} 处):")
        for lineno, _, word, ctx in issues[:3]:
            print(f"    line {lineno}: {word}")

    if len(results) > 10:
        print(f"\n  ... 及 {len(results) - 10} 个其他页面")

    if do_fix:
        print("\n--- 开始自动修复 ---")
        fixed_list, fix_count = auto_fix_all(PAGES)
        print(f"已修复 {len(fixed_list)} 个页面，共 {fix_count} 处")

        remaining = scan_pages(PAGES)
        if remaining:
            rem_total = sum(len(i[1]) for i in remaining)
            print(f"\n⚠ 仍有 {rem_total} 处残留（{len(remaining)} 个页面）")
            for slug, issues in remaining[:5]:
                for lineno, _, word, ctx in issues[:2]:
                    print(f"  {slug}.md:{lineno}: {word}")
        else:
            print("\n✓ 全部修复完成，零残留")
    else:
        print(f"\n使用 --fix 参数自动修复 ({len(results)} 个页面)")


if __name__ == "__main__":
    main()
