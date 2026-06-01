#!/usr/bin/env python3
"""build_pn_source.py — 构建 pn-source.json PN 统一检索源文件。

来源: RFC-memex-0015

从所有 wiki chapter/preface 页面提取 [NNN-PPP] 标注，剥离 wiki markup，
输出 data/pn-source.json：key = PN 字符串，value = 纯文本段落。

用法:
    python3 build_pn_source.py               # WIKI_ROOT 由环境变量或 cwd 决定
    python3 build_pn_source.py --dry-run     # 只统计，不写文件
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_wiki_root, get_pages, iter_pages, get_data_dir, strip_wikilinks, strip_frontmatter, get_pn_scheme
from pn_patterns import PN_ANCHOR_RE, VOL, PP

# First segment: volume or chapter (同 pn_patterns.VOL: [A-Za-z0-9]{1,3})
_FIRST = VOL

import yaml

# ── markup stripping ──────────────────────────────────────────────────────

_PAGE_REF       = re.compile(r'\[p:\d+\]')
_ANCHOR_REF     = re.compile(r'\[a:[^\]]+\]')
_HTML_COMMENT   = re.compile(r'<!--.*?-->', re.DOTALL)
_HTML_TAG       = re.compile(r'<[^>]+>')
_BOLD_ITALIC    = re.compile(r'\*{1,2}([^*]+)\*{1,2}')
_SUPERSCRIPT_NUM = re.compile(r'\^\d+\^|\[\^\d+\]')

# ::: image/table/... 块：pn= 可出现在行内任意位置
_BLOCK_PN_RE  = re.compile(rf'^:::\s+(\w+)\b.*\bpn=({_FIRST})-({PP})(?:-({PP}))?')
_CAPTION_RE   = re.compile(r'caption="((?:[^"\\]|\\.)*)"')
_ALT_TEXT_RE  = re.compile(r'!\[([^\]]*)\]')


def _strip_markup(text: str) -> str:
    text = _HTML_COMMENT.sub('', text)
    text = strip_wikilinks(text, prefer="surface")
    text = _PAGE_REF.sub('', text)
    text = _ANCHOR_REF.sub('', text)
    text = _HTML_TAG.sub('', text)
    text = _BOLD_ITALIC.sub(r'\1', text)
    text = _SUPERSCRIPT_NUM.sub('', text)
    return re.sub(r'\s+', ' ', text).strip()


# ── pn_prefix sort key ────────────────────────────────────────────────────

def _pn_prefix_sort_key(prefix: str) -> tuple:
    """P01 → (0, 1), 024 → (1, 24)."""
    prefix = str(prefix).strip()
    if prefix.upper().startswith('P'):
        try:
            return (0, int(prefix[1:]))
        except ValueError:
            return (0, 0)
    try:
        return (1, int(prefix))
    except ValueError:
        return (1, 0)


# ── page loading ──────────────────────────────────────────────────────────

def _parse_meta(content: str) -> dict:
    """从 frontmatter 中解析 YAML meta，无 frontmatter 返回 {}。"""
    if not content.startswith('---'):
        return {}
    end = content.find('---', 3)
    if end == -1:
        return {}
    return yaml.safe_load(content[3:end]) or {}


def _load_sorted_chapter_pages(pages_dir: Path) -> list[tuple[str, Path, str]]:
    """Return [(pn_prefix, path, body)] sorted by pn_prefix."""
    chapters = []
    for f in iter_pages(pages_dir):
        content = f.read_text(encoding='utf-8')
        meta = _parse_meta(content)
        page_type = meta.get('type', '')
        if page_type not in ('chapter', 'preface'):
            continue
        prefix = str(meta.get('pn_prefix', meta.get('chapter', '')))
        if not prefix:
            continue
        body = strip_frontmatter(content)   # page_utils 规范实现
        chapters.append((prefix, f, body))
    chapters.sort(key=lambda x: _pn_prefix_sort_key(x[0]))
    return chapters


# ── paragraph extraction ──────────────────────────────────────────────────

def _extract_pn_entries(body: str) -> list[tuple[str, str]]:
    """
    Parse a chapter page body, return [(pn, text)] in order.

    Rules:
    - [NNN-PPP] anchor lines → new paragraph PN; rest of line = first fragment
    - ::: image/table/... pn=NNN-PPP → block PN; caption/rows collected as value
    - ::: (closing fence) → end of block, flush
    - Continuation lines → appended to current PN
    - Blank / heading / HTML comment → ignored
    """
    entries: list[tuple[str, str]] = []
    current_pn: str | None = None
    parts: list[str] = []
    in_block = False       # inside ::: ... ::: fence
    block_type = ''        # 'image' | 'table' | other

    def flush() -> None:
        if current_pn is not None and parts:
            text = _strip_markup(' '.join(parts))
            if text:
                entries.append((current_pn, text))

    for raw_line in body.splitlines():
        line = raw_line.strip()

        # ── closing ::: fence ─────────────────────────────────────────────
        if in_block and line == ':::':
            in_block = False
            block_type = ''
            continue

        # ── inside a ::: block (collect image alt-text or table rows) ────
        if in_block:
            if block_type == 'image':
                alt = _ALT_TEXT_RE.search(raw_line)
                if alt and alt.group(1).strip():
                    parts.append(alt.group(1).strip())
            elif block_type == 'table':
                # collect non-separator table rows
                if line.startswith('|') and not re.match(r'^\|[\s\-|]+\|$', line):
                    parts.append(line)
            continue

        # ── PN anchor [NNN-PPP] or [NNN-PPP-SSS] ──────────────────────────
        m = PN_ANCHOR_RE.match(raw_line)
        if m:
            flush()
            ch, pp = m.group(1), m.group(2)
            rest = (m.group(4) or '').strip()
            current_pn = f'{ch}-{pp}' + (f'-{m.group(3)}' if m.group(3) else '')
            parts = [rest] if rest else []
            continue

        # ── ::: block opener with pn= ─────────────────────────────────────
        blk = _BLOCK_PN_RE.match(raw_line)
        if blk:
            flush()
            block_type  = blk.group(1).lower()   # 'image' | 'table' | ...
            current_pn  = f'{blk.group(2)}-{blk.group(3)}' + (f'-{blk.group(4)}' if blk.group(4) else '')
            in_block    = True
            parts       = []
            if block_type == 'image':
                cap = _CAPTION_RE.search(raw_line)
                if cap:
                    parts.append(cap.group(1).strip())
            continue

        # ── skip conditions ───────────────────────────────────────────────
        if not line:
            continue
        if line.startswith('#'):
            continue
        if line.startswith(':::'):   # unknown ::: block without pn=
            in_block = True
            block_type = ''
            continue
        if line.startswith('<!--'):
            continue
        if line.startswith('---'):
            continue

        # ── continuation line ─────────────────────────────────────────────
        if current_pn is not None:
            stripped = line.lstrip('>').strip()
            if stripped:
                parts.append(stripped)

    flush()
    return entries


# ── main ──────────────────────────────────────────────────────────────────

def build(wiki_root: Path, dry_run: bool = False) -> dict[str, str]:
    pages_dir = get_pages(wiki_root)
    chapters = _load_sorted_chapter_pages(pages_dir)

    result: dict[str, str] = {}
    for prefix, path, body in chapters:
        entries = _extract_pn_entries(body)
        for pn, text in entries:
            if pn in result:
                print(f'  [warn] 重复 PN {pn}（来自 {path.name}），已有值保留', file=sys.stderr)
            else:
                result[pn] = text

    return result


def main() -> int:
    ap = argparse.ArgumentParser(description='构建 pn-source.json')
    ap.add_argument('--dry-run', action='store_true', help='只统计，不写文件')
    ap.add_argument('--out', default=None, help='输出路径（默认 data/pn-source.json）')
    args = ap.parse_args()

    wiki_root = get_wiki_root()
    result = build(wiki_root, dry_run=args.dry_run)

    if args.dry_run:
        print(f'[dry-run] {len(result)} PN entries（不写文件）')
        return 0

    out_path = Path(args.out) if args.out else get_data_dir(wiki_root) / 'pn-source.json'
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(result, ensure_ascii=False, indent=None, separators=(',', ':')),
        encoding='utf-8',
    )
    print(f'✓ {len(result)} PN entries → {out_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
