#!/usr/bin/env python3
"""
normalize_math_blank_lines — 压缩 $...$ LaTeX 数学块内的空行。

来源: RFC-aima-0021

根因: $...$ 公式（LaTeX 命令开头）有时包含多行公式中的空行，导致
parser.js 转换为 <span class="math-inline"> 后，markdown-it 将 <span>
跨段落分割，KaTeX 无法渲染残缺标签。

修复: 将 $\\...$ 块内的 \\n\\n 压缩为 \\n。

用法:
    python3 wiki/scripts/normalize_math_blank_lines.py              # 处理所有页面
    python3 wiki/scripts/normalize_math_blank_lines.py --dry-run    # 预览
    python3 wiki/scripts/normalize_math_blank_lines.py Chapter-9   # 单页
    python3 wiki/scripts/normalize_math_blank_lines.py /path/to/pages/  # 指定目录
"""

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_pages


def compact_math_blank_lines(text: str) -> tuple[str, int]:
    """压缩 $\\...$ LaTeX 数学块内的空行，返回 (fixed_text, count)。"""
    removed = 0

    def _compact(m):
        nonlocal removed
        content = m.group(0)
        compacted = re.sub(r'\n\n+', '\n', content)
        if compacted != content:
            removed += content.count('\n\n')
        return compacted

    fixed = re.sub(r'\$\\[\s\S]*?\$', _compact, text)
    return fixed, removed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', nargs='?',
                        help='目标目录、单页文件或页面 slug（默认: $WIKI_ROOT/docs/wiki/pages/）')
    parser.add_argument('--dry-run', action='store_true', help='预览，不写入文件')
    args = parser.parse_args()

    pages_dir = get_pages()

    if args.target:
        t = Path(args.target)
        if t.exists():
            pages = sorted(t.rglob('*.md')) if t.is_dir() else [t]
        else:
            # 按 slug 查找
            stem = args.target.removesuffix('.md')
            found = list(pages_dir.rglob(f'{stem}.md'))
            pages = found if found else [pages_dir / f'{stem}.md']
    else:
        pages = sorted(pages_dir.rglob('*.md'))

    total_removed = 0
    total_files = 0

    for path in pages:
        if not path.exists():
            print(f'SKIP {path.name}: not found')
            continue

        text = path.read_text(encoding='utf-8')
        fixed, removed = compact_math_blank_lines(text)

        if removed == 0:
            continue

        total_removed += removed
        total_files += 1
        print(f'{path.name}: removed {removed} blank lines from math blocks')

        if not args.dry_run:
            path.write_text(fixed, encoding='utf-8')

    if args.dry_run:
        print(f'\n[DRY-RUN] Would fix {total_files} files, remove {total_removed} blank lines')
    else:
        print(f'\nFixed {total_files} files, removed {total_removed} blank lines total')


if __name__ == '__main__':
    main()
