"""
pn_patterns.py — Central PN (paragraph number) regex definitions.

PN format:
  Citation (wiki pages):    （NNN-PPP）   full-width parens
  Anchor   (chapter pages): [NNN-PPP]    square brackets
  Image block:              ::: image pn=NNN-PPP

Chapter part (NNN / NNNN): 3 or 4 digits, or P-prefix (P01, P02 …)
Paragraph part (PPP / PPPP): 3 or 4 digits

All scripts that need PN regexes should import from here instead of
defining their own patterns.
"""

import re

# ── Base fragments (strings, compose into larger patterns) ────────────────

# Chapter part: 3–4 digits, or P-prefix
CH = r'(?:\d{3,4}|P\d{2})'
# Paragraph part: 3–4 digits
PP = r'\d{3,4}'
# Sub-segment part: 3 digits (optional, used by NNN-PPP-SSS)
SS = r'\d{3}'

# ── Primary patterns ──────────────────────────────────────────────────────

# [NNN-PPP] or [NNN-PPP-SSS] — anchor at start of chapter-page line
# group(1)=CH, group(2)=PP, group(3)=SS (or None), group(4)=rest of line
PN_ANCHOR_RE = re.compile(rf'^\[({CH})-({PP})(?:-({SS}))?\]\s*(.*)')

# ::: image pn=NNN-PPP  — image block in chapter pages
IMAGE_PN_RE = re.compile(rf'^:::\s+image\s+pn=({CH})-({PP})')

# （NNN-PPP）  — inline citation in wiki pages (with capture groups)
PN_CITE_RE = re.compile(rf'（({CH})-({PP})）')

# （NNN-PPP）  — full citation match without capture groups (counting / detection)
RE_PN_FULL = re.compile(rf'（{CH}-{PP}）')

# Alias used by build_registry and compute_quality
RE_PN = RE_PN_FULL

# ^\d{3,4}-\d{3,4}(-\d{3})?$  — bare PN (with optional sub-segment) as the entire string
RE_BARE_PN = re.compile(rf'^\d{{3,4}}-\d{{3,4}}(?:-\d{{3}})?$')

# ── Lint patterns ─────────────────────────────────────────────────────────
# These detect formatting violations.  Each one matches only the bad form
# so that valid PN citations are not flagged.

# A: multiple PNs in one full-width paren pair, comma-separated
#    （001-038，003-001） → （001-038）（003-001）
RE_COMMA_IN_PAREN = re.compile(
    r'（(\d{3,4}-\d{3,4})[\s]*[，,][\s]*(\d{3,4}-\d{3,4})）'
)
# A cleanup: stray space inside parens after A-fix
RE_SPACE_AFTER_PAREN = re.compile(r'（\s+(\d{3,4}-\d{3,4})）')
RE_PAREN_SPACE = re.compile(
    r'（\d{3,4}-\d{3,4}）\s*（\s+(\d{3,4}-\d{3,4})）'
)

# D: range word "至" inside parens — must be outside
RE_RANGE_IN_PAREN = re.compile(r'（\d{3,4}-\d{3,4}至\d{3,4}-\d{3,4}）')

# E: half-width parens  (NNN-PPP)
RE_HALFWIDTH_PAREN = re.compile(r'\(\d{3,4}-\d{3,4}\)')

# F1: chapter part too short (< 3 digits)
RE_SHORT_CHAPTER = re.compile(r'（\d{1,2}-\d{3,4}）')
# F2: paragraph part too short (< 3 digits)
RE_SHORT_PARAGRAPH = re.compile(r'（\d{3,4}-\d{1,2}）')
# F3: paragraph part too long (> 4 digits)
RE_LONG_PARAGRAPH = re.compile(r'（\d{3,4}-\d{5,}）')

# H: bare PN in a table cell  | 001-054 |
RE_TABLE_BARE_PN = re.compile(r'\|\s*\d{3,4}-\d{3,4}\s*\|')

# I: PN inside frontmatter description field
RE_FM_DESCRIPTION_PN = re.compile(
    r'^description:\s*.*（\d{3,4}-\d{3,4}）', re.MULTILINE
)

# J: bare PN as standalone line (no surrounding parens)
RE_BARE_PN_LINE = re.compile(r'^\d{3,4}-\d{3,4}\s*$', re.MULTILINE)

# K: square-bracket PN in a non-chapter page  [NNN-PPP]
RE_SQUARE_BRACKET_PN = re.compile(r'(?<!\[)\[(\d{3,4}-\d{3,4})\](?!\])')

# Blockquote line that is purely one or more PN citations
RE_BQ_PN_LINE = re.compile(r'^>\s*(?:（\d{3,4}-\d{3,4}）\s*)+$')
# Same but outside a blockquote
RE_STANDALONE_PN = re.compile(r'^(?:（\d{3,4}-\d{3,4}）\s*)+$')

# G: slash or 顿号 merged PNs inside parens — （001-038/002-001） or （001-038、002-001）
#    Also catches partial merge: （001-038/002） or （001-038、002）
RE_SLASH_IN_PAREN = re.compile(
    r'（\d{3,4}-\d{3,4}(?:[/、]\d{3,4}-\d{3,4}|[/、]\d{3,4})）'
)
