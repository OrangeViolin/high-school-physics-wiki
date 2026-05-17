#!/usr/bin/env python3
"""
将章节正文中的作者-年份引用自动映射为 Bibliography PN 链接。

从 Bibliography.md 构建（姓氏, 年份）→ PN 的索引，
扫描章节文件，将匹配的引用替换为 [[Bibliography#PN|display]] 格式。

来源: RFC-aima-0022

用法：
    python3 wiki/scripts/link_bib_citations.py --all
    python3 wiki/scripts/link_bib_citations.py --chapter Chapter-1.md
    python3 wiki/scripts/link_bib_citations.py --dry-run
"""

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

from page_utils import get_pages

YEAR_PAT = r'(?:1[89]\d{2}|20[012]\d)[a-z]?'

# ── 1. Bibliography Index ──────────────────────────────────────────────────────

RE_BIB_AUTHOR = re.compile(
    r'^\[(\d{3}-\d+)\].*?\*\*([^*]+)\*\*,\s*(.*?)\s*\(' + r'(' + YEAR_PAT + r')' + r'\)'
)
RE_AND_SURNAME = re.compile(r'\band\s+([A-Z][a-zA-Z]*)\s*[,(]')


def parse_bibliography(path: Path) -> dict[tuple[str, str], list[str]]:
    """Parse Bibliography.md, build surname→PN index with conflict preservation."""
    raw: dict[tuple[str, str], list[str]] = {}
    dedup: dict[tuple[str, str], set[str]] = {}

    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        m = RE_BIB_AUTHOR.search(line)
        if not m:
            continue
        pn = m.group(1)
        first_surname = m.group(2).strip()
        author_rest = m.group(3)
        year = m.group(4)

        key = (first_surname.lower(), year)
        dedup.setdefault(key, set()).add(pn)

        and_m = RE_AND_SURNAME.search(author_rest)
        if and_m:
            second = and_m.group(1)
            pair = sorted([first_surname.lower(), second.lower()])
            pair_key = (f"{pair[0]} and {pair[1]}", year)
            dedup.setdefault(pair_key, set()).add(pn)

    return {k: sorted(v) for k, v in dedup.items()}


def lookup(index: dict[tuple[str, str], list[str]],
           surname: str, year: str) -> str | None:
    """Look up (surname, year). Return PN if uniquely resolvable."""
    pns = index.get((surname.lower(), year))
    if pns:
        return pns[0] if len(pns) == 1 else None
    lower = surname.lower()
    for (name_key, yr), pn_list in index.items():
        if yr == year:
            parts = name_key.split(" and ")
            if len(parts) == 2 and lower in parts and len(pn_list) == 1:
                return pn_list[0]
    return None


def lookup_pair(index: dict[tuple[str, str], list[str]],
                s1: str, s2: str, year: str) -> str | None:
    """Look up (s1 and s2, year). Return PN if uniquely resolvable."""
    pair = sorted([s1.lower(), s2.lower()])
    pns = index.get((f"{pair[0]} and {pair[1]}", year))
    return pns[0] if pns and len(pns) == 1 else None


def make_wikilink(pn: str, display: str) -> str:
    return f"[[Bibliography#{pn}|{display}]]"


# ── 2. Citation Regex Patterns ──────────────────────────────────────────────────

_PARTICLE = r'(?:[Dd]e|[Vv]an|[Vv]on|del|da|do|dos|[Dd]en|[Dd]er)'
SURNAME_PAT = r'(?:' + _PARTICLE + r'\s+)*[A-Z]\w*'

RE_PAREN_SINGLE = re.compile(
    r'\('
    r'(' + SURNAME_PAT + r'),'
    r'\s*(' + YEAR_PAT + r')'
    r'(?:,\s*p\.?\s*\d+(?:[–-]\d+)?)?'
    r'\)'
)

RE_PAREN_AND = re.compile(
    r'\('
    r'(' + SURNAME_PAT + r')\s+and\s+(' + SURNAME_PAT + r')'
    r'\s*,\s*(' + YEAR_PAT + r')'
    r'(?:,\s*p\.?\s*\d+(?:[–-]\d+)?)?'
    r'\)'
)

RE_PAREN_ETAL = re.compile(
    r'\('
    r'(' + SURNAME_PAT + r')\s+'
    r'\*?et\s+al[.*,]*?\s*'
    r'(' + YEAR_PAT + r')'
    r'(?:,\s*p\.?\s*\d+(?:[–-]\d+)?)?'
    r'\)'
)

RE_TEXT_SINGLE = re.compile(
    r'(?<![\w,(])'
    r'(' + SURNAME_PAT + r')\s*\(' + r'(' + YEAR_PAT + r')' + r'\)'
)

RE_TEXT_AND = re.compile(
    r'(?<![\w,(])'
    r'(' + SURNAME_PAT + r')\s+and\s+(' + SURNAME_PAT + r')\s*\(' + r'(' + YEAR_PAT + r')' + r'\)'
)

RE_TEXT_ETAL = re.compile(
    r'(?<![\w,(])'
    r'(' + SURNAME_PAT + r')\s+'
    r'\*?et\s+al\.?\*?,?\s*\(' + r'(' + YEAR_PAT + r')' + r'\)'
)

RE_PAREN_CONTENT = re.compile(r'\(([^)]+)\)')

# ── 3. Chapter Processing ───────────────────────────────────────────────────────


def _try_link_citation(text: str, index: dict) -> str | None:
    """Try to link one citation string like 'Turing, 1936' or 'Newell and Simon, 1961'."""
    m = re.match(
        r'^\s*(' + SURNAME_PAT + r')\s+\*?et\s+al[.*,]*?\s*(' + YEAR_PAT + r')\s*$',
        text
    )
    if m:
        pn = lookup(index, m.group(1), m.group(2))
        return make_wikilink(pn, text.strip()) if pn else None

    m = re.match(
        r'^\s*(' + SURNAME_PAT + r')\s+and\s+(' + SURNAME_PAT + r')\s*,?\s*('
        + YEAR_PAT + r')\s*$',
        text
    )
    if m:
        pn = lookup_pair(index, m.group(1), m.group(2), m.group(3))
        if pn is None:
            pn = lookup(index, m.group(1), m.group(3))
        return make_wikilink(pn, text.strip()) if pn else None

    m = re.match(
        r'^\s*(' + SURNAME_PAT + r')\s*,?\s*(' + YEAR_PAT + r')\s*$', text
    )
    if m:
        pn = lookup(index, m.group(1), m.group(2))
        return make_wikilink(pn, text.strip()) if pn else None

    return None


def _is_inside_wikilink(text: str, pos: int) -> bool:
    """Check if position pos is inside a [[...]] wikilink."""
    before = text[:pos]
    last_open = before.rfind('[[')
    if last_open == -1:
        return False
    last_close = before.rfind(']]')
    return last_close < last_open


def _replace_matches(
    text: str, pattern: re.Pattern, index: dict,
    dry_run: bool, unmatched: set[str],
) -> str:
    """Replace all matched citations verified against index."""
    result = text
    replacements: list[tuple[int, int, str]] = []

    for m in reversed(list(pattern.finditer(result))):
        if _is_inside_wikilink(result, m.start()):
            continue
        groups = m.groups()
        year = groups[-1]
        pn = None

        if len(groups) == 3:
            s1, s2, year = groups
            pn = lookup_pair(index, s1, s2, year)
            if pn is None:
                pn = lookup(index, s1, year)
        elif len(groups) == 2:
            pn = lookup(index, groups[0], year)

        full = m.group(0)
        if pn:
            if not dry_run:
                replacements.append((m.start(), m.end(), make_wikilink(pn, full.strip())))
        else:
            unmatched.add(full.strip())

    for start, end, repl in replacements:
        result = result[:start] + repl + result[end:]

    return result


def process_multi_citations(
    text: str, index: dict, dry_run: bool, unmatched: set[str]
) -> str:
    """Handle (A, Y; B, Y) multi-citation groups."""
    result = text
    replacements: list[tuple[int, int, str]] = []

    for m in reversed(list(RE_PAREN_CONTENT.finditer(result))):
        content = m.group(1)
        if ";" not in content and ";;" not in content:
            continue
        parts = [p.strip() for p in re.split(r'\s*[;;]\s*', content)]
        if len(parts) < 2:
            continue
        if not any(p and p[0].isupper() for p in parts):
            continue

        linked: list[str] = []
        any_linked = False
        for part in parts:
            link = _try_link_citation(part, index)
            if link:
                linked.append(link)
                any_linked = True
            else:
                linked.append(part)
                unmatched.add(part)

        if any_linked and not dry_run:
            replacements.append((m.start(), m.end(), "(" + "; ".join(linked) + ")"))

    for start, end, repl in replacements:
        result = result[:start] + repl + result[end:]

    return result


def process_chapter(
    path: Path, index: dict, dry_run: bool = False
) -> tuple[int, int, set[str]]:
    """Process one chapter file. Returns (n_replaced, n_unmatched, unmatched_set)."""
    original = path.read_text(encoding="utf-8")
    text = original
    all_unmatched: set[str] = set()

    text = process_multi_citations(text, index, dry_run, all_unmatched)
    text = _replace_matches(text, RE_PAREN_AND, index, dry_run, all_unmatched)
    text = _replace_matches(text, RE_PAREN_ETAL, index, dry_run, all_unmatched)
    text = _replace_matches(text, RE_PAREN_SINGLE, index, dry_run, all_unmatched)
    text = _replace_matches(text, RE_TEXT_AND, index, dry_run, all_unmatched)
    text = _replace_matches(text, RE_TEXT_ETAL, index, dry_run, all_unmatched)
    text = _replace_matches(text, RE_TEXT_SINGLE, index, dry_run, all_unmatched)

    all_patterns = [RE_PAREN_AND, RE_PAREN_ETAL, RE_PAREN_SINGLE,
                    RE_TEXT_AND, RE_TEXT_ETAL, RE_TEXT_SINGLE]
    n_found = sum(len(list(p.finditer(original))) for p in all_patterns)

    if not dry_run and text != original:
        path.write_text(text, encoding="utf-8")

    return n_found, len(all_unmatched), all_unmatched


# ── Main ────────────────────────────────────────────────────────────────────────


def main():
    parser = argparse.ArgumentParser(
        description="Link author-year citations to Bibliography PN entries"
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--all", action="store_true",
                       help="Process all Chapter-*.md files")
    group.add_argument("--chapter", type=str,
                       help="Process a single chapter (e.g., Chapter-1.md)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Preview only, don't modify")
    parser.add_argument("--wiki-root", default=None,
                        help="wiki 根目录（默认 $WIKI_ROOT 或 cwd）")
    args = parser.parse_args()

    if not args.all and not args.chapter:
        parser.print_help()
        sys.exit(1)

    wiki_root = Path(args.wiki_root) if args.wiki_root else None
    docs_pages = get_pages(wiki_root)
    bibliography_path = docs_pages / "Bibliography.md"

    if not bibliography_path.exists():
        print(f"[link_bib] ERROR: not found: {bibliography_path}")
        sys.exit(1)

    print("[link_bib] Parsing Bibliography.md...")
    index = parse_bibliography(bibliography_path)
    n_keys = len(index)
    n_single = sum(1 for v in index.values() if len(v) == 1)
    print(f"[link_bib] Index: {n_keys} keys ({n_single} unique)")

    if args.chapter:
        chapters = [docs_pages / args.chapter]
    else:
        chapters = sorted(docs_pages.rglob("Chapter-*.md"))

    total_found = 0
    total_unmatched = 0
    all_unmatched: set[str] = set()

    for ch_path in chapters:
        if not ch_path.exists():
            print(f"  SKIP: {ch_path.name}")
            continue

        n_found, n_unm, unmatched = process_chapter(
            ch_path, index, dry_run=args.dry_run
        )
        total_found += n_found
        total_unmatched += n_unm
        all_unmatched |= unmatched
        tag = "dry-run" if args.dry_run else "ok"
        print(f"  {ch_path.name}: {n_found} cit., {n_unm} unmatch [{tag}]")

    print(f"\n[link_bib] Total: {total_found} citation occurrences")
    if total_unmatched > 0:
        print(f"[link_bib] Unmatched patterns: {total_unmatched}")
        for u in sorted(all_unmatched):
            print(f"  ⚠  {u}")

    if args.dry_run and total_found > 0:
        print("[link_bib] DRY-RUN: run without --dry-run to apply")


if __name__ == "__main__":
    main()
