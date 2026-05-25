#!/usr/bin/env python3
"""pn_structure_verify.py — FIX24: PN 定义格式与不当赋号检查修复。

来源: RFC-ggs-0009 / FIX24-pn-structure-verify

扫描已赋号的章节页面，检查 [NNN-PPP] 和 pn=NNN-PPP 定义是否符合规范，
检测并对不当赋号元素报警。--fix 模式可自动修复机械性问题。

用法:
    python3 pn_structure_verify.py --dir docs/wiki/pages/
    python3 pn_structure_verify.py --dir docs/wiki/pages/ --fix
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

from page_utils import iter_pages, get_pn_scheme
from pn_patterns import CH, VOL, PP, SS

# First segment: volume or chapter
_FIRST = rf'(?:{VOL}|{CH})'

# ── Regex patterns ──────────────────────────────────────────────────────────

# A1: leading space before [
RE_A1_LEADING_SPACE = re.compile(r'^ \[')

# A2: NNN not zero-padded (1 or 2 digits before hyphen inside brackets)
RE_A2_SHORT_NNN = re.compile(r'\[[1-9]\d?-' + PP + r'\]')

# A3: fullwidth/halfwidth paren at LINE START where [ should be
# Only flag at start of line (PN anchor position), not mid-line (citations)
RE_A3_FULLWIDTH_PAREN = re.compile(r'^（(' + _FIRST + r')-(' + PP + r')）')
RE_A3_HALFWIDTH_PAREN = re.compile(r'^\((' + _FIRST + r')-(' + PP + r')\)')

# A4: multiple PNs inside one bracket: [039-12, 040-13]
RE_A4_MULTI_PN = re.compile(
    r'\[(' + _FIRST + r')-(' + PP + r')\s*[,，]\s*(' + _FIRST + r')-(' + PP + r')\]'
)

# A5: paragraph missing PN — see scan logic

# A6: content duplicate — tracked per PN across file (see scan logic)

# A7: 2+ spaces between ] and body text
RE_A7_SPACE_AFTER = re.compile(r'^\[(' + _FIRST + r')-(' + PP + r')\]\s{2,}')

# A8: PPP exceeding 3 digits (> 999)
RE_A8_PPP_OVERFLOW = re.compile(r'^\[(' + _FIRST + r')-(\d{4,})\]\s*')

# B1: ::: no space after (immediately followed by letter)
RE_B1_NO_SPACE = re.compile(r'^:::[a-z]')

# B2: image block missing pn=
RE_B2_IMAGE_NO_PN = re.compile(r'^::: image\b(?!.*\bpn=)')

# B3: table block missing pn=
RE_B3_TABLE_NO_PN = re.compile(r'^::: table\b(?!.*\bpn=)')

# B4: pn= format invalid
RE_B4_PN_FORMAT = re.compile(r'\bpn=(?!\s*(' + _FIRST + r')-(' + PP + r')\b)')

# C1: heading with PN anchor
RE_C1_HEADING_PN = re.compile(r'^#{1,6}\s+.*\[(' + _FIRST + r')-(' + PP + r')\]')

# C2: superscript footnote without PN
RE_C2_FOOTNOTE_NO_PN = re.compile(r'^<sup>')

# C3: ::: closing line with PN
RE_C3_CLOSE_PN = re.compile(r'^:::\s+\[(' + _FIRST + r')-(' + PP + r')\]')

# C4: blockquote line with PN anchor
RE_C4_BQ_PN = re.compile(r'^>\s*\[(' + _FIRST + r')-(' + PP + r')\]')

# Valid PN anchor at line start — [NNN-PPP] or [NNN-PPP-SSS] or [VVV-NNN-PPP]
# group(1)=FIRST, group(2)=PP, group(3)=SS (or None), group(4)=body
_RE_PN_ANCHOR = re.compile(r'^\[(' + _FIRST + r')-(' + PP + r')(?:-(' + SS + r'))?\]\s*(.*)')
# Valid block pn= attribute — 2 groups: FIRST, PP
_RE_BLOCK_PN = re.compile(r'\bpn=(' + _FIRST + r')-(' + PP + r')\b')

# ── Chapter page detection ──────────────────────────────────────────────────

_FM_PREFIX_RE = re.compile(r'^pn_prefix:\s*(\S+)')


def is_chapter_page(path: Path) -> bool:
    """Check if a file is a chapter page (has pn_prefix in frontmatter)."""
    try:
        with open(path, encoding="utf-8") as f:
            first_line = f.readline()
            if first_line.strip() != '---':
                return False
            for line in f:
                line_stripped = line.strip()
                if line_stripped == '---':
                    break
                m = _FM_PREFIX_RE.match(line_stripped)
                if m:
                    return True
    except Exception:
        pass
    return False


# ── Issue tracking ──────────────────────────────────────────────────────────

class Issue:
    def __init__(self, code: str, file: str, line: int, msg: str,
                 fixable: bool = False, fix: str = ""):
        self.code = code
        self.file = file
        self.line = line
        self.msg = msg
        self.fixable = fixable
        self.fix = fix

    def __str__(self):
        return f"{self.file}:{self.line} [{self.code}] {self.msg}"


# ── Per-file scan ───────────────────────────────────────────────────────────

def scan_file(path: Path, fix: bool = False, scheme: str = 'standard') -> list[Issue]:
    issues: list[Issue] = []
    lines = path.read_text(encoding="utf-8").splitlines()
    modified = list(lines)

    pn_content: dict[str, str] = {}  # PN → first-seen body
    pn_order: list[str] = []

    # Track block state
    in_frontmatter = False
    in_fenced_block = False  # ``` code blocks
    in_block = False         # ::: block
    frontmatter_lines: set[int] = set()
    block_lines: set[int] = set()

    for i, line in enumerate(lines):
        lineno = i + 1
        stripped = line.strip()

        # ── Frontmatter boundary ──
        if i == 0 and stripped == '---':
            in_frontmatter = True
            frontmatter_lines.add(lineno)
            continue
        if in_frontmatter:
            frontmatter_lines.add(lineno)
            if stripped == '---':
                in_frontmatter = False
            continue

        # ── ::: block boundary ──
        skip_content_checks = False  # skip A/B/C but still track anchors
        if stripped == ':::':
            in_block = False
        elif stripped.startswith(':::') and in_block is False:
            block_lines.add(lineno)
            in_block = True
            # fall through: opening line still needs A/B/C checks
        elif in_block:
            block_lines.add(lineno)
            skip_content_checks = True  # skip A/B/C, but track anchors below

        # ── Code fence boundary ──
        if stripped.startswith('```'):
            in_fenced_block = not in_fenced_block
            continue
        if in_fenced_block:
            continue

        # ── A/B/C content checks (skipped inside ::: blocks) ──
        if not skip_content_checks:

            # A1: leading space before [
            m = RE_A1_LEADING_SPACE.search(line)
            if m:
                if fix:
                    modified[i] = line.lstrip()
                    issues.append(Issue("A1", path.name, lineno, "段首有多余空格",
                                        True, "已去除"))
                else:
                    issues.append(Issue("A1", path.name, lineno, "段首有多余空格",
                                        True))

            # A2: NNN not zero-padded
            m = RE_A2_SHORT_NNN.search(line)
            if m:
                issues.append(Issue("A2", path.name, lineno,
                                    f"NNN 未零填充: {m.group(0)}"))

            # A3: fullwidth/halfwidth paren instead of bracket
            m = RE_A3_FULLWIDTH_PAREN.search(line)
            if m:
                old = m.group(0)
                new = f"[{m.group(1)}-{m.group(2)}]"
                msg = f"使用全角括号: {old}"
                if fix:
                    modified[i] = modified[i].replace(old, new, 1)
                    issues.append(Issue("A3", path.name, lineno, msg,
                                        True, f"替换为 {new}"))
                else:
                    issues.append(Issue("A3", path.name, lineno, msg, True))

            m = RE_A3_HALFWIDTH_PAREN.search(line)
            if m:
                old = m.group(0)
                new = f"[{m.group(1)}-{m.group(2)}]"
                msg = f"使用半角括号: {old}"
                if fix:
                    modified[i] = modified[i].replace(old, new, 1)
                    issues.append(Issue("A3", path.name, lineno, msg,
                                        True, f"替换为 {new}"))
                else:
                    issues.append(Issue("A3", path.name, lineno, msg, True))

            # A4: multiple PNs in one bracket
            m = RE_A4_MULTI_PN.search(line)
            if m:
                issues.append(Issue("A4", path.name, lineno,
                                    f"多 PN 并列: [{m.group(1)}-{m.group(2)}, "
                                    f"{m.group(3)}-{m.group(4)}]"))

            # A7: 2+ spaces between ] and body text
            m = RE_A7_SPACE_AFTER.match(line)
            if m:
                if fix:
                    modified[i] = re.sub(
                        r'^(\[' + CH + r'-' + PP + r'\])\s{2,}', r'\1 ', line
                    )
                    issues.append(Issue("A7", path.name, lineno,
                                        "PN 后有多余空格", True, "已压缩"))
                else:
                    issues.append(Issue("A7", path.name, lineno,
                                        "PN 后有多余空格", True))

            # A8: PPP > 999
            m = RE_A8_PPP_OVERFLOW.match(line)
            if m:
                issues.append(Issue("A8", path.name, lineno,
                                    f"PPP 超过 3 位: {m.group(1)}-{m.group(2)}"))

            # B1: ::: no space after
            m = RE_B1_NO_SPACE.match(line)
            if m:
                if fix:
                    modified[i] = re.sub(r'^:::', '::: ', line)
                    issues.append(Issue("B1", path.name, lineno,
                                        "::: 后缺空格", True, "已插入"))
                else:
                    issues.append(Issue("B1", path.name, lineno,
                                        "::: 后缺空格", True))

            # B2: image block missing pn=
            m = RE_B2_IMAGE_NO_PN.match(line)
            if m:
                issues.append(Issue("B2", path.name, lineno, "图片块缺 pn= 属性"))

            # B3: table block missing pn=
            m = RE_B3_TABLE_NO_PN.match(line)
            if m:
                issues.append(Issue("B3", path.name, lineno, "表格块缺 pn= 属性"))

            # B4: pn= format invalid
            m = RE_B4_PN_FORMAT.search(line)
            if m and 'pn=' in line:
                pn_match = re.search(r'\bpn=(\S+)', line)
                val = pn_match.group(1) if pn_match else "?"
                issues.append(Issue("B4", path.name, lineno,
                                    f"pn= 格式错误: {val}"))

            # C1: heading with PN
            m = RE_C1_HEADING_PN.search(line)
            if m:
                if fix:
                    modified[i] = re.sub(
                        r'\s*\[(' + CH + r')-(' + PP + r')\]', '', line
                    )
                    issues.append(Issue("C1", path.name, lineno,
                                        "标题行含 PN 锚点", True, "已去除"))
                else:
                    issues.append(Issue("C1", path.name, lineno,
                                        "标题行含 PN 锚点", True))

            # C2: footnote without PN
            if RE_C2_FOOTNOTE_NO_PN.match(line):
                if not _RE_PN_ANCHOR.match(line):
                    issues.append(Issue("C2", path.name, lineno, "脚注定义遗漏 PN"))

            # C3: ::: closing line with PN
            m = RE_C3_CLOSE_PN.search(line)
            if m:
                if fix:
                    modified[i] = re.sub(
                        r'\s*\[(' + CH + r')-(' + PP + r')\]', '', line
                    )
                    issues.append(Issue("C3", path.name, lineno,
                                        "::: 闭合行含 PN 锚点", True, "已去除"))
                else:
                    issues.append(Issue("C3", path.name, lineno,
                                        "::: 闭合行含 PN 锚点", True))

            # C4: blockquote with PN
            if RE_C4_BQ_PN.match(line):
                issues.append(Issue("C4", path.name, lineno,
                                    "blockquote 行含 PN 锚点"))

        # ── Track PN anchors AND block pn= for A5/A6/C5/D class ──
        m = _RE_PN_ANCHOR.match(line)
        if m:
            pn = f"{m.group(1)}-{m.group(2)}" + (f"-{m.group(3)}" if m.group(3) else "")
            body = (m.group(4) or '').strip()
            if pn not in pn_order:  # avoid duplicates from pn= + anchor
                pn_order.append(pn)

            # A6: content duplicate
            if pn in pn_content:
                if body and body == pn_content[pn]:
                    issues.append(Issue("A6", path.name, lineno,
                                        f"PN {pn} 内容重复: {body[:50]}"))
            else:
                pn_content[pn] = body
        else:
            # Also track pn= from block attributes
            bm = _RE_BLOCK_PN.search(line)
            if bm:
                pn = f"{bm.group(1)}-{bm.group(2)}"
                if pn not in pn_order:
                    pn_order.append(pn)

    # ── A5: paragraphs missing PN (second pass) ──
    for i, line in enumerate(lines):
        lineno = i + 1
        stripped = line.strip()
        if not stripped:
            continue
        # Skip frontmatter, check lines inside :: blocks
        if lineno in frontmatter_lines or lineno in block_lines:
            continue
        if not _is_paragraph_line(stripped):
            continue
        # Skip lines already with PN anchor
        if _RE_PN_ANCHOR.match(stripped):
            continue
        issues.append(Issue("A5", path.name, lineno,
                            f"段首遗漏 PN: {stripped[:50]}"))

    # ── C5: consecutive short lines all with PN (poetry/quote) ──
    _check_c5(lines, path.name, issues)

    # ── D class: continuity ──
    if pn_order:
        _check_d1_continuity(pn_order, path.name, issues, scheme)
        # D2: only parent PNs (2 parts); sub-segments are checked by A1
        for pn in pn_order:
            if pn.count('-') == 1:  # parent PN only
                if not re.match(r'^(?:\d{3,4}|P\d{2})-001$', pn):
                    issues.append(Issue("D2", path.name, 0,
                                        f"起始 PN 非 xxx-001: {pn}"))
                break

    # ── Write back if fixed ──
    if fix and modified != lines:
        path.write_text("\n".join(modified) + "\n", encoding="utf-8")

    return issues


# ── Non-paragraph line detection ────────────────────────────────────────────

_SPECIAL_LINE_RE = re.compile(
    r'^(#|>|:::|\||!\[|```|\[//|\[image|\* |\- |\d+\. |<!--|\[a:|\[\^)'
)


def _is_paragraph_line(stripped: str) -> bool:
    """Check if a non-blank line is a regular paragraph (should have PN)."""
    return not _SPECIAL_LINE_RE.match(stripped)


def _check_c5(lines: list[str], fname: str, issues: list[Issue]):
    """Detect consecutive short lines all assigned PNs (poetry/quote)."""
    count = 0
    start_lineno = 0
    for i, line in enumerate(lines):
        lineno = i + 1
        stripped = line.strip()
        if _RE_PN_ANCHOR.match(stripped) and len(stripped) <= 60:
            if count == 0:
                start_lineno = lineno
            count += 1
        else:
            if count >= 4:
                issues.append(Issue("C5", fname, start_lineno,
                                    f"诗歌/引文疑似逐行赋 PN（连续 {count} 行）"))
            count = 0
    if count >= 4:
        issues.append(Issue("C5", fname, start_lineno,
                            f"诗歌/引文疑似逐行赋 PN（连续 {count} 行）"))


def _check_d1_continuity(pn_order: list[str], fname: str, issues: list[Issue],
                         scheme: str = 'standard'):
    """Check PN continuity.

    In standard mode: 2-segment = NNN-PPP (parent), 3-segment = NNN-PPP-SSS (sub).
    In volume mode:   2-segment = VVV-NNN (parent), 3-segment = VVV-NNN-PPP (paragraph).
    """
    last_parent_num: int | None = None
    last_parent_key: str | None = None
    sub_seqs: dict[str, list[int]] = {}  # parent_key -> list of last-segment numbers

    is_volume = (scheme == 'volume')

    for pn in pn_order:
        parts = pn.split('-')
        if len(parts) == 2:
            # standard: NNN-PPP (chapter-para); volume: VVV-NNN (volume-chapter)
            first, second = parts
            try:
                curr = int(second)
                if last_parent_num is not None and curr - last_parent_num > 1:
                    skip = curr - last_parent_num - 1
                    issues.append(Issue("D1", fname, 0,
                                        f"跳号: {last_parent_key} → {pn}（跳过 {skip} 个）"))
                last_parent_num = curr
                last_parent_key = pn
            except ValueError:
                pass
        elif len(parts) == 3:
            if is_volume:
                # VVV-NNN-PPP — PPP continuity within each VVV-NNN
                parent = f"{parts[0]}-{parts[1]}"
                try:
                    ppp = int(parts[2])
                    seq = sub_seqs.get(parent, [])
                    if seq:
                        last_val: int = seq[-1]
                        if ppp - last_val > 1:
                            skip = ppp - last_val - 1
                            issues.append(Issue("D1", fname, 0,
                                                f"段号跳号（{parent}）: "
                                                f"{parent}-{last_val:03d} → {pn}（跳过 {skip} 个）"))
                    seq.append(ppp)
                    sub_seqs[parent] = seq
                except ValueError:
                    pass
            else:
                # standard: NNN-PPP-SSS — SSS continuity within each NNN-PPP
                parent = f"{parts[0]}-{parts[1]}"
                try:
                    sss = int(parts[2])
                    seq = sub_seqs.get(parent, [])
                    if seq:
                        last_val = seq[-1]
                        if sss - last_val > 1:
                            skip = sss - last_val - 1
                            issues.append(Issue("D1", fname, 0,
                                                f"子段跳号（{parent}）: "
                                                f"{parent}-{last_val:03d} → {pn}（跳过 {skip} 个）"))
                    seq.append(sss)
                    sub_seqs[parent] = seq
                except ValueError:
                    pass


# ── Report ──────────────────────────────────────────────────────────────────

def print_report(all_issues: dict[str, Issue], total_files: int, skipped: int):
    by_class = {"A": [], "B": [], "C": [], "D": []}
    for iss in all_issues.values():
        for c in by_class:
            if iss.code.startswith(c):
                by_class[c].append(iss)
                break

    fixable = [iss for iss in all_issues.values() if iss.fixable]

    labels = {
        "A": "行内定义 [NNN-PPP]",
        "B": "块定义 pn=NNN-PPP",
        "C": "不当赋号",
        "D": "编号连续性",
    }

    print(f"=== FIX24 报告（扫描 {total_files} 文件，跳过 {skipped} 非章节文件）===")

    for cls_name in ["A", "B", "C", "D"]:
        cls_issues = by_class[cls_name]
        print(f"\n{cls_name}类: {labels[cls_name]}")
        if not cls_issues:
            print("  （无问题）")
        else:
            by_code: dict[str, list[Issue]] = defaultdict(list)
            for iss in cls_issues:
                by_code[iss.code].append(iss)
            for code in sorted(by_code.keys()):
                items = by_code[code]
                marker = " ✅（可自动修复）" if items[0].fixable else ""
                print(f"  {code}: {len(items)} 处{marker}")
                for iss in items[:5]:
                    print(f"    - {iss}")
                if len(items) > 5:
                    print(f"    ... 还有 {len(items) - 5} 处")

    total = len(all_issues)
    fixable_count = len(fixable)
    print(f"\n总计: {total} 处问题（{fixable_count} 处可自动修复）")
    if fixable_count > 0 and not any(iss.fix for iss in fixable):
        print("提示: 使用 --fix 自动修复 A1/A3/A7/B1/C1/C3 类问题")


# ── Main ────────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="FIX24: PN 定义格式检查")
    parser.add_argument("--dir", required=True, help="章节页面目录")
    parser.add_argument("--fix", action="store_true", help="自动修复机械性问题")
    parser.add_argument("--all", action="store_true", dest="scan_all",
                        help="扫描所有文件（不跳过非章节页面）")
    parser.add_argument("--scheme", choices=['standard', 'volume'], default=None,
                        help="PN 三段语义方案（默认自动检测）")
    args = parser.parse_args()

    pages_dir = Path(args.dir)
    if not pages_dir.is_dir():
        print(f"错误: 目录不存在 {pages_dir}", file=sys.stderr)
        sys.exit(1)

    # 自动检测 PN_SCHEME
    scheme = args.scheme or get_pn_scheme()

    all_issues: dict[str, Issue] = {}
    total_files = 0
    skipped = 0

    for fpath in sorted(iter_pages(pages_dir)):
        if not args.scan_all and not is_chapter_page(fpath):
            skipped += 1
            continue
        total_files += 1
        issues = scan_file(fpath, fix=args.fix, scheme=scheme)
        for iss in issues:
            key = f"{iss.file}:{iss.line}:{iss.code}"
            if key not in all_issues:
                all_issues[key] = iss

    print_report(all_issues, total_files, skipped)

    if all_issues:
        sys.exit(1)


if __name__ == "__main__":
    main()
