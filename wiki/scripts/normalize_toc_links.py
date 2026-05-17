#!/usr/bin/env python3
"""
normalize_toc_links — 将 TOC.md 中的 xhtml 裸链接转为精确的 wiki 锚点链接。

来源: RFC-aima-0021

读取 section_anchor_map.json，转换：
  [display](#ChapterXX-YY.xhtml)  →  [[Chapter-N#a-secN-M|display]]
  [display](#ChapterXX-00.xhtml)  →  [[Chapter-N|display]]   （章节根）
  [display](#AppendixA-NN.xhtml)  →  [[Appendix-A#a-secA-N|display]] 或 [[Appendix-A|display]]
  无匹配时:                         →  [[Chapter-N|display]]   （fallback）

用法:
    python3 wiki/scripts/normalize_toc_links.py [--dry-run] [FILE]
    FILE 默认为 $WIKI_ROOT/docs/wiki/pages/to/TOC.md
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_pages, get_wiki_data

# 匹配：[display text](#ChapterXX-YY.xhtml)、(#Appendix-A-NN.xhtml) 等
RE_XHTML_LINK = re.compile(
    r'\[([^\]]+)\]\(#(Chapter\d{2}-\d{2}|Appendix-[AB]-\d{2}|[A-Z][A-Za-z]+)\.xhtml\)'
)

# 特殊页面：xhtml stem → wiki 页面 ID
SPECIAL_PAGES = {
    'Bibliography': 'Bibliography',
    'Index': 'Index',
    'Preface': 'Preface',
    'FrontMatter': 'Front-Matter',
}


def stem_to_page_id(stem: str, chapter_map: dict) -> str | None:
    """xhtml stem → wiki page ID。"""
    m = re.match(r'Chapter(\d{2})', stem)
    if m:
        key = str(int(m.group(1))).zfill(3)
        return chapter_map.get(key)
    if stem.startswith('Appendix-A'):
        return chapter_map.get('030')
    if stem.startswith('Appendix-B'):
        return chapter_map.get('031')
    return None


def is_root(stem: str) -> bool:
    """True 若为章节/附录根文件（XX-00）。"""
    return bool(re.search(r'-00$', stem))


def convert_line(line: str, section_map: dict, chapter_map: dict) -> str:
    def replace(m: re.Match) -> str:
        display = m.group(1)
        stem = m.group(2)

        if stem in SPECIAL_PAGES:
            page_id = SPECIAL_PAGES[stem]
            if display == page_id:
                return f'[[{page_id}]]'
            return f'[[{page_id}|{display}]]'

        page_id = stem_to_page_id(stem, chapter_map)

        if page_id is None:
            return m.group(0)

        if is_root(stem):
            if display == page_id or display.lower() == page_id.lower():
                return f'[[{page_id}]]'
            return f'[[{page_id}|{display}]]'

        entry = section_map.get(stem)
        if entry:
            anchor_id = entry['anchor_id']
            return f'[[{page_id}#a-{anchor_id}|{display}]]'
        else:
            return f'[[{page_id}|{display}]]'

    return RE_XHTML_LINK.sub(replace, line)


def main():
    wiki_data = get_wiki_data()
    default_toc = get_pages() / 'to' / 'TOC.md'

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('file', nargs='?', default=str(default_toc),
                        help='要转换的 TOC wiki 页面（默认: $WIKI_ROOT/docs/wiki/pages/to/TOC.md）')
    parser.add_argument('--dry-run', action='store_true',
                        help='打印转换结果，不写入文件')
    parser.add_argument('--section-map', default=str(wiki_data / 'section_anchor_map.json'),
                        help='section_anchor_map.json 路径')
    parser.add_argument('--chapter-map', default=str(wiki_data / 'chapter_map.json'),
                        help='chapter_map.json 路径')
    args = parser.parse_args()

    toc_path = Path(args.file)
    section_map_path = Path(args.section_map)
    chapter_map_path = Path(args.chapter_map)

    if not toc_path.exists():
        print(f'Error: file not found: {toc_path}', file=sys.stderr)
        sys.exit(1)

    if not section_map_path.exists():
        print(f'Error: section_anchor_map.json not found at {section_map_path}. '
              f'Run build_section_anchor_map.py first.', file=sys.stderr)
        sys.exit(1)

    section_map = json.loads(section_map_path.read_text())
    chapter_map = json.loads(chapter_map_path.read_text())

    original = toc_path.read_text(encoding='utf-8')
    lines = original.splitlines(keepends=True)

    converted_lines = []
    total_converted = 0
    total_fallback = 0

    for line in lines:
        matches = RE_XHTML_LINK.findall(line)
        new_line = convert_line(line, section_map, chapter_map)
        converted_lines.append(new_line)
        if new_line != line:
            for display, stem in matches:
                if is_root(stem):
                    total_converted += 1
                elif section_map.get(stem):
                    total_converted += 1
                else:
                    total_fallback += 1

    result = ''.join(converted_lines)

    print(f'Links converted to anchor:   {total_converted}')
    print(f'Links fallen back to page:   {total_fallback}')
    print(f'Total xhtml links processed: {total_converted + total_fallback}')

    if args.dry_run:
        orig_lines = original.splitlines()
        new_lines = result.splitlines()
        shown = 0
        for o, n in zip(orig_lines, new_lines):
            if o != n and shown < 8:
                print(f'  - {o.strip()}')
                print(f'  + {n.strip()}')
                shown += 1
    else:
        toc_path.write_text(result, encoding='utf-8')
        print(f'Written: {toc_path}')


if __name__ == '__main__':
    main()
