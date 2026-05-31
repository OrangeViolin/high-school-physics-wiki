#!/usr/bin/env python3
"""
normalize_paragraph_spacing.py — 确保章节页面相邻段落间有 Markdown 空行。

来源: RFC-liangjing-0001

epub/PDF 转换工具输出的段落间常只有单个 \\n，而非 Markdown 要求的双 \\n（空行），
导致 Wiki 引擎渲染时段落黏连。

本脚本扫描目录下的所有 .md 文件，在相邻非空行之间插入空行（跳过标题行和 frontmatter）。
幂等：已合规的文件不会产生任何 diff。

用法:
    WIKI_ROOT=/path/to/wiki python3 $MEMEX_ROOT/wiki/scripts/normalize_paragraph_spacing.py
    python3 $MEMEX_ROOT/wiki/scripts/normalize_paragraph_spacing.py --dir docs/wiki/pages/
    python3 $MEMEX_ROOT/wiki/scripts/normalize_paragraph_spacing.py --dry-run
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path


def needs_normalization(lines: list[str]) -> bool:
    """Check if file has adjacent non-empty lines without blank line separator."""
    in_frontmatter = False
    for i in range(len(lines) - 1):
        line = lines[i].rstrip()
        next_line = lines[i + 1].rstrip()

        # Track frontmatter boundaries
        if i == 0 and line == '---':
            in_frontmatter = True
            continue
        if in_frontmatter and line == '---':
            in_frontmatter = False
            continue
        if in_frontmatter:
            continue

        # Skip headings — they naturally break
        if line.startswith('#'):
            continue

        # Adjacent non-empty lines without blank line between
        if line and next_line and not re.match(r'^\s*$', lines[i + 1]):
            return True
    return False


def normalize_file(content: str) -> str:
    """Insert blank line between adjacent non-empty lines."""
    lines = content.split('\n')
    if not needs_normalization(lines):
        return content

    result: list[str] = []
    in_frontmatter = False

    for i, raw in enumerate(lines):
        result.append(raw)
        line = raw.rstrip()

        # Track frontmatter
        if i == 0 and line == '---':
            in_frontmatter = True
            continue
        if in_frontmatter and line == '---':
            in_frontmatter = False
            continue
        if in_frontmatter:
            continue

        # Check if we need a blank line after this line
        if i < len(lines) - 1:
            next_raw = lines[i + 1]
            next_line = next_raw.rstrip()
            if line and next_line and not line.startswith('#') and not re.match(r'^\s*$', next_raw):
                result.append('')

    return '\n'.join(result)


def process_file(filepath: Path, dry_run: bool = False) -> bool:
    """Process a single file. Returns True if modified."""
    content = filepath.read_text(encoding='utf-8')
    normalized = normalize_file(content)
    if normalized != content:
        if dry_run:
            print(f'  DRY-RUN: would fix {filepath}')
        else:
            filepath.write_text(normalized, encoding='utf-8')
            print(f'  Fixed  {filepath}')
        return True
    return False


def main():
    parser = argparse.ArgumentParser(description='Normalize paragraph spacing in wiki pages.')
    parser.add_argument('--dir', default='',
                        help='Target directory (default: $WIKI_ROOT/docs/wiki/pages/)')
    parser.add_argument('--dry-run', action='store_true',
                        help='Preview changes without modifying files')
    parser.add_argument('--skip-frontmatter', action='store_true', default=True,
                        help='Skip lines inside frontmatter (default: true)')
    args = parser.parse_args()

    # Resolve target directory
    target_dir = args.dir
    if not target_dir:
        wiki_root = os.environ.get('WIKI_ROOT', '')
        if wiki_root:
            target_dir = os.path.join(wiki_root, 'docs/wiki/pages')
        else:
            print('ERROR: specify --dir or set $WIKI_ROOT', file=sys.stderr)
            sys.exit(1)

    pages_dir = Path(target_dir)
    if not pages_dir.is_dir():
        print(f'ERROR: directory not found: {pages_dir}', file=sys.stderr)
        sys.exit(1)

    if args.dry_run:
        print(f'DRY-RUN mode — no files will be modified')

    md_files = sorted(pages_dir.rglob('*.md'))
    fixed = 0
    for fp in md_files:
        if process_file(fp, dry_run=args.dry_run):
            fixed += 1

    print(f'\nScanned {len(md_files)} files, {fixed} needed normalization')
    return 0 if fixed == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
