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
