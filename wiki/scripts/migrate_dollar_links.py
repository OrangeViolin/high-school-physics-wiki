#!/usr/bin/env python3
"""
批量将 wiki 正文中旧式 [[PageId#anchor]] 迁移为 [[PageId$anchor]]。

RFC-memex-0006: 统一所有链接为 #page$anchor 格式

用法:
  python3 wiki/scripts/migrate_dollar_links.py                     # dry-run 预览
  python3 wiki/scripts/migrate_dollar_links.py --apply             # 执行替换
  python3 wiki/scripts/migrate_dollar_links.py --pages-dir PATH    # 指定目录
"""

import argparse
import os
import re
import sys

# [[PageId#anchor]] 或 [[PageId#anchor|Display]]
RE_WIKILINK_HASH = re.compile(r'\[\[([^\[\]#|]+)#([^\[\]|]+?)(?:\|([^\[\]]*))?\]\]')


def migrate_file(filepath, dry_run=True):
    """扫描单个 .md 文件，替换 [[PageId#anchor]] 为 [[PageId$anchor]]。"""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    def repl(m):
        page = m.group(1)
        anchor = m.group(2)
        display = m.group(3)
        if display:
            return f'[[{page}${anchor}|{display}]]'
        return f'[[{page}${anchor}]]'

    new_content, count = RE_WIKILINK_HASH.subn(repl, content)
    if count == 0:
        return 0

    if not dry_run:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(new_content)
    return count


def scan_dir(pages_dir, dry_run=True):
    """扫描目录下所有 .md 文件。"""
    total_files = 0
    total_matches = 0
    matched_files = []

    for root, _dirs, files in os.walk(pages_dir):
        for fn in files:
            if not fn.endswith('.md'):
                continue
            fpath = os.path.join(root, fn)
            n = migrate_file(fpath, dry_run=True)  # 先 dry-run 计数
            if n > 0:
                total_matches += n
                total_files += 1
                matched_files.append((fpath, n))

    return total_files, total_matches, matched_files


def main():
    parser = argparse.ArgumentParser(
        description='迁移 [[PageId#anchor]] 为 [[PageId$anchor]] (RFC-memex-0006)'
    )
    parser.add_argument('--apply', action='store_true',
                        help='执行替换（默认 dry-run 预览）')
    parser.add_argument('--pages-dir', default='wiki/pages',
                        help='wiki/pages 目录路径（默认 wiki/pages）')
    args = parser.parse_args()

    pages_dir = args.pages_dir
    if not os.path.isdir(pages_dir):
        print(f'错误：目录不存在 {pages_dir}')
        sys.exit(1)

    print(f'扫描: {os.path.abspath(pages_dir)}')
    total_files, total_matches, matched_files = scan_dir(pages_dir, dry_run=True)

    if total_matches == 0:
        print('未发现 [[PageId#anchor]] 旧格式链接。无需迁移。')
        return

    print(f'\n发现 {total_matches} 处旧格式链接，分布于 {total_files} 个文件:')
    for fpath, n in sorted(matched_files, key=lambda x: x[1], reverse=True):
        rel = os.path.relpath(fpath, pages_dir)
        print(f'  {rel}: {n} 处')

    if not args.apply:
        print(f'\n[DRY-RUN] 未执行修改。加上 --apply 执行替换。')
        return

    # 执行替换
    applied = 0
    for fpath, _count in matched_files:
        n = migrate_file(fpath, dry_run=False)
        applied += n

    print(f'\n已替换 {applied} 处旧格式链接。')
    print('注意：router 继续支持旧 #page#anchor 格式向后兼容。')


if __name__ == '__main__':
    main()
