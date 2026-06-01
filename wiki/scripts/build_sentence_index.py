#!/usr/bin/env python3
"""
build_sentence_index.py — 句子索引构建脚本（通用，支持中英文 wiki）

对每个章节文件拆分出句子级单元：
  - 普通段落 [NNN-PPP]：按自然句子边界切分 → NNN-PPP-s1, s2, ...
  - ::: image pn=NNN-PPP：caption 行作为一个句子单元 → NNN-PPP-s1
  - ::: table pn=NNN-PPP：每个数据行（非表头/分隔线）→ NNN-PPP-r1, r2, ...

PN 格式支持两段式（NNN-PPP）和三段式（VVV-NNN-PPP）：
  - sid 字段保留完整 PN（含第三段，保证唯一性）
  - pn 字段统一取前两段（NNN-PPP 或 VVV-NNN），作为检索索引键

输出：wiki/data/sentence_index/<pn_prefix>.jsonl
每行格式：{"sid": "001-001-s1", "pn": "001-001", "seq": 1, "type": "sent", "text": "...", "len": N}

用法：
  python3 wiki/scripts/build_sentence_index.py                           # 全量（中文）
  python3 wiki/scripts/build_sentence_index.py --lang en /path/to/wiki   # 英文 wiki
  python3 wiki/scripts/build_sentence_index.py 003                        # 只处理前缀含 003 的章节
"""

import argparse
import json
import re
import sys
from pathlib import Path
from page_utils import get_pages, get_wiki_root, get_data_dir, strip_wikilinks

WIKI_ROOT = get_wiki_root()
OUT_DIR = get_data_dir(WIKI_ROOT) / "sentence_index"

# ── PN 标记（支持两段式 NNN-PPP 和三段式 VVV-NNN-PPP，与 pn_patterns.py 一致）─
_PN_RE = r'[A-Za-z0-9]{3}-\d{3,4}(?:-\d{3,4})?'
PARA_RE = re.compile(rf'^\[({_PN_RE})\](.*)', re.DOTALL)
BLOCK_OPEN_RE = re.compile(rf'^:::\s+(image|table)\s+pn=({_PN_RE})')
BLOCK_CLOSE_RE = re.compile(r'^:::\s*$')
IMAGE_LINE_RE = re.compile(r'^!\[.*?\]\(.*?\)')
TABLE_SEP_RE = re.compile(r'^\|[\s\-:|]+\|')

# ── 文本清理 ─────────────────────────────────────────────────────────────────
_IMAGE_MD_RE = re.compile(r'!\[[^\]]*\]\([^\)]*\)')
SUP_RE = re.compile(r'<sup>[^<]*</sup>')
BOLD_RE = re.compile(r'\*{1,3}([^*]+)\*{1,3}')
_HTML_COMMENT_RE = re.compile(r'<!--.*?-->', re.DOTALL)
_CITATION_ONLY_RE = re.compile(r'^\([A-Z][^)]{2,80},\s*\d{4}[a-z]?\)\.?$')

# ── 英文缩写保护（句号占位符替换）──────────────────────────────────────────
_ABBR_RE = re.compile(
    r'(?:[A-Z]\.){2,}'                           # U.S. U.S.A.（多字母，优先）
    r'|\b(?:Dr|Mr|Mrs|Ms|Prof|Fig|vs|'
    r'e\.g|i\.e|cf|approx|Ch|Sec|No|Vol|Eq)\.'
    r'|\bet\s+al\.'
    r'|\bpp\.'
    r'|\b[A-Z]\.'                                 # 单字母缩写 A. B.
    r'|\b\d+\.\d'                                 # 小数 3.14
)

MIN_LEN = {'zh': 3, 'en': 15}


def clean(text: str) -> str:
    """去除图片、HTML 注释、wikilink、HTML 标记、加粗，保留显示文本。"""
    text = _IMAGE_MD_RE.sub('', text)
    text = _HTML_COMMENT_RE.sub('', text)
    text = strip_wikilinks(text, prefer="surface")
    text = SUP_RE.sub('', text)
    text = BOLD_RE.sub(r'\1', text)
    text = re.sub(r'`[^`]*`', '', text)
    return text.strip()


def _split_zh(text: str) -> list[str]:
    """中文分句（含英文混排）。主分界：。！？"""
    result: list[str] = []
    buf = ''
    depth = 0
    min_len = MIN_LEN['zh']
    i = 0
    while i < len(text):
        ch = text[i]
        buf += ch
        if ch in ('"', '「', '『', '【', '〔', '（', '('):
            depth += 1
        elif ch in ('"', '」', '』', '】', '〕', '）', ')'):
            depth = max(0, depth - 1)
        if depth == 0:
            if ch in ('。', '！', '？'):
                s = buf.strip()
                if len(s) >= min_len:
                    result.append(s)
                buf = ''
            elif ch == '.' and i + 2 < len(text):
                nxt = text[i + 1:i + 3]
                if nxt[0] == ' ' and nxt[1].isupper():
                    s = buf.strip()
                    if len(s) >= min_len:
                        result.append(s)
                    buf = ''
        i += 1
    tail = buf.strip()
    if tail:
        if result and len(tail) < min_len:
            result[-1] += tail
        else:
            result.append(tail)
    return [s for s in result if s]


def _split_en(text: str) -> list[str]:
    """英文分句，带缩写保护和括号深度跟踪。"""
    min_len = MIN_LEN['en']
    protected = _ABBR_RE.sub(lambda m: m.group(0).replace('.', '\x00'), text)
    result: list[str] = []
    buf = ''
    depth = 0
    for i, ch in enumerate(protected):
        buf += ch
        if ch in ('(', '['):
            depth += 1
        elif ch in (')', ']'):
            depth = max(0, depth - 1)
        if depth == 0:
            split_here = ch in ('!', '?')
            if not split_here and ch == '.' and i + 2 < len(protected):
                if protected[i + 1] == ' ' and protected[i + 2].isupper():
                    split_here = True
            if split_here:
                s = buf.strip().replace('\x00', '.')
                if len(s) >= min_len:
                    result.append(s)
                buf = ''
    tail = buf.strip().replace('\x00', '.')
    if tail:
        if result and len(tail) < min_len:
            result[-1] += ' ' + tail
        else:
            result.append(tail)
    return [s for s in result if s]


def split_sentences(text: str, lang: str = 'zh') -> list[str]:
    if lang == 'en':
        return _split_en(text)
    return _split_zh(text)


def normalize_pn(pn: str) -> str:
    """三段式 PN（VVV-NNN-PPP）取前两段作索引键；两段式原样返回。"""
    parts = pn.split('-')
    if len(parts) >= 3:
        return f'{parts[0]}-{parts[1]}'
    return pn


def _parse_frontmatter(content: str) -> dict:
    fm: dict = {}
    m = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if m:
        for line in m.group(1).split('\n'):
            if ':' in line:
                key, _, val = line.partition(':')
                fm[key.strip()] = val.strip().strip('"\'')
    return fm


def parse_table_row(line: str) -> str | None:
    if TABLE_SEP_RE.match(line):
        return None
    inner = line.strip().strip('|')
    cells = [clean(c.strip()) for c in inner.split('|')]
    cells = [c for c in cells if c]
    if not cells:
        return None
    return ' | '.join(cells)


def parse_chapter(md_path: Path, lang: str = 'zh') -> tuple[str, list[dict]]:
    """Returns (ch_prefix, units). ch_prefix 为空时跳过该文件。"""
    content = md_path.read_text(encoding='utf-8')
    fm = _parse_frontmatter(content)

    # 章节 ID：优先用 frontmatter pn_prefix，回退中文文件名
    ch_prefix = fm.get('pn_prefix', '')
    if not ch_prefix:
        m_fn = re.search(r'第(\d+)章', md_path.stem)
        if m_fn:
            ch_prefix = f"{int(m_fn.group(1)):03d}"
        else:
            return '', []

    min_len = MIN_LEN.get(lang, 3)
    lines = content.splitlines()
    units: list[dict] = []

    current_pn: str | None = None
    block_pn: str | None = None
    block_type: str | None = None
    block_depth = 0
    table_row_num = 0
    in_image_content = False

    for line in lines:
        line = line.rstrip()

        m_open = BLOCK_OPEN_RE.match(line)
        if m_open:
            block_type = m_open.group(1)
            block_pn = m_open.group(2)
            block_depth = 1
            table_row_num = -1
            in_image_content = block_type == 'image'
            continue

        if BLOCK_CLOSE_RE.match(line):
            if block_depth > 0:
                block_depth -= 1
            if block_depth == 0:
                block_type = None
                block_pn = None
                in_image_content = False
            continue

        if block_type == 'image' and block_depth > 0:
            if IMAGE_LINE_RE.match(line):
                in_image_content = True
                continue
            if in_image_content and line.strip():
                caption = clean(line)
                if caption:
                    units.append({
                        'sid': f'{block_pn}-s1', 'pn': normalize_pn(block_pn),
                        'seq': 1, 'type': 'sent', 'text': caption, 'len': len(caption),
                    })
                in_image_content = False
            continue

        if block_type == 'table' and block_depth > 0:
            if not line.startswith('|'):
                continue
            if TABLE_SEP_RE.match(line):
                continue
            row_text = parse_table_row(line)
            if row_text:
                table_row_num += 1
                units.append({
                    'sid': f'{block_pn}-r{table_row_num}', 'pn': normalize_pn(block_pn),
                    'seq': table_row_num, 'type': 'row',
                    'text': row_text, 'len': len(row_text),
                })
            continue

        m_para = PARA_RE.match(line)
        if m_para:
            current_pn = m_para.group(1)
            rest = clean(m_para.group(2).strip())
            if not rest:
                continue
            pn_key = normalize_pn(current_pn)
            for i, s in enumerate(split_sentences(rest, lang=lang), 1):
                if _CITATION_ONLY_RE.match(s):
                    continue
                if len(s) >= min_len:
                    units.append({
                        'sid': f'{current_pn}-s{i}', 'pn': pn_key,
                        'seq': i, 'type': 'sent', 'text': s, 'len': len(s),
                    })

    return ch_prefix, units


def main():
    parser = argparse.ArgumentParser(description='句子索引构建（中英文通用）')
    parser.add_argument('specific', nargs='?', help='章节前缀关键词（如 003、Chapter-3）')
    parser.add_argument('--pages-dir', help='章节文件目录（相对于 wiki 根或绝对路径）')
    parser.add_argument('--out-dir', help='输出目录（相对于 wiki 根或绝对路径）')
    parser.add_argument('--wiki-root', help='Wiki 根目录，默认为脚本上两级目录')
    parser.add_argument('--lang', default='zh', help='语言（zh/en），默认 zh')
    args = parser.parse_args()

    wiki_root = Path(args.wiki_root).resolve() if args.wiki_root else get_wiki_root()
    lang = args.lang

    if args.pages_dir:
        pages_dir = Path(args.pages_dir) if Path(args.pages_dir).is_absolute() else wiki_root / args.pages_dir
    else:
        pages_dir = get_pages(wiki_root)

    out_dir = (wiki_root / args.out_dir) if args.out_dir else (get_data_dir(wiki_root) / 'sentence_index')

    out_dir.mkdir(parents=True, exist_ok=True)

    # 章节发现：rglob + type:chapter 过滤，兼容分桶目录和中文文件名回退
    chapters = []
    for fpath in sorted(pages_dir.rglob('*.md')):
        try:
            content = fpath.read_text(encoding='utf-8')
        except OSError:
            continue
        fm = _parse_frontmatter(content)
        if fm.get('type') == 'chapter':
            chapters.append(fpath)
        elif lang == 'zh' and re.search(r'第\d+章', fpath.stem):
            chapters.append(fpath)

    if not chapters:
        print(f'❌ 未找到 type=chapter 的章节页面（{pages_dir}）')
        sys.exit(1)

    if args.specific:
        chapters = [p for p in chapters if args.specific in p.stem]
        if not chapters:
            print(f"❌ 未找到匹配 '{args.specific}' 的章节")
            sys.exit(1)

    total = 0
    for ch in chapters:
        ch_prefix, units = parse_chapter(ch, lang=lang)
        if not ch_prefix:
            continue
        out = out_dir / f'{ch_prefix}.jsonl'
        with open(out, 'w', encoding='utf-8') as f:
            for u in units:
                f.write(json.dumps(u, ensure_ascii=False) + '\n')
        print(f'  {ch.stem}: {len(units)} 条')
        total += len(units)

    print(f'\n✅ 共 {len(chapters)} 章，{total} 个句子单元')
    print(f'   输出：{out_dir}/')


if __name__ == '__main__':
    main()
