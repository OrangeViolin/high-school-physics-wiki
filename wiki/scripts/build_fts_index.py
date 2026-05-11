"""Build full-text search index from chapter pages for client-side FTS.

Output: wiki/public/data/fts-index.json
"""
import os
import re
import json

PAGES_DIR = os.path.join(os.path.dirname(__file__), '../public/pages')
OUT_DIR   = os.path.join(os.path.dirname(__file__), '../public/data')
OUT_PATH  = os.path.join(OUT_DIR, 'fts-index.json')


def strip_wikilinks(text):
    return re.sub(r'\[\[([^\]|]+)(?:\|[^\]|]+)?\]\]', r'\1', text)


def parse_frontmatter(content):
    fm = {}
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if m:
        for line in m.group(1).split('\n'):
            if ':' in line:
                key, _, val = line.partition(':')
                fm[key.strip()] = val.strip()
    return fm


def parse_paragraphs(content):
    """Extract [NNN-PPP]-tagged paragraphs from chapter content."""
    rest = content
    m = re.match(r'^---\s*\n.*?\n---', rest, re.DOTALL)
    if m:
        rest = rest[m.end():]

    paragraphs = []
    current_pn = None
    current_text = []

    for line in rest.split('\n'):
        if line.startswith('#'):
            continue
        pn_match = re.match(r'^\[(\d{3}-\d{3})\]\s*(.*)', line)
        if pn_match:
            if current_pn is not None and current_text:
                text = ' '.join(current_text).strip()
                if text:
                    paragraphs.append((current_pn, text))
            current_pn = pn_match.group(1)
            current_text = [pn_match.group(2)]
        elif current_pn is not None and line.strip():
            current_text.append(line.strip())

    if current_pn is not None and current_text:
        text = ' '.join(current_text).strip()
        if text:
            paragraphs.append((current_pn, text))

    return paragraphs


def parse_chapter_meta(content):
    fm = parse_frontmatter(content)
    seq = int(fm.get('book_seq', fm.get('chapter_num', fm.get('chapter', 0))))
    title = fm.get('label', fm.get('chapter_title', ''))
    # Strip surrounding quotes that YAML may leave
    title = title.strip('"\'')
    cid = fm.get('id', '').strip('"\'')
    paragraphs = parse_paragraphs(content)
    return {'n': seq, 'f': cid, 't': title}, paragraphs


def main():
    raw_chapters = []  # list of (chap_info, paragraphs)
    seen = set()

    for fname in sorted(os.listdir(PAGES_DIR)):
        if not fname.endswith('.md'):
            continue
        with open(os.path.join(PAGES_DIR, fname), encoding='utf-8') as f:
            content = f.read()

        fm = parse_frontmatter(content)
        if fm.get('type') != 'chapter':
            continue

        try:
            chap_info, paragraphs = parse_chapter_meta(content)
            if chap_info['n'] in seen:
                continue
            seen.add(chap_info['n'])
            raw_chapters.append((chap_info, paragraphs))
        except Exception as e:
            print(f'  Error processing {fname}: {e}')

    # Sort by book_seq so index order is stable
    raw_chapters.sort(key=lambda x: x[0]['n'])

    chapters = []
    all_entries = []
    for idx, (chap_info, paragraphs) in enumerate(raw_chapters):
        chapters.append(chap_info)
        for pn, raw_text in paragraphs:
            clean = strip_wikilinks(raw_text).strip()
            if clean:
                all_entries.append({'c': idx, 'p': pn, 'x': clean})

    index = {'chapters': chapters, 'entries': all_entries}

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, separators=(',', ':'))

    size = os.path.getsize(OUT_PATH)
    print(f'Chapters : {len(chapters)}')
    print(f'Entries  : {len(all_entries)}')
    print(f'Output   : {OUT_PATH}')
    print(f'Size     : {size:,} bytes ({size/1024:.0f} KB)')


if __name__ == '__main__':
    main()
