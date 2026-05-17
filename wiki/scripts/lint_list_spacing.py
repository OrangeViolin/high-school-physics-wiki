#!/usr/bin/env python3
"""
lint_list_spacing — 补全列表标记后缺失的空格。

来源: RFC-aima-0002
修复 epub→Pandoc→Markdown 转换中列表标记（数字序号、节号、•）
后缺少空格的问题，使 markdown-it 能正确渲染有序列表。

用法:
    python3 wiki/scripts/lint_list_spacing.py docs/wiki/pages/
    python3 wiki/scripts/lint_list_spacing.py docs/wiki/pages/Chapter-1.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_pages

# 修复规则（仅匹配行首，frontmatter 和代码块内跳过）
RULES: list[tuple[re.Pattern, str]] = [
    # 数字列表标记后缺空格：`1.Apply` → `1. Apply`
    (re.compile(r'^(\s*)(\d+\.)([A-Za-z\[])'), r'\1\2 \3'),
    # 节号后缺空格：`1.1[text]` → `1.1 [text]`
    (re.compile(r'^(\s*)(\d+\.\d[\d.]*)([^\s\d\n.])'), r'\1\2 \3'),
    # 实心点后缺空格：`•item` → `• item`（注意：排除 `*` 以保护斜体前言）
    (re.compile(r'^(\s*)(•)([^ \n])'), r'\1\2 \3'),
]


def fix_file(path: Path) -> int:
    """修复单个文件，返回修复行数。"""
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines(keepends=True)
    fixed_count = 0
    in_frontmatter = False
    frontmatter_done = False
    in_code = False

    result: list[str] = []
    for i, line in enumerate(lines):
        stripped = line.rstrip('\n')

        # frontmatter 检测
        if i == 0 and stripped == '---':
            in_frontmatter = True
            result.append(line)
            continue
        if in_frontmatter:
            if stripped == '---':
                in_frontmatter = False
                frontmatter_done = True
            result.append(line)
            continue

        # 代码块检测
        if stripped.startswith('```'):
            in_code = not in_code
            result.append(line)
            continue
        if in_code:
            result.append(line)
            continue

        # 应用修复规则
        new_line = line
        for pattern, replacement in RULES:
            new_line = pattern.sub(replacement, new_line, count=1)
        if new_line != line:
            fixed_count += 1
        result.append(new_line)

    if fixed_count:
        path.write_text(''.join(result), encoding='utf-8')
    return fixed_count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', nargs='?',
                        help='目标目录/文件（默认: $WIKI_ROOT/docs/wiki/pages/）')
    args = parser.parse_args()

    target = Path(args.target) if args.target else get_pages()
    files = sorted(target.rglob('*.md')) if target.is_dir() else [target]

    total = 0
    for f in files:
        n = fix_file(f)
        if n:
            print(f'[fix] {f.name}: {n} 处')
            total += n

    print(f'[ok] 共修复 {total} 处列表标记空格')


if __name__ == '__main__':
    main()
