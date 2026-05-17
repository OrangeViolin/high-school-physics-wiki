#!/usr/bin/env python3
"""
Inject [a:id] anchors into wiki chapter pages before section headings.

Reads section_anchor_map.json, finds each entry's heading in the corresponding
wiki page by matching ^## {sec_num}, and injects [a:anchor_id] on the line before.

Idempotent: headings already preceded by [a:...] are skipped.

来源: RFC-aima-0022

Usage:
    python3 wiki/scripts/inject_section_anchors.py [--dry-run] [FILE ...]
    If no FILEs given, processes all chapter and appendix pages in docs/wiki/pages/.
"""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from page_utils import get_pages, get_wiki_data, get_wiki_root

RE_INJECTED = re.compile(r'^\s*\[a:[a-zA-Z0-9_-]+\]\s*$')
RE_HEADING = re.compile(r'^##\s+(.+)$')
RE_SEC_PREFIX = re.compile(r'^([A-Z]?\d[\d.]*)(?:\s|$)')
RE_MD_MARKUP = re.compile(r'\*{1,3}|_{1,3}')


def strip_md(text: str) -> str:
    return RE_MD_MARKUP.sub('', text).strip()


def group_by_page(section_map: dict) -> dict[str, list[tuple[str, str, str]]]:
    """Group section_map entries by page_id.
    Returns: {page_id: [(anchor_id, sec_num, heading), ...]}
    """
    groups = defaultdict(list)
    for stem, entry in section_map.items():
        page_id = entry.get('page_id')
        if not page_id:
            continue
        groups[page_id].append((entry['anchor_id'], entry['sec_num'], entry['heading']))
    for g in groups.values():
        g.sort(key=lambda x: [int(p) if p.isdigit() else p for p in re.split(r'(\d+)', x[1])])
    return dict(groups)


def inject_in_file(path: Path, anchors: list[tuple[str, str, str]],
                   dry_run: bool = False) -> tuple[int, int]:
    """Inject anchors into one wiki page. Returns (injected, skipped)."""
    text = path.read_text(encoding='utf-8')
    lines = text.splitlines(keepends=True)
    new_lines = list(lines)
    injected = 0
    skipped = 0

    insertions = []
    for anchor_id, sec_num, heading in anchors:
        found = False
        for i, line in enumerate(lines):
            m = RE_HEADING.match(line)
            if not m:
                continue
            heading_text = strip_md(m.group(1))

            sp = RE_SEC_PREFIX.match(heading_text)
            num_match = sp and sp.group(1).rstrip('.') == sec_num.rstrip('.')

            text_match = (not num_match) and heading and heading_text == heading

            if num_match or text_match:
                if i > 0 and RE_INJECTED.match(lines[i - 1].strip()):
                    skipped += 1
                    found = True
                    break
                insertions.append((i, f'[a:{anchor_id}]\n'))
                injected += 1
                found = True
                break
        if not found:
            skipped += 1

    for idx, (line_no, ins_line) in enumerate(insertions):
        offset = sum(1 for _, (li, _) in enumerate(insertions[:idx]) if li <= line_no)
        new_lines.insert(line_no + offset, ins_line)

    if not dry_run and (injected > 0):
        path.write_text(''.join(new_lines), encoding='utf-8')

    return injected, skipped


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='*',
                        help='Wiki page files to process (default: all chapter/appendix pages)')
    parser.add_argument('--dry-run', action='store_true', help='Show stats but do not write')
    parser.add_argument('--wiki-root', default=None,
                        help='wiki 根目录（默认 $WIKI_ROOT 或 cwd）')
    args = parser.parse_args()

    wiki_root = Path(args.wiki_root) if args.wiki_root else None
    section_map_path = get_wiki_data(wiki_root) / 'section_anchor_map.json'
    wiki_pages_dir = get_pages(wiki_root)

    if not section_map_path.exists():
        print(f"Error: section map not found at {section_map_path}")
        print("Run build_section_anchor_map.py first.")
        sys.exit(1)

    section_map = json.loads(section_map_path.read_text())
    page_groups = group_by_page(section_map)
    print(f"Loaded {len(section_map)} section entries across {len(page_groups)} pages")

    if args.files:
        targets = [Path(f) for f in args.files]
    else:
        targets = sorted(wiki_pages_dir.rglob('Chapter-*.md'))
        targets += sorted(wiki_pages_dir.rglob('Appendix-*.md'))

    grand_injected = 0
    grand_skipped = 0
    changed_files = 0

    for path in targets:
        page_id = path.stem
        anchors = page_groups.get(page_id, [])
        if not anchors:
            continue

        injected, skipped = inject_in_file(path, anchors, dry_run=args.dry_run)
        grand_injected += injected
        grand_skipped += skipped
        if injected > 0:
            changed_files += 1
            print(f'  {path.name}: {injected} injected, {skipped} skipped')
        elif skipped > 0:
            print(f'  {path.name}: 0 injected, {skipped} already present')

    verb = 'Would inject' if args.dry_run else 'Injected'
    print(f'\n{verb}: {grand_injected} anchors across {changed_files} files')
    print(f'Skipped: {grand_skipped} (already present or unmatched)')


if __name__ == '__main__':
    main()
