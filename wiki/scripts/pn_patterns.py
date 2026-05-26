"""
pn_patterns.py — Central PN (paragraph number) regex definitions.

PN format:
  Citation (wiki pages):    （NNN-PPP）   full-width parens
  Anchor   (chapter pages): [NNN-PPP]    square brackets
  Image block:              ::: image pn=NNN-PPP

Chapter part (NNN / NNNN): 3 or 4 digits, or P-prefix (P01, P02 …)
Volume prefix (VVV):       1-4 letter-start alphanumeric, or 1-2 digit-only (e.g. "3")
Paragraph part (PPP / PPPP): 3 or 4 digits

All scripts that need PN regexes should import from here instead of
defining their own patterns.

Bracket style: Chinese wikis use full-width （）, English wikis use half-width ().
RE_PN is automatically selected based on local/config.md WIKI_LANG setting.
"""

import re
from pathlib import Path

# ── Base fragments (strings, compose into larger patterns) ────────────────

# Chapter part: 3–4 digits, or P-prefix
CH = r'(?:\d{3,4}|P\d{2})'
# Volume prefix: letter-start alphanumeric 1-4, or digit-only 1-2 (e.g. "3" for three-body)
VOL = r'(?:[A-Z][A-Z0-9]{0,3}|[1-9]\d?)'
# First segment: volume or chapter (order matters — VOL first to avoid [A-Z] prefix ambiguity)
FIRST = rf'(?:{VOL}|{CH})'
# Paragraph part: 3–4 digits
PP = r'\d{3,4}'
# Sub-segment part: 3 digits (optional, used by NNN-PPP-SSS)
SS = r'\d{3}'

# ── Primary patterns ──────────────────────────────────────────────────────

# [NNN-PPP] or [NNN-PPP-SSS] or [VVV-NNN-PPP] — anchor at start of chapter-page line
# group(1)=FIRST (CH or VOL), group(2)=PP, group(3)=SS (or None), group(4)=rest of line
# Callers must check wiki PN_SCHEME to disambiguate 3-segment PN: standard=NNN-PPP-SSS, volume=VVV-NNN-PPP
PN_ANCHOR_RE = re.compile(rf'^\[({FIRST})-({PP})(?:-({SS}))?\]\s*(.*)')

# ::: image pn=NNN-PPP or pn=VVV-NNN-PPP — image block in chapter pages
IMAGE_PN_RE = re.compile(rf'^:::\s+image\s+pn=({FIRST})-({PP})')

# （NNN-PPP） or （NNN-PPP-SSS） or （VVV-NNN-PPP） — inline citation in wiki pages (with capture groups)
# group(1)=FIRST, group(2)=PP, group(3)=SS (or None)
PN_CITE_RE = re.compile(rf'（({FIRST})-({PP})(?:-({SS}))?）')

# （NNN-PPP） or （NNN-PPP-SSS） or （VVV-NNN-PPP） — full-width bracket variant
RE_PN_FULL = re.compile(rf'（{FIRST}-{PP}(?:-{SS})?）')

# [^NNN-PPP] or [^NNN-PPP-SSS] — caret (footnote-style) citation (malformed)
# Matches Markdown footnote syntax wrongly used as PN citation.
# group(1)=FIRST, group(2)=PP, group(3)=SS (or None)
PN_CARET_CITE_RE = re.compile(rf'\[\^({FIRST})-({PP})(?:-({SS}))?\]')

# (NNN-PPP) or (NNN-PPP-SSS) or (VVV-NNN-PPP) — half-width bracket variant (English wikis)
RE_PN_HALF = re.compile(rf'\({FIRST}-{PP}(?:-{SS})?\)')

def _detect_pn_lang() -> str:
    """Read WIKI_LANG from local/config.md (cwd = wiki root)."""
    try:
        cfg = Path('local/config.md')
        if cfg.exists():
            for line in cfg.read_text(encoding='utf-8').splitlines():
                if line.startswith('WIKI_LANG='):
                    return line.split('=', 1)[1].strip()
    except Exception:
        pass
    return 'zh'

# Language-aware alias used by build_registry, compute_quality, etc.
RE_PN = RE_PN_HALF if _detect_pn_lang() == 'en' else RE_PN_FULL

# ── Entity PN patterns ────────────────────────────────────────
# Entity type prefix: P(person), C(concept), L(place), E(event); T(theme) reserved
ENTITY_TYPES = r'[PCLET]'
ENTITY_SLUG = r'[A-Z][A-Z0-9_]{1,31}'

# [P-ABRAHAM] — anchor at top of entity page
# group(1)=type, group(2)=slug, group(3)=rest of line
ENTITY_ANCHOR_RE = re.compile(rf'^\[({ENTITY_TYPES})-({ENTITY_SLUG})\]\s*(.*)')

# （P-ABRAHAM） — full-width inline citation in wiki pages
# group(1)=type, group(2)=slug
ENTITY_CITE_RE = re.compile(rf'（({ENTITY_TYPES})-({ENTITY_SLUG})）')

# (P-ABRAHAM) — half-width inline variant (English wikis, non-capturing)
ENTITY_CITE_HALF_RE = re.compile(rf'\({ENTITY_TYPES}-{ENTITY_SLUG}\)')

# ^[A-Z0-9]{1,4}-\d{3,4}(-\d{3})?$  — bare PN (with optional sub-segment) as the entire string
RE_BARE_PN = re.compile(rf'^[A-Z0-9]{{1,4}}-\d{{3,4}}(?:-\d{{3}})?$')

# ── Lint patterns ─────────────────────────────────────────────────────────
# These detect formatting violations.  Each one matches only the bad form
# so that valid PN citations are not flagged.
#
# Note: lint patterns use (?:{VOL}|{CH_FIRST}) for the first PN segment,
# where VOL is [A-Z][A-Z0-9]{{0,3}} and CH_FIRST is \d{{3,4}} (the
# minimum valid digit chapter length).  This avoids false-positives when
# checking VOL-prefixed wiki pages.

# Fragment used in lint patterns: volume or minimum digit chapter (3 digits)
_LINT_CH = r'(?:[A-Z][A-Z0-9]{0,3}|[1-9]\d?|\d{3,4})'

# A: multiple PNs in one full-width paren pair, comma-separated
#    （001-038，003-001） → （001-038）（003-001）
RE_COMMA_IN_PAREN = re.compile(
    rf'（({_LINT_CH}-\d{{3,4}})[\s]*[，,][\s]*({_LINT_CH}-\d{{3,4}})）'
)
# A cleanup: stray space inside parens after A-fix
RE_SPACE_AFTER_PAREN = re.compile(rf'（\s+({_LINT_CH}-\d{{3,4}})）')
RE_PAREN_SPACE = re.compile(
    rf'（{_LINT_CH}-\d{{3,4}}）\s*（\s+({_LINT_CH}-\d{{3,4}})）'
)

# D: range word "至" inside parens — must be outside
RE_RANGE_IN_PAREN = re.compile(rf'（{_LINT_CH}-\d{{3,4}}至{_LINT_CH}-\d{{3,4}}）')

# E: half-width parens  (NNN-PPP)
RE_HALFWIDTH_PAREN = re.compile(rf'\({_LINT_CH}-\d{{3,4}}\)')

# F1: chapter part too short (< 3 digits) — only for fully numeric chapters
#     NOTE: wiki with PN_SCHEME=volume may have valid 1-digit VOL like "3";
#           the linter should be called with --scheme flag to avoid false positives.
RE_SHORT_CHAPTER = re.compile(r'（(\d{1,2}-\d{3,4})）')
# F2: paragraph part too short (< 3 digits)
RE_SHORT_PARAGRAPH = re.compile(r'（\d{3,4}-\d{1,2}）')
# F3: paragraph part too long (> 4 digits)
RE_LONG_PARAGRAPH = re.compile(r'（\d{3,4}-\d{5,}）')

# H: bare PN in a table cell  | 001-054 |
RE_TABLE_BARE_PN = re.compile(rf'\|\s*{_LINT_CH}-\d{{3,4}}\s*\|')

# I: PN inside frontmatter description field
RE_FM_DESCRIPTION_PN = re.compile(
    rf'^description:\s*.*（{_LINT_CH}-\d{{3,4}}）', re.MULTILINE
)

# J: bare PN as standalone line (no surrounding parens)
RE_BARE_PN_LINE = re.compile(rf'^{_LINT_CH}-\d{{3,4}}\s*$', re.MULTILINE)

# K: square-bracket PN in a non-chapter page  [NNN-PPP]
RE_SQUARE_BRACKET_PN = re.compile(rf'(?<!\[)\[({_LINT_CH}-\d{{3,4}})\](?!\])')

# Blockquote line that is purely one or more PN citations
RE_BQ_PN_LINE = re.compile(rf'^>\s*(?:（{_LINT_CH}-\d{{3,4}}）\s*)+$')
# Same but outside a blockquote
RE_STANDALONE_PN = re.compile(rf'^(?:（{_LINT_CH}-\d{{3,4}}）\s*)+$')

# G: slash or 顿号 merged PNs inside parens — （001-038/002-001） or （001-038、002-001）
#    Also catches partial merge: （001-038/002） or （001-038、002）
RE_SLASH_IN_PAREN = re.compile(
    rf'（{_LINT_CH}-\d{{3,4}}(?:[/、]{_LINT_CH}-\d{{3,4}}|[/、]{_LINT_CH})）'
)
