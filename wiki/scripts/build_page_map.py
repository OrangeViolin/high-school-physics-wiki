#!/usr/bin/env python3
"""
Build a mapping from epub page_N markers to wiki paragraph PNs.

Usage:
    python3 wiki/scripts/build_page_map.py [--epub PATH] [--wiki WIKI_PAGES_DIR] [--out OUTPUT_JSON]

Outputs docs/wiki/data/page_map.json with structure:
  {
    "ChapterXX-YY.xhtml": {
      "page_N": "NNN-PPP",   # wiki PN for first paragraph on that page
      ...
    },
    ...
  }
"""

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path
from bs4 import BeautifulSoup
from page_utils import get_wiki_root, get_pages, get_public

WIKI_ROOT = get_wiki_root()
DEFAULT_EPUB = None
DEFAULT_WIKI_PAGES = get_pages(WIKI_ROOT)
DEFAULT_OUT = get_public(WIKI_ROOT) / "data/page_map.json"

# PN line pattern: [NNN-PPP] text...
RE_PN_LINE = re.compile(r'^\[([A-Z]?\d{2,3}-\d{3,4})\](.+)', re.MULTILINE)


def normalize(text: str) -> str:
    """Normalize text for comparison: lowercase, collapse whitespace, strip punctuation."""
    text = text.lower()
    text = re.sub(r'[•·▪▸\-\*—–•]+\s*', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r'[^\w\s]', '', text)
    return text.strip()


def get_first_para_text(soup: BeautifulSoup, page_anchor: str) -> str | None:
    """Get first substantial paragraph text following a page_N anchor."""
    anchor = soup.find('a', id=page_anchor)
    if not anchor:
        return None
    for el in anchor.find_all_next(['p', 'li']):
        txt = el.get_text().strip()
        txt = re.sub(r'^[•·▪▸\-\*•]+\s*', '', txt)
        if len(txt) > 20:
            return txt[:200]
    return None


def build_wiki_index(wiki_pages_dir: Path) -> dict[str, dict]:
    """
    Build index: chapter_num_str -> list of (pn, normalized_text).
    chapter_num_str is zero-padded like '001', '002', ..., '030' (Appendix-A), '031' (Appendix-B).
    """
    index: dict[str, list[tuple[str, str]]] = {}
    for md_file in sorted(wiki_pages_dir.rglob("*.md")):
        text = md_file.read_text(encoding='utf-8')
        for m in RE_PN_LINE.finditer(text):
            pn = m.group(1)      # e.g. '001-039'
            content = m.group(2) # text after the PN tag
            # Strip markdown formatting for comparison
            plain = re.sub(r'\*+|`|~{2}|\[([^\]]+)\]\([^)]+\)', r'\1', content)
            plain = plain.strip()
            chap_num = pn.split('-')[0]  # '001'
            if chap_num not in index:
                index[chap_num] = []
            index[chap_num].append((pn, normalize(plain)))
    return index


def xhtml_stem_to_chap_num(stem: str) -> str | None:
    """
    Map xhtml stem to zero-padded chapter number string.
    Chapter01-02 -> '001'
    Appendix-A-02 -> '030'
    Appendix-B-02 -> '031'
    Bibliography -> '032'
    Index -> '033'
    """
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
    if stem.startswith('Preface') or stem.startswith('preface'):
        return 'P03'
    return None


def find_best_match(needle_text: str, candidates: list[tuple[str, str]]) -> str | None:
    """Find best PN match using prefix overlap scoring."""
    norm = normalize(needle_text)
    if not norm:
        return None
    # Use first 80 chars of normalized text for matching
    key = norm[:80]
    best_pn = None
    best_score = 0
    for pn, cand in candidates:
        cand_key = cand[:80]
        # Compute longest common prefix length
        overlap = 0
        for a, b in zip(key, cand_key):
            if a == b:
                overlap += 1
            else:
                break
        if overlap > best_score and overlap >= 25:
            best_score = overlap
            best_pn = pn
    return best_pn


def build_page_map(epub_path: Path, wiki_pages_dir: Path) -> dict:
    """Build full page map from epub and wiki pages."""
    print(f"Loading wiki PN index from {wiki_pages_dir}...")
    wiki_index = build_wiki_index(wiki_pages_dir)
    total_pns = sum(len(v) for v in wiki_index.values())
    print(f"  Indexed {total_pns} PN entries across {len(wiki_index)} chapters")

    print(f"Processing epub {epub_path}...")
    page_map: dict[str, dict[str, str]] = {}
    matched = 0
    unmatched = 0

    with zipfile.ZipFile(epub_path) as z:
        xhtml_files = sorted([
            f for f in z.namelist()
            if f.endswith('.xhtml') and not f.endswith('toc.xhtml')
        ])
        for xf in xhtml_files:
            stem = Path(xf).stem  # e.g. 'Chapter01-02'
            chap_num = xhtml_stem_to_chap_num(stem)
            if chap_num is None:
                continue
            candidates = wiki_index.get(chap_num, [])
            if not candidates:
                continue

            content = z.read(xf).decode('utf-8', errors='replace')
            soup = BeautifulSoup(content, 'html.parser')

            page_anchors = re.findall(r'id="(page_\d+)"', content)
            if not page_anchors:
                continue

            stem_map: dict[str, str] = {}
            for anchor_id in page_anchors:
                para_text = get_first_para_text(soup, anchor_id)
                if not para_text:
                    unmatched += 1
                    continue
                pn = find_best_match(para_text, candidates)
                if pn:
                    stem_map[anchor_id] = pn
                    matched += 1
                else:
                    unmatched += 1

            if stem_map:
                page_map[stem] = stem_map

    print(f"  Matched: {matched}, Unmatched: {unmatched}")
    return page_map


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--epub', default=None,
                        help='Path to the epub file (required)')
    parser.add_argument('--wiki', default=str(DEFAULT_WIKI_PAGES))
    parser.add_argument('--out', default=str(DEFAULT_OUT))
    parser.add_argument('--dry-run', action='store_true', help='Print stats but do not write output')
    args = parser.parse_args()

    if args.epub is None:
        parser.error('--epub is required: please specify the epub file path with --epub /path/to/file.epub')

    page_map = build_page_map(Path(args.epub), Path(args.wiki))

    total = sum(len(v) for v in page_map.values())
    print(f"Total page markers mapped: {total} across {len(page_map)} xhtml files")

    if not args.dry_run:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(page_map, indent=2, ensure_ascii=False))
        print(f"Written to {out_path}")
    else:
        # Show a sample
        for stem, m in list(page_map.items())[:3]:
            print(f"\n  {stem}: {dict(list(m.items())[:3])}")


if __name__ == '__main__':
    main()
