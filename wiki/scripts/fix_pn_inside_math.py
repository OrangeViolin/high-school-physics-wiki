#!/usr/bin/env python3
"""
fix_pn_inside_math — 清除误嵌入 $...$ 数学块内的 PN 标记，再重新分配 PN。

来源: RFC-aima-0021

根因: assign_pn.py 按空行切分段落，但 $...$ 行内数学可跨多段（含空行），
导致 PN 标记被放入数学块内，破坏 KaTeX 渲染。

依赖: 目标 wiki 的 wiki/scripts/assign_pn.py（在 $WIKI_ROOT/wiki/scripts/）。

用法:
    python3 wiki/scripts/fix_pn_inside_math.py              # 修复并重分配所有页面
    python3 wiki/scripts/fix_pn_inside_math.py --dry-run     # 预览
    python3 wiki/scripts/fix_pn_inside_math.py --chapter Chapter-9
"""

import argparse
import importlib.util
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_pages, get_wiki_root


def load_assign_pn():
    """从 $WIKI_ROOT/wiki/scripts/assign_pn.py 动态加载。"""
    assign_pn_path = get_wiki_root() / 'wiki' / 'scripts' / 'assign_pn.py'
    if not assign_pn_path.exists():
        print(f'Error: assign_pn.py not found at {assign_pn_path}', file=sys.stderr)
        print('此脚本依赖目标 wiki 提供 assign_pn.py。', file=sys.stderr)
        sys.exit(1)
    spec = importlib.util.spec_from_file_location('assign_pn', str(assign_pn_path))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def strip_pn_in_math(text: str) -> str:
    """从 $...$ 和 $$...$$ 块内删除 [NNN-PPP] 标记。"""
    text = re.sub(r'(?<!\\)\$\$[\s\S]*?(?<!\\)\$\$',
                  lambda m: re.sub(r'\[\w+-\d+\]', '', m.group(0)), text)
    text = re.sub(r'(?<!\\)\$[\s\S]*?(?<!\\)\$',
                  lambda m: re.sub(r'\[\w+-\d+\]', '', m.group(0)), text)
    return text


def verify_no_pn_in_math(text: str) -> list[str]:
    """若数学块内仍有 PN 标记则返回错误列表。"""
    errors = []
    for m in re.finditer(r'(?<!\\)\$([\s\S]*?)(?<!\\)\$', text):
        pns = re.findall(r'\[\w+-\d+\]', m.group(1))
        if pns:
            errors.append(f'  Still {len(pns)} PNs inside math: {pns}')
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--chapter', help='单页处理（如 Chapter-9）')
    parser.add_argument('--dry-run', action='store_true', help='预览，不写入文件')
    args = parser.parse_args()

    apn = load_assign_pn()
    pages_dir = get_pages()

    if args.chapter:
        stem = args.chapter.removesuffix('.md')
        found = list(pages_dir.rglob(f'{stem}.md'))
        pages = found if found else [pages_dir / f'{stem}.md']
    else:
        pages = sorted(pages_dir.rglob('*.md'))

    total_stripped = 0

    for path in pages:
        if not path.exists():
            print(f'SKIP {path.name}: not found')
            continue

        text = path.read_text(encoding='utf-8')

        fm, _ = apn.split_frontmatter(text)
        if not apn.get_pn_prefix(fm):
            continue

        before_count = sum(
            len(re.findall(r'\[\w+-\d+\]', m.group(1)))
            for m in re.finditer(r'\$([\s\S]*?)\$', text)
        )

        if before_count == 0:
            continue

        cleaned = strip_pn_in_math(text)

        remain = verify_no_pn_in_math(cleaned)
        if remain:
            print(f'ERROR {path.name}: cleanup incomplete')
            for r in remain:
                print(r)
            continue

        total_stripped += before_count
        print(f'{path.name}: stripped {before_count} PNs from inside math')

        if not args.dry_run:
            try:
                annotated, last_pn, assigned = apn.assign_pn(cleaned, start_pn=1)
                errors = apn.verify_sequence(annotated)
                if errors:
                    print(f'  WARNING: sequence errors: {errors}')
                path.write_text(annotated, encoding='utf-8')
                print(f'  Reassigned: {len(assigned)} PNs (001-{last_pn:03d})')
            except Exception as e:
                print(f'  ERROR: reassign failed: {e}')

    print(f'\nTotal: {total_stripped} PNs stripped from inside math blocks')


if __name__ == '__main__':
    main()
