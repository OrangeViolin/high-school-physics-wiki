"""
LNT7: fix_quote_breaks.py — 段首引号碎片修复

扫描 wiki 页面，将空行后以右引号开头的段落合并回上一段。
支持中文（」/』）和英文弯引号（"/’）。

用法：
    python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/
    python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/ --dry-run
    python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/ --verify
    python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/Chapter-1.md
"""

import argparse
import glob
import os
import re
import sys

# 中文右引号：独立成段必为碎片
CJK_CLOSING = set('」』')

# 英文弯右引号：需额外判断才合并
EN_CLOSING = set('"’')  # " 和 '

ALL_CLOSING = CJK_CLOSING | EN_CLOSING

# 跳过的段落模式（围栏块内不处理）
FENCE_START = re.compile(r'^```|^:::')
FRONTMATTER_SEP = '---'


def _is_fragment(quote_char: str, rest: str) -> bool:
    """判断右引号后的内容是否为碎片（而非新段落开头）。"""
    if quote_char in CJK_CLOSING:
        return True  # 中文右引号独立成段必为碎片
    # 英文弯引号：内容过长或以大写开头则视为独立段落
    if len(rest) > 60:
        return False
    if rest and rest[0].isupper():
        return False
    return True


def fix_content(content: str) -> tuple[str, int]:
    """
    修复文本中的段首引号碎片。
    返回 (修复后内容, 修复次数)。
    """
    lines = content.split('\n')
    result = []
    count = 0
    in_fence = False
    in_frontmatter = False
    i = 0

    while i < len(lines):
        line = lines[i]

        # frontmatter 边界
        if i == 0 and line.strip() == FRONTMATTER_SEP:
            in_frontmatter = True
            result.append(line)
            i += 1
            continue
        if in_frontmatter:
            result.append(line)
            if line.strip() == FRONTMATTER_SEP and i > 0:
                in_frontmatter = False
            i += 1
            continue

        # 围栏块边界
        if FENCE_START.match(line.strip()):
            in_fence = not in_fence
            result.append(line)
            i += 1
            continue
        if in_fence:
            result.append(line)
            i += 1
            continue

        # 核心检测：当前行为空行，下一行以右引号开头
        if line.strip() == '' and i + 1 < len(lines):
            next_line = lines[i + 1]
            stripped = next_line.lstrip()
            if stripped and stripped[0] in ALL_CLOSING:
                quote_char = stripped[0]
                rest = stripped[1:].lstrip()
                if _is_fragment(quote_char, rest):
                    # 合并：右引号归还给上一段，剩余文字续接
                    suffix = quote_char
                    if quote_char in EN_CLOSING and rest:
                        suffix += ' '
                    suffix += rest
                    if result:
                        result[-1] += suffix
                    else:
                        result.append(suffix)
                    count += 1
                    i += 2  # 跳过空行和碎片行
                    continue

        result.append(line)
        i += 1

    return '\n'.join(result), count


def fix_file(filepath: str, dry_run: bool = False) -> int:
    """处理单个文件，返回修复次数。"""
    with open(filepath, encoding='utf-8') as f:
        original = f.read()

    fixed, count = fix_content(original)

    if count > 0 and not dry_run:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(fixed)

    return count


def verify_file(filepath: str) -> int:
    """返回文件中剩余的段首右引号碎片数。"""
    content = open(filepath, encoding='utf-8').read()
    pattern = re.compile(r'\n\n\s*[' + re.escape(''.join(ALL_CLOSING)) + r']')
    return len(pattern.findall(content))


def collect_files(path: str) -> list[str]:
    if os.path.isfile(path):
        return [path]
    return sorted(glob.glob(os.path.join(path, '**', '*.md'), recursive=True))


def main():
    parser = argparse.ArgumentParser(description='LNT7: 段首引号碎片修复')
    parser.add_argument('path', help='目标文件或目录')
    parser.add_argument('--dry-run', action='store_true', help='预览修改，不写入文件')
    parser.add_argument('--verify', action='store_true', help='验证模式：统计剩余碎片数，返回非零表示有问题')
    args = parser.parse_args()

    files = collect_files(args.path)
    if not files:
        print(f'未找到 .md 文件：{args.path}', file=sys.stderr)
        sys.exit(1)

    if args.verify:
        total = sum(verify_file(f) for f in files)
        print(f'剩余段首引号碎片：{total}')
        sys.exit(0 if total == 0 else 1)

    total_fixed = 0
    for filepath in files:
        count = fix_file(filepath, dry_run=args.dry_run)
        if count > 0:
            tag = '[dry-run] ' if args.dry_run else ''
            print(f'{tag}✓ {os.path.relpath(filepath)}（{count} 处）')
        total_fixed += count

    print(f'\n共修复：{total_fixed} 处' + ('（未写入）' if args.dry_run else ''))


if __name__ == '__main__':
    main()
