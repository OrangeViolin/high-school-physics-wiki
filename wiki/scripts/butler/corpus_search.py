#!/usr/bin/env python3
"""
corpus_search.py — Search PN entries for a keyword and return matching
paragraphs with their PN (paragraph number) markers.

Works with any wiki that uses the standard PN system ([NNN-PPP] anchors).

Data dependencies:
  reads:  data/pn-source.json（由 build_pn_source.py 生成，权威 PN 来源）
  writes: stdout only, no files modified

Usage:
    python3 corpus_search.py "keyword" --max 10
    python3 corpus_search.py "keyword" --max 5 --json
    python3 corpus_search.py --chapter 5            # list all paragraphs in chapter 5
    python3 corpus_search.py --chapter P01          # list all paragraphs in preface
    python3 corpus_search.py --chapter APP --json   # appendix as JSON
Output per result:
    [PN=005-023] snippet of paragraph text (~60 chars around keyword)
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_data_dir

WIKI_ROOT = get_wiki_root()

_PN_SOURCE: dict[str, str] | None = None


def _get_pn_source() -> dict[str, str]:
    global _PN_SOURCE
    if _PN_SOURCE is None:
        path = get_data_dir(WIKI_ROOT) / 'pn-source.json'
        if not path.exists():
            print(f"ERROR: {path} 不存在，请先运行 build_pn_source.py", file=sys.stderr)
            _PN_SOURCE = {}
        else:
            _PN_SOURCE = json.loads(path.read_text(encoding='utf-8'))
    return _PN_SOURCE


def search(keyword: str, max_results: int = 10) -> list[dict]:
    """Search for keyword in pn-source.json; return up to max_results {pn, text} dicts."""
    pn_source = _get_pn_source()
    results: list[dict] = []

    for pn, text in pn_source.items():
        if keyword not in text:
            continue
        pos = text.find(keyword)
        start = max(0, pos - 30)
        end = min(len(text), pos + len(keyword) + 30)
        snippet = ("…" if start > 0 else "") + text[start:end] + ("…" if end < len(text) else "")
        results.append({"pn": pn, "text": snippet})
        if len(results) >= max_results:
            break

    return results


def search_chapter(chapter: str) -> list[dict]:
    """Return all paragraphs in a given chapter (by PN prefix before '-').

    Chapter can be a number like '5'/'005', or a letter prefix like 'P01', 'APP'.
    """
    pn_source = _get_pn_source()
    prefix = chapter.lstrip('0') or '0'
    results = []
    for pn, text in pn_source.items():
        pn_chapter = pn.split('-', 1)[0].lstrip('0') or '0'
        if pn_chapter == prefix:
            results.append({"pn": pn, "text": text})
    results.sort(key=lambda r: r["pn"])
    return results


def main() -> None:
    ap = argparse.ArgumentParser(
        description="Search corpus chapter pages for a keyword (PN-aware)."
    )
    ap.add_argument("keyword", nargs="?", help="search term")
    ap.add_argument("--chapter", type=str, default=None, help="chapter prefix (e.g. '5', 'P01', 'APP') to list all paragraphs")
    ap.add_argument("--max", type=int, default=10, help="max results (default: 10)")
    ap.add_argument("--json", action="store_true", help="output as JSON")
    args = ap.parse_args()

    if args.chapter is not None:
        results = search_chapter(args.chapter)
    elif args.keyword:
        results = search(args.keyword, args.max)
    else:
        ap.print_help()
        sys.exit(1)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    if not results:
        label = args.keyword or f"chapter {args.chapter}"
        print(f"[not found] '{label}' — no matches in chapter pages.", file=sys.stderr)
        return

    for r in results:
        print(f"[PN={r['pn']}] {r['text']}")

    label = args.keyword or f"chapter {args.chapter}"
    print(f"\n{len(results)} result(s) for: {label}", file=sys.stderr)


if __name__ == "__main__":
    main()
