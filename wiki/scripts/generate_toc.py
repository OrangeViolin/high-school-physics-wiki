#!/usr/bin/env python3
"""
generate_toc.py — 从 chapter_map.json + section_anchor_map.json 自动生成 TOC.md

来源: RFC-aima-0022

Usage:
    python3 wiki/scripts/generate_toc.py --pn-prefix P02 --lang en

Options:
    --pn-prefix PREFIX    TOC 页自身 PN 前缀，如 P02（必须）
    --lang LANG           语言：en / zh / ja（默认 en）
    --toc-id ID           覆盖 TOC 页面 id（默认按 lang 自动选择）
    --chapter-map PATH    chapter_map.json 路径（默认 $WIKI_ROOT/docs/wiki/data/chapter_map.json）
    --anchor-map PATH     section_anchor_map.json 路径（默认 $WIKI_ROOT/docs/wiki/data/section_anchor_map.json）
    --output PATH         输出文件路径（默认按 lang 自动选择到 $WIKI_ROOT/docs/wiki/pages/）
    --parts-config PATH   可选 JSON，定义 Part 分组（若不提供则跳过 Part 层级）
    --wiki-root PATH      wiki 根目录（默认 $WIKI_ROOT 或 cwd）
    --dry-run             只输出到控制台不写文件
"""

import argparse
import json
import re
import sys
from pathlib import Path

from page_utils import get_pages, get_wiki_data

LANG_DEFAULTS = {
    'en': {'toc_id': 'TOC',  'label': 'Table of Contents', 'filename': 'TOC.md'},
    'zh': {'toc_id': '目录', 'label': '目录',              'filename': '目录.md'},
    'ja': {'toc_id': '目次', 'label': '目次',              'filename': '目次.md'},
}

ROMAN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X',
         'XI', 'XII', 'XIII', 'XIV', 'XV']


def clean_heading(heading: str) -> str:
    """Strip leading section-number patterns (e.g. '1.1', 'A.1.1') from heading text."""
    cleaned = re.sub(r'^[A-Z]?\d+[\.\d]*\s*', '', heading).strip()
    return cleaned if cleaned else heading


def main():
    wiki_root_default = None
    wiki_data = get_wiki_data(wiki_root_default)
    pages_dir = get_pages(wiki_root_default)

    parser = argparse.ArgumentParser(
        description='Generate TOC.md from chapter_map + section_anchor_map'
    )
    parser.add_argument('--pn-prefix', required=True,
                        help='TOC page PN prefix, e.g. P02')
    parser.add_argument('--lang', default='en', choices=['en', 'zh', 'ja'])
    parser.add_argument('--toc-id', default=None,
                        help='Override TOC page id')
    parser.add_argument('--chapter-map', default=str(wiki_data / 'chapter_map.json'),
                        help='Path to chapter_map.json')
    parser.add_argument('--anchor-map', default=str(wiki_data / 'section_anchor_map.json'),
                        help='Path to section_anchor_map.json')
    parser.add_argument('--output', default=None,
                        help='Output file path (default: $WIKI_ROOT/docs/wiki/pages/<toc_filename>)')
    parser.add_argument('--parts-config', default=None,
                        help='Optional JSON defining Part groupings '
                             '(key=3-digit chapter num, value={label, roman?})')
    parser.add_argument('--wiki-root', default=None,
                        help='wiki 根目录（默认 $WIKI_ROOT 或 cwd）')
    parser.add_argument('--dry-run', action='store_true',
                        help='Print to stdout only, do not write file')
    args = parser.parse_args()

    # Re-resolve paths if --wiki-root was given
    if args.wiki_root:
        wiki_root = Path(args.wiki_root)
        wiki_data = get_wiki_data(wiki_root)
        pages_dir = get_pages(wiki_root)
        if args.chapter_map == str(get_wiki_data() / 'chapter_map.json'):
            args.chapter_map = str(wiki_data / 'chapter_map.json')
        if args.anchor_map == str(get_wiki_data() / 'section_anchor_map.json'):
            args.anchor_map = str(wiki_data / 'section_anchor_map.json')

    lang_conf = LANG_DEFAULTS.get(args.lang, LANG_DEFAULTS['en'])
    toc_id = args.toc_id or lang_conf['toc_id']
    label   = lang_conf['label']
    filename = lang_conf['filename']

    chapter_map_path = Path(args.chapter_map)
    anchor_map_path  = Path(args.anchor_map)

    for p in (chapter_map_path, anchor_map_path):
        if not p.exists():
            print(f'Error: {p} not found', file=sys.stderr)
            sys.exit(1)

    with open(chapter_map_path, encoding='utf-8') as f:
        chapter_map: dict = json.load(f)
    with open(anchor_map_path, encoding='utf-8') as f:
        anchor_map: dict = json.load(f)

    parts_config: dict = {}
    if args.parts_config:
        with open(args.parts_config, encoding='utf-8') as f:
            parts_config = json.load(f)

    chapters = sorted(
        [(k, v) for k, v in chapter_map.items() if re.match(r'^\d{3}$', k)],
        key=lambda x: x[0]
    )

    sections_by_page: dict[str, list] = {}
    for key in sorted(anchor_map.keys()):
        info = anchor_map[key]
        pid = info['page_id']
        sections_by_page.setdefault(pid, []).append(info)

    pn_prefix = args.pn_prefix
    counter = 0

    def next_pn() -> str:
        nonlocal counter
        counter += 1
        return f'[{pn_prefix}-{counter:03d}]'

    lines: list[str] = []
    part_idx = 0

    for ch_num, page_id in chapters:
        if ch_num in parts_config:
            part_info = parts_config[ch_num]
            roman = part_info.get('roman') or (ROMAN[part_idx] if part_idx < len(ROMAN) else f'Part{part_idx+1}')
            part_label = part_info.get('label', '')
            lines.append(f'{next_pn()}{roman}[[{page_id}|{part_label}]]')
            part_idx += 1

        ch_int = int(ch_num)
        lines.append(f'{next_pn()}\t**{ch_int}**[[{page_id}]]')

        for sec_info in sections_by_page.get(page_id, []):
            anchor_id = 'a-' + sec_info['anchor_id']
            sec_num   = sec_info['sec_num']
            heading   = clean_heading(sec_info['heading'])
            lines.append(f'{next_pn()}\t\t{sec_num} [[{page_id}#{anchor_id}|{heading}]]')

    if args.lang == 'zh':
        aliases = f'["目录", "Table of Contents", "TOC"]'
    elif args.lang == 'ja':
        aliases = f'["目次", "Table of Contents", "TOC"]'
    else:
        aliases = f'["TOC", "Table of Contents", "Contents"]'

    frontmatter = (
        f'---\n'
        f'id: {toc_id}\n'
        f'type: overview\n'
        f"label: '{label}'\n"
        f'aliases: {aliases}\n'
        f"description: 'Table of Contents'\n"
        f'quality: stub\n'
        f"pn_prefix: '{pn_prefix}'\n"
        f'---'
    )

    content = frontmatter + '\n' + '\n'.join(lines) + '\n'

    if args.dry_run:
        print(content)
    else:
        output_path = (
            Path(args.output) if args.output
            else pages_dir / filename
        )
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f'Generated: {output_path} ({counter} entries)')


if __name__ == '__main__':
    main()
