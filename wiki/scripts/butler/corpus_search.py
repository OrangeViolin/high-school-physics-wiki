#!/usr/bin/env python3
"""
corpus_search.py — Search corpus chapter pages for a keyword and return
matching paragraphs with their PN (paragraph number) markers.

Works with any wiki that uses the standard PN system ([NNN-PPP] anchors).

Data dependencies:
  reads:  wiki pages under pages/ (*.md), chapter type only
  reads:  [NNN-PPP] / [NNNN-PPPP] PN anchors written by PRE7
  writes: stdout only, no files modified

Usage:
    python3 corpus_search.py "keyword" --max 10
    python3 corpus_search.py "keyword" --max 5 --json
Output per result:
    [PN=005-023] snippet of paragraph text (~60 chars around keyword)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, iter_pages
from pn_patterns import PN_ANCHOR_RE, IMAGE_PN_RE

import yaml

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

# Wikilink [[target|label]] or [[target]] → display text
_WIKILINK_RE = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')


def _strip_wikilinks(text: str) -> str:
    return _WIKILINK_RE.sub(r'\1', text)


def load_chapter_pages() -> list[dict]:
    """Load all chapter pages and return a flat list of {pn, text} dicts.

    PN values come from [NNN-PPP] anchors in the page body; continuation
    lines (no anchor) are merged into the current paragraph.
    """
    entries: list[dict] = []
    for f in iter_pages(PAGES_DIR):
        content = f.read_text(encoding="utf-8")
        body = content
        if body.startswith("---"):
            end = body.find("---", 3)
            if end == -1:
                continue
            meta = yaml.safe_load(body[3:end]) or {}
            if meta.get("type") != "chapter":
                continue
            body = body[end + 3:]

        lines = body.split("\n")
        current_pn: str | None = None
        para_parts: list[str] = []

        def flush() -> None:
            if current_pn and para_parts:
                text = re.sub(r'\s+', ' ', " ".join(para_parts).strip())
                if text:
                    entries.append({"pn": current_pn, "text": text})

        for line in lines:
            m = PN_ANCHOR_RE.match(line)
            if m:
                flush()
                ch, pp, rest = m.group(1), m.group(2), m.group(3)
                current_pn = f"{ch}-{pp}"
                para_parts = [_strip_wikilinks(rest)] if rest.strip() else []
                continue

            img = IMAGE_PN_RE.match(line)
            if img:
                flush()
                current_pn = f"{img.group(1)}-{img.group(2)}"
                para_parts = []
                continue

            stripped = line.strip()
            if not stripped or stripped.startswith("![") or stripped == ":::":
                continue
            if stripped.startswith("###"):
                continue
            if current_pn:
                t = _strip_wikilinks(stripped.lstrip(">").strip())
                if t:
                    para_parts.append(t)

        flush()

    return entries


def search(keyword: str, max_results: int = 10) -> list[dict]:
    """Search for keyword; return up to max_results {pn, text} dicts."""
    entries = load_chapter_pages()
    results: list[dict] = []
    seen: set[int] = set()

    for idx, entry in enumerate(entries):
        if keyword not in entry["text"] or idx in seen:
            continue
        seen.add(idx)

        text = entry["text"]
        pos = text.find(keyword)
        start = max(0, pos - 30)
        end = min(len(text), pos + len(keyword) + 30)
        snippet = ("…" if start > 0 else "") + text[start:end] + ("…" if end < len(text) else "")

        results.append({"pn": entry["pn"], "text": snippet})
        if len(results) >= max_results:
            break

    return results


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Search corpus chapter pages for a keyword (PN-aware)."
    )
    ap.add_argument("keyword", help="search term")
    ap.add_argument("--max", type=int, default=10, help="max results (default: 10)")
    ap.add_argument("--json", action="store_true", help="output as JSON")
    args = ap.parse_args()

    results = search(args.keyword, args.max)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    if not results:
        print(f"[not found] '{args.keyword}' — no matches in chapter pages.", file=sys.stderr)
        return

    for r in results:
        print(f"[PN={r['pn']}] {r['text']}")

    print(f"\n{len(results)} result(s) for: {args.keyword}", file=sys.stderr)


if __name__ == "__main__":
    main()
