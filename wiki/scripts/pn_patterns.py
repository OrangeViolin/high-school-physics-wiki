"""
pn_patterns.py — Central PN (paragraph number) regex definitions.

PN format rules (3 rules):
  1. PN has 2 or 3 segments:  NNN-PPP  or  VVV-NNN-PPP
  2. First segment: exactly 3 uppercase letters/digits (e.g. GEN, 2CO, 001, P01)
  3. Second and third segments: 3–4 digits each, with optional 1-letter prefix
     (e.g. 001, 1234, A01, Z03)

Bracket style:
  Citation (wiki pages):    （NNN-PPP）   full-width parens
  Anchor   (chapter pages): [NNN-PPP]    square brackets
  Image block:              ::: image pn=NNN-PPP

All scripts that need PN regexes should import from here instead of
defining their own patterns.

Bracket style: Chinese wikis use full-width （）, English wikis use half-width ().
RE_PN is automatically selected based on local/config.md WIKI_LANG setting.
"""

import re
from pathlib import Path

# ── Base fragments (strings, compose into larger patterns) ────────────────

# First segment of 2-segment PN (NNN-PPP): exactly 3 letters/digits
# (e.g. GEN, 2CO, 001, P01). NNN is "章号:03d"，always 3 chars.
VOL = r'[A-Za-z0-9]{3}'
# First segment of 3-segment PN (VVV-NNN-PPP): 1–4 letters/digits
# (e.g. GEN, 2CO, V1, V01, 1, BPLI, 2024). VVV is "卷号"，spec LAW.spec.md §三 allows 1–4.
VV = r'[A-Za-z0-9]{1,4}'
# Second/third segment: 3–4 digits, optionally 1-letter prefix
# (兼容 hitchhiker 的 A01/P01/Z01 等附录/前言/尾声章节)
PP = r'[A-Z]?\d{2,4}'

# Composite first-segment matcher: width-aware between 2-seg and 3-seg PN.
# Lookahead peeks for a 3rd segment; if present, allow VV (1–4 chars),
# else require strict VOL (3 chars). Group structure unchanged for callers.
FIRST = rf'(?:(?={VV}-{PP}-{PP}){VV}|{VOL})'

# ── Primary patterns ──────────────────────────────────────────────────────

# [NNN-PPP] or [VVV-NNN-PPP] — anchor at start of chapter-page line
# group(1)=first (3-char for 2-seg, 1–3 char for 3-seg), group(2)=second, group(3)=third or None, group(4)=rest
# Callers must check wiki PN_SCHEME to disambiguate 3-segment PN semantics.
PN_ANCHOR_RE = re.compile(rf'^\[({FIRST})-({PP})(?:-({PP}))?\]\s*(.*)')

# ::: image pn=NNN-PPP or pn=VVV-NNN-PPP — image block in chapter pages
IMAGE_PN_RE = re.compile(rf'^:::\s+image\s+pn=({FIRST})-({PP})')

# （NNN-PPP） or （VVV-NNN-PPP） — inline citation in wiki pages (with capture groups)
# group(1)=first, group(2)=second, group(3)=third (or None)
PN_CITE_RE = re.compile(rf'（({FIRST})-({PP})(?:-({PP}))?）')

# （NNN-PPP） or （VVV-NNN-PPP） — full-width bracket variant
RE_PN_FULL = re.compile(rf'（{FIRST}-{PP}(?:-{PP})?）')

# [^NNN-PPP] or [^NNN-PPP-SSS] — caret (footnote-style) citation (malformed)
# Matches Markdown footnote syntax wrongly used as PN citation.
# group(1)=first, group(2)=second, group(3)=third (or None)
PN_CARET_CITE_RE = re.compile(rf'\[\^({FIRST})-({PP})(?:-({PP}))?\]')

# (NNN-PPP) or (VVV-NNN-PPP) — half-width bracket variant (English wikis)
RE_PN_HALF = re.compile(rf'\({FIRST}-{PP}(?:-{PP})?\)')

# [（(]NNN-PPP[）)] or [（(]VVV-NNN-PPP[）)] — both bracket types, full PN in group(1)
# Used by pn_validator.py for extraction from wiki page content.
RE_PN_REF = re.compile(rf'[（(]({FIRST}-{PP}(?:-{PP})?)[）)]')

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

# Bare PN (with optional third segment), width-aware:
#   2-seg: VOL(3)-PP        e.g. 003-042, GEN-001
#   3-seg: VV(1–3)-PP-PP    e.g. GEN-001-001, 1-001-001, V01-003-016
RE_BARE_PN = re.compile(rf'^(?:{VV}-\d{{3,4}}-\d{{3,4}}|{VOL}-\d{{3,4}})$')

# ── Lint patterns ─────────────────────────────────────────────────────────
# These detect formatting violations.  Each one matches only the bad form
# so that valid PN citations are not flagged.

# Fragment used in lint patterns: first segment (exactly 3 uppercase letters/digits)
_LINT_CH = r'[A-Za-z0-9]{3}'
# Full PN in lint context (2 or 3 segments)
_LINT_PN = rf'{_LINT_CH}-\d{{3,4}}(?:-\d{{3,4}})?'

# A: multiple PNs in one full-width paren pair, comma-separated
#    （001-038，003-001） → （001-038）（003-001）
#    也匹配三个以上： （008-040，008-051，008-052，008-053）
RE_COMMA_IN_PAREN = re.compile(
    rf'（({_LINT_PN})[\s]*[，,][\s]*({_LINT_PN})(?:[\s]*[，,][\s]*{_LINT_PN})*）'
)
# A cleanup: stray space inside parens after A-fix
RE_SPACE_AFTER_PAREN = re.compile(rf'（\s+({_LINT_PN})）')
RE_PAREN_SPACE = re.compile(
    rf'（{_LINT_PN}）\s*（\s+({_LINT_PN})）'
)

# D: range word "至" inside parens — must be outside
RE_RANGE_IN_PAREN = re.compile(rf'（{_LINT_PN}至{_LINT_PN}）')

# E: half-width parens  (NNN-PPP) or (VVV-NNN-PPP)  — CJK only
# In English wikis half-width （） is the correct form; lint skips via is_cjk.
RE_HALFWIDTH_PAREN = re.compile(rf'\({_LINT_PN}\)')

# F1: chapter part too short (< 3 digits) — only for fully numeric chapters
RE_SHORT_CHAPTER = re.compile(r'（(\d{1,2}-\d{3,4})）')
# F2: paragraph part too short (< 3 digits)
RE_SHORT_PARAGRAPH = re.compile(r'（\d{3,4}-\d{1,2}）')
# F3: paragraph part too long (> 4 digits)
RE_LONG_PARAGRAPH = re.compile(r'（\d{3,4}-\d{5,}）')

# H: bare PN in a table cell  | 001-054 |
RE_TABLE_BARE_PN = re.compile(rf'\|\s*{_LINT_PN}\s*\|')

# I: PN inside frontmatter description field
RE_FM_DESCRIPTION_PN = re.compile(
    rf'^description:\s*.*（{_LINT_PN}）', re.MULTILINE
)

# J: bare PN as standalone line (no surrounding parens)
RE_BARE_PN_LINE = re.compile(rf'^{_LINT_PN}\s*$', re.MULTILINE)

# K: square-bracket PN in a non-chapter page  [NNN-PPP] or [VVV-NNN-PPP]
RE_SQUARE_BRACKET_PN = re.compile(rf'(?<!\[)\[({_LINT_PN})\](?!\])')

# Blockquote line that is purely one or more PN citations
RE_BQ_PN_LINE = re.compile(rf'^>\s*(?:（{_LINT_PN}）\s*)+$')
# Same but outside a blockquote
RE_STANDALONE_PN = re.compile(rf'^(?:（{_LINT_PN}）\s*)+$')

# G: slash or 顿号 merged PNs inside parens — （001-038/002-001） or （001-038、002-001）
#    Also catches partial merge: （001-038/002） or （001-038、002）
#    + 重复匹配： （016-060/073/087）三重斜线
RE_SLASH_IN_PAREN = re.compile(
    rf'（{_LINT_PN}(?:[/、]{_LINT_PN}|[/、]{_LINT_CH})+）'
)
