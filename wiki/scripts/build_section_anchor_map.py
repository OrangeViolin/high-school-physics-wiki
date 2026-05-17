#!/usr/bin/env python3
"""
build_section_anchor_map — 从 epub xhtml 文件构建 wiki 节锚点映射表。

来源: RFC-aima-0021

输出 docs/wiki/data/section_anchor_map.json，结构：
  {
    "Chapter01-01": {
      "anchor_id": "sec1-1",
      "sec_num": "1.1",
      "heading": "What Is AI?",
      "page_id": "Chapter-1"
    },
    ...
  }

用法:
    python3 wiki/scripts/build_section_anchor_map.py
    python3 wiki/scripts/build_section_anchor_map.py --epub /path/to/book.epub
    python3 wiki/scripts/build_section_anchor_map.py --dry-run
"""

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_corpus, get_wiki_data, get_wiki_root

try:
    from bs4 import BeautifulSoup
except ImportError:
    print('Error: beautifulsoup4 not installed. Run: pip install beautifulsoup4', file=sys.stderr)
    sys.exit(1)

# 匹配 sec1-1、sec2-4-7、secA-3 等节 ID
RE_SECTION_ID = re.compile(r'sec([A-Za-z0-9-]+)')
RE_CHAPTER_XHTML = re.compile(r'^Chapter(\d{2})-(\d{2})\.xhtml$')
RE_APPENDIX_XHTML = re.compile(r'^Appendix-([A-Z])-(\d{2})\.xhtml$')


def sec_id_to_sec_num(sec_id: str) -> str:
    """sec1-1 → 1.1，secA-3 → A.3，sec10-07 → 10.7（去前导零）"""
    parts = sec_id.split('-')
    normalized = [str(int(p)) if p.isdigit() else p for p in parts]
    return '.'.join(normalized)


def xhtml_stem_to_chap_num(stem: str) -> str | None:
    """从 xhtml 文件名推导章节编号（用于 chapter_map 查找）。"""
    m = re.match(r'Chapter(\d{2})', stem)
    if m:
        return str(int(m.group(1))).zfill(3)
    if stem.startswith('Appendix-A'):
        return '030'
    if stem.startswith('Appendix-B'):
        return '031'
    return None


def find_default_epub() -> Path:
    """在 corpus/archive/ 下寻找第一个 .epub 文件作为默认。"""
    archive = get_corpus() / 'archive'
    epubs = sorted(archive.glob('*.epub'))
    if epubs:
        return epubs[0]
    wiki_name = get_wiki_root().name
    return archive / f'{wiki_name}-en.epub'


def main():
    wiki_data = get_wiki_data()

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--epub', default=None,
                        help='epub 文件路径（默认: corpus/archive/*.epub）')
    parser.add_argument('--chapter-map', default=str(wiki_data / 'chapter_map.json'),
                        help='chapter_map.json 路径')
    parser.add_argument('--out', default=str(wiki_data / 'section_anchor_map.json'),
                        help='输出 JSON 路径')
    parser.add_argument('--dry-run', action='store_true', help='打印统计，不写入输出文件')
    args = parser.parse_args()

    epub_path = Path(args.epub) if args.epub else find_default_epub()
    chap_map_path = Path(args.chapter_map)
    out_path = Path(args.out)

    print(f'Loading chapter map from {chap_map_path}...')
    chapter_map = json.loads(chap_map_path.read_text()) if chap_map_path.exists() else {}
    print(f'  {len(chapter_map)} chapter mappings')

    print(f'Processing epub {epub_path}...')
    section_map = {}
    total_files = 0
    matched = 0
    skipped_root = 0
    skipped_no_sec = 0

    with zipfile.ZipFile(epub_path) as z:
        xhtml_files = sorted(f for f in z.namelist() if f.endswith('.xhtml'))

        for xf in xhtml_files:
            stem = Path(xf).stem
            fname = Path(xf).name

            cm = RE_CHAPTER_XHTML.match(fname)
            am = RE_APPENDIX_XHTML.match(fname)

            if not cm and not am:
                continue

            if cm and cm.group(2) == '00':
                skipped_root += 1
                continue

            total_files += 1
            chap_num = xhtml_stem_to_chap_num(stem)
            page_id = chapter_map.get(chap_num)

            content = z.read(xf).decode('utf-8', errors='replace')
            soup = BeautifulSoup(content, 'html.parser')

            sec_el = None
            for el in soup.find_all(id=True):
                mid = RE_SECTION_ID.match(el['id'])
                if mid:
                    sec_el = el
                    break

            if not sec_el:
                skipped_no_sec += 1
                continue

            anchor_id = 'sec' + mid.group(1)
            sec_num = sec_id_to_sec_num(mid.group(1))

            heading = ''
            for tag in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6']:
                h = sec_el.find_next(tag) or sec_el.find_previous(tag)
                if h:
                    heading = h.get_text().strip()
                    break
            if not heading and sec_el.name in ['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'header']:
                heading = sec_el.get_text().strip()
            if heading:
                heading = re.sub(r'^[A-Z]?\.?\d[\d.]*\s+', '', heading).strip()

            section_map[stem] = {
                'anchor_id': anchor_id,
                'sec_num': sec_num,
                'heading': heading,
                'page_id': page_id,
            }
            matched += 1

    print(f'  XHTML files processed: {total_files}')
    print(f'  Matched (with section ID): {matched}')
    print(f'  Skipped (chapter root XX-00): {skipped_root}')
    print(f'  Skipped (no section ID): {skipped_no_sec}')

    if not args.dry_run:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(section_map, indent=2, ensure_ascii=False))
        print(f'Written to {out_path}')
    else:
        for stem, entry in list(section_map.items())[:3]:
            print(f'  {stem}: {entry}')


if __name__ == '__main__':
    main()
