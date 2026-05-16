#!/usr/bin/env python3
"""
normalize_xhtml_links.py — epub 跨章节 xhtml 链接 → wiki 内链

将 Pandoc epub→Markdown 生成的 xhtml 跨章节链接转换为 [[wikilink]] 格式。
只转换 anchor 以 -00.xhtml 结尾的章节/附录根页面链接，节/图/页码 anchor 保持不变。

数据依赖:
  reads: wiki/public/pages/ 下的章节页面文件
  writes: 直接修改文件（--apply 模式）

用法:
    python3 wiki/scripts/normalize_xhtml_links.py --dry-run   # 预览
    python3 wiki/scripts/normalize_xhtml_links.py --apply     # 执行

来源: RFC-aima-0013, aima/wiki/scripts/normalize_xhtml_links.py
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]
PAGES_DIR = ROOT / "wiki" / "public" / "pages"

# 匹配 [display text](#AnchorId-00.xhtml)
# Anchor 模式: Chapter01-29, Appendix-A/B
RE_XHTML_LINK = re.compile(
    r'\[([^\]]+)\]\(#(Chapter\d{2}|Appendix-[AB])-00\.xhtml\)'
)


def anchor_to_page_id(anchor: str) -> str:
    """'Chapter01' → 'Chapter-1', 'Appendix-A' → 'Appendix-A'"""
    if anchor.startswith('Chapter'):
        n = int(anchor[len('Chapter'):])
        return f'Chapter-{n}'
    return anchor  # Appendix-A, Appendix-B already correct


def strip_markup(text: str) -> str:
    """去除 bold/italic 标记。"""
    text = re.sub(r'\*{1,3}', '', text)
    text = re.sub(r'_{1,3}', '', text)
    return text.strip()


def canonical_display(page_id: str) -> set[str]:
    """返回不需要别名的显示字符串。"""
    if page_id.startswith('Chapter-'):
        n = page_id[len('Chapter-'):]
        return {f'Chapter {n}', f'chapter {n}'}
    if page_id == 'Appendix-A':
        return {'Appendix A', 'appendix A'}
    if page_id == 'Appendix-B':
        return {'Appendix B', 'appendix B'}
    return set()


def make_wikilink(display: str, page_id: str) -> str:
    clean = strip_markup(display)
    if clean in canonical_display(page_id):
        return f'[[{page_id}]]'
    return f'[[{page_id}|{clean}]]'


def process_file(filepath: Path, dry_run: bool) -> int:
    """处理单个文件，返回修改的行数。"""
    original = filepath.read_text(encoding='utf-8')

    # 保留 frontmatter
    if original.startswith('---'):
        end = original.index('\n---', 3)
        frontmatter = original[:end + 4]
        body = original[end + 4:]
    else:
        frontmatter, body = '', original

    def replace(m: re.Match) -> str:
        display = m.group(1)
        anchor = m.group(2)
        page_id = anchor_to_page_id(anchor)
        return make_wikilink(display, page_id)

    new_body = RE_XHTML_LINK.sub(replace, body)
    if new_body == body:
        return 0

    changed = sum(1 for a, b in zip(body.splitlines(), new_body.splitlines()) if a != b)
    if not dry_run:
        filepath.write_text(frontmatter + new_body, encoding='utf-8')
    return changed


def main():
    ap = argparse.ArgumentParser(description="epub 跨章节 xhtml 链接 → wiki 内链")
    ap.add_argument("--dry-run", action="store_true", help="仅预览，不写入")
    ap.add_argument("--apply", action="store_true", help="执行转换")
    args = ap.parse_args()

    if not args.dry_run and not args.apply:
        print("错误: 请指定 --dry-run（预览）或 --apply（执行）", file=sys.stderr)
        sys.exit(1)

    if args.apply:
        args.dry_run = False

    files = sorted(PAGES_DIR.rglob("*.md"))
    total_files = total_lines = 0

    for f in files:
        n = process_file(f, args.dry_run)
        if n:
            label = "[dry-run] " if args.dry_run else ""
            print(f"  {label}{f.name}: ~{n} 行修改")
            total_files += 1
            total_lines += n

    print(f'\n{"[dry-run] " if args.dry_run else ""}{total_files} 个文件, ~{total_lines} 行修改。')

    # 报告残留的 xhtml 链接
    residual = []
    for f in files:
        text = f.read_text(encoding='utf-8')
        for line in text.splitlines():
            if re.search(r'\(#[A-Za-z0-9_-]+\.xhtml', line):
                residual.append(f'  {f.name}: {line[:120]}')
    if residual:
        print(f'\n残留 xhtml 链接（{len(residual)} 行 — 节/图/页码引用，预期保留）:')
        for l in residual[:10]:
            print(l)
        if len(residual) > 10:
            print(f'  ...（另有 {len(residual) - 10} 行）')
    else:
        print('\n无残留 xhtml 链接。')


if __name__ == '__main__':
    main()
