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
from page_utils import get_wiki_root, get_pages, iter_pages, get_data_dir
from pn_patterns import PN_ANCHOR_RE, IMAGE_PN_RE

import yaml

# ── markup stripping ──────────────────────────────────────────────────────

_WIKILINK_LABELLED = re.compile(r'\[\[([^\]|]+)\|([^\]]+)\]\]')
_WIKILINK_BARE     = re.compile(r'\[\[([^\]]+)\]\]')
_PAGE_REF          = re.compile(r'\[p:\d+\]')
_ANCHOR_REF        = re.compile(r'\[a:[^\]]+\]')
_HTML_COMMENT      = re.compile(r'<!--.*?-->', re.DOTALL)
_HTML_TAG          = re.compile(r'<[^>]+>')
_BOLD_ITALIC       = re.compile(r'\*{1,2}([^*]+)\*{1,2}')
_SUPERSCRIPT_NUM   = re.compile(r'\^\d+\^|\[\^\d+\]')


def _strip_markup(text: str) -> str:
    text = _HTML_COMMENT.sub('', text)
    text = _WIKILINK_LABELLED.sub(r'\2', text)
    text = _WIKILINK_BARE.sub(r'\1', text)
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

def _parse_frontmatter(content: str) -> tuple[dict, str]:
    """Return (meta_dict, body_without_frontmatter)."""
    if not content.startswith('---'):
        return {}, content
    end = content.find('---', 3)
    if end == -1:
        return {}, content
    meta = yaml.safe_load(content[3:end]) or {}
    return meta, content[end + 3:]


def _load_sorted_chapter_pages(pages_dir: Path) -> list[tuple[str, Path, str]]:
    """Return [(pn_prefix, path, body)] sorted by pn_prefix."""
    chapters = []
    for f in iter_pages(pages_dir):
        content = f.read_text(encoding='utf-8')
        meta, body = _parse_frontmatter(content)
        page_type = meta.get('type', '')
        if page_type not in ('chapter', 'preface'):
            continue
        prefix = str(meta.get('pn_prefix', meta.get('chapter', '')))
        if not prefix:
            continue
        chapters.append((prefix, f, body))
    chapters.sort(key=lambda x: _pn_prefix_sort_key(x[0]))
    return chapters


# ── paragraph extraction ──────────────────────────────────────────────────

def _extract_pn_entries(body: str) -> list[tuple[str, str]]:
    """
    Parse a chapter page body, return [(pn, text)] in order.

    Rules:
    - Lines starting with [NNN-PPP] → new PN anchor; rest of line = first text fragment
    - Lines starting with ::: image pn=NNN-PPP → image PN anchor; value = "image"
    - Continuation lines (non-blank, non-heading, non-fence) → appended to current PN
    - Blank lines, headings (#), HTML comments, ::: fences → flush and skip
    """
    entries: list[tuple[str, str]] = []
    current_pn: str | None = None
    parts: list[str] = []

    def flush() -> None:
        if current_pn is not None and parts:
            text = _strip_markup(' '.join(parts))
            if text:
                entries.append((current_pn, text))

    for raw_line in body.splitlines():
        line = raw_line.strip()

        # PN anchor
        m = PN_ANCHOR_RE.match(raw_line)
        if m:
            flush()
            ch, pp, rest = m.group(1), m.group(2), m.group(3).strip()
            current_pn = f'{ch}-{pp}'
            parts = [rest] if rest else []
            continue

        # Image PN block
        img = IMAGE_PN_RE.match(raw_line)
        if img:
            flush()
            current_pn = f'{img.group(1)}-{img.group(2)}'
            parts = ['image']
            continue

        # Skip conditions
        if not line:
            continue
        if line.startswith('#'):
            continue
        if line.startswith(':::'):
            continue
        if line.startswith('<!--'):
            continue
        if line.startswith('---'):
            continue

        # Continuation line: append to current PN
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
