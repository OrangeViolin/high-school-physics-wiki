#!/usr/bin/env python3
"""
Convert [text](#XhtmlStem.xhtml_page_N) links to wiki PN anchors.

Same-chapter:  [text](#pn-NNN-PPP)
Cross-chapter: [text](#PageId#pn-NNN-PPP)
Unresolved:    link removed, display text kept

Usage:
    python3 wiki/scripts/normalize_page_links.py [--dry-run] [--stats] [FILE ...]
    If no FILEs given, processes all docs/wiki/pages/*.md
"""

import argparse
import json
import re
import sys
from pathlib import Path
from page_utils import get_wiki_root, get_pages, get_public

WIKI_ROOT = get_wiki_root()
PAGE_MAP_PATH = get_public(WIKI_ROOT) / "data/page_map.json"
CHAPTER_MAP_PATH = get_public(WIKI_ROOT) / "data/chapter_map.json"
WIKI_PAGES_DIR = get_pages(WIKI_ROOT)

# [display text](#XhtmlStem.xhtml_page_N)  — note: stem may include Appendix-A, Bibliography, etc.
RE_PAGE_LINK = re.compile(
    r'\[([^\]]+)\]\(#([A-Za-z0-9_-]+)\.xhtml_(page_\d+)\)'
)

# PN pattern like NNN-PPP; chapter prefix is the NNN part (zero-padded)
RE_PN = re.compile(r'^([A-Z]?\d{2,3})-(\d{3,4})$')


def xhtml_stem_to_chap_num(stem: str) -> str | None:
    m = re.match(r'Chapter(\d{2})', stem)
    if m:
        return str(int(m.group(1))).zfill(3)
    if stem.startswith('Appendix-A'):
        return '030'
    if stem.startswith('Appendix-B'):
        return '031'
    if stem.startswith('Bibliography'):
        return '032'
    if stem.startswith('Index'):
        return '033'
    if re.match(r'Preface', stem, re.IGNORECASE):
        return 'P03'
    return None


def chap_num_to_page_id(chap_num: str, chapter_map: dict) -> str | None:
    return chapter_map.get(chap_num)


def source_page_chap_num(md_filename: str) -> str | None:
    """Derive chapter number from wiki page filename like Chapter-1.md → '001'."""
    stem = Path(md_filename).stem  # e.g. 'Chapter-1'
    m = re.match(r'Chapter-(\d+)$', stem)
    if m:
        return str(int(m.group(1))).zfill(3)
    if stem == 'Appendix-A':
        return '030'
    if stem == 'Appendix-B':
        return '031'
    if stem == 'Bibliography':
        return '032'
    if stem == 'Index':
        return '033'
    if stem == 'Preface':
        return 'P03'
    return None


def make_replacement(display: str, pn: str, source_chap: str | None,
                     chapter_map: dict) -> str:
    """Build the replacement link string."""
    target_chap = pn.split('-')[0]  # '001'
    target_page_id = chap_num_to_page_id(target_chap, chapter_map)
    anchor = f'pn-{pn}'

    if source_chap is not None and source_chap == target_chap:
        # Same chapter → local anchor
        return f'[{display}](#{anchor})'
    elif target_page_id:
        # Cross-chapter
        return f'[{display}](#{target_page_id}#{anchor})'
    else:
        # No page ID known, use bare anchor
        return f'[{display}](#{anchor})'


def convert_file(path: Path, page_map: dict, chapter_map: dict,
                 dry_run: bool = False) -> tuple[int, int, int]:
    """Convert page links in one file. Returns (total, resolved, unresolved)."""
    text = path.read_text(encoding='utf-8')
    source_chap = source_page_chap_num(path.name)

    total = 0
    resolved = 0
    unresolved = 0

    def replace(m: re.Match) -> str:
        nonlocal total, resolved, unresolved
        total += 1
        display, stem, anchor_id = m.group(1), m.group(2), m.group(3)
        pn = page_map.get(stem, {}).get(anchor_id)
        if pn:
            resolved += 1
            return make_replacement(display, pn, source_chap, chapter_map)
        else:
            unresolved += 1
            # Drop the broken anchor, keep display text as plain text
            return display

    new_text = RE_PAGE_LINK.sub(replace, text)

    if not dry_run and new_text != text:
        path.write_text(new_text, encoding='utf-8')

    return total, resolved, unresolved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='*', help='Markdown files to process (default: all wiki pages)')
    parser.add_argument('--dry-run', action='store_true', help='Show stats but do not write')
    parser.add_argument('--stats', action='store_true', help='Show per-file stats')
    args = parser.parse_args()

    page_map = json.loads(PAGE_MAP_PATH.read_text())
    chapter_map = json.loads(CHAPTER_MAP_PATH.read_text())

    if args.files:
        targets = [Path(f) for f in args.files]
    else:
        targets = sorted(WIKI_PAGES_DIR.rglob('*.md'))

    grand_total = grand_resolved = grand_unresolved = 0
    changed_files = 0

    for path in targets:
        orig = path.read_text(encoding='utf-8')
        total, resolved, unresolved = convert_file(
            path, page_map, chapter_map, dry_run=args.dry_run
        )
        if total == 0:
            continue
        grand_total += total
        grand_resolved += resolved
        grand_unresolved += unresolved
        changed = path.read_text(encoding='utf-8') != orig if not args.dry_run else (resolved + unresolved > 0)
        if changed:
            changed_files += 1
        if args.stats and total > 0:
            print(f'  {path.name}: {total} links, {resolved} resolved, {unresolved} unresolved')

    verb = 'Would process' if args.dry_run else 'Processed'
    print(f'{verb}: {grand_total} page links in {changed_files} files')
    print(f'  Resolved:   {grand_resolved} → PN anchors')
    print(f'  Unresolved: {grand_unresolved} → plain text')


if __name__ == '__main__':
    main()
