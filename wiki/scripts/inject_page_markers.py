#!/usr/bin/env python3
"""
POST-PN step: inject [p:N] page-marker syntax at the start of PN paragraphs
that correspond to page boundaries in the original epub.

Must run AFTER assign_pn.py (PRE7), because it needs PN numbers to be assigned.
Requires docs/wiki/data/page_map.json (built by build_page_map.py).

[p:N] marks where print-page N begins.  The page-marker plugin renders this as
a navigable anchor <span id="page-N" class="page-marker">, so that links like
[page 24](#page-24) or [page 237](#Chapter-7#page-237) resolve correctly.

来源: RFC-aima-0022

Usage:
    python3 wiki/scripts/inject_page_markers.py [--dry-run]
"""

import argparse
import json
import re
import sys
from pathlib import Path

from page_utils import get_pages, get_wiki_data

RE_PN_START = re.compile(r'^(\[[A-Z]?\d{2,3}-\d{3,4}\])(\[p:\d+\])?', re.MULTILINE)


def build_pn_to_page(page_map: dict) -> dict[str, str]:
    """Invert page_map: pn → page_number string."""
    inv: dict[str, str] = {}
    for _stem, pages in page_map.items():
        for anchor_id, pn in pages.items():
            if pn not in inv:
                inv[pn] = anchor_id.replace('page_', '')
    return inv


def inject(body: str, pn_to_page: dict[str, str]) -> str:
    def replace(m: re.Match) -> str:
        pn_tag = m.group(1)
        existing = m.group(2)
        pn = pn_tag[1:-1]
        page_num = pn_to_page.get(pn)
        if page_num is None:
            return m.group(0)
        marker = f'[p:{page_num}]'
        if existing == marker:
            return m.group(0)
        return pn_tag + marker

    return RE_PN_START.sub(replace, body)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('--wiki-root', default=None,
                        help='wiki 根目录（默认 $WIKI_ROOT 或 cwd）')
    args = parser.parse_args()

    wiki_root = Path(args.wiki_root) if args.wiki_root else None
    page_map_path = get_wiki_data(wiki_root) / 'page_map.json'
    pages_dir = get_pages(wiki_root)

    if not page_map_path.exists():
        print(f'ERROR: {page_map_path} not found. Run build_page_map.py first.', file=sys.stderr)
        sys.exit(1)

    page_map = json.loads(page_map_path.read_text())
    pn_to_page = build_pn_to_page(page_map)
    print(f'Loaded {len(pn_to_page)} PN→page mappings')

    total = changed = 0
    for path in sorted(pages_dir.rglob('*.md')):
        original = path.read_text(encoding='utf-8')
        if original.startswith('---'):
            end = original.index('\n---', 3)
            front, body = original[:end + 4], original[end + 4:]
        else:
            front, body = '', original

        new_body = inject(body, pn_to_page)
        if new_body != body:
            n = sum(1 for a, b in zip(body.splitlines(), new_body.splitlines()) if a != b)
            if not args.dry_run:
                path.write_text(front + new_body, encoding='utf-8')
            label = '[dry-run] ' if args.dry_run else ''
            print(f'  {label}{path.name}: {n} markers')
            changed += 1
        total += 1

    verb = 'Would update' if args.dry_run else 'Updated'
    print(f'\n{verb} {changed}/{total} files with [p:N] page markers.')


if __name__ == '__main__':
    main()
