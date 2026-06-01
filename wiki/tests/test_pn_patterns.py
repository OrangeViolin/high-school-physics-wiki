"""test_pn_patterns.py — pn_patterns.py 正则回归测试集。

PN 格式规则（3 条）：
  1. PN 有 2 段或 3 段
  2. 第一段：3 位大写字母或数字（GEN、2CO、001、P01）
  3. 第二、三段：3-4 位数字

docstring 约定（每行第一个词）：
  valid   = assert 通过 → 合法 PN 格式
  invalid = assert 不通过 → 非法 PN 格式（不应匹配）
  error   = assert 通过 → lint 检测到错误格式
  ok      = assert 不通过 → lint 不误报（合法格式）
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from pn_patterns import (
    # Primary
    PN_ANCHOR_RE,
    IMAGE_PN_RE,
    PN_CITE_RE,
    RE_PN_FULL,
    RE_PN_HALF,
    RE_BARE_PN,
    VV,
    # Lint
    RE_COMMA_IN_PAREN,
    RE_SPACE_AFTER_PAREN,
    RE_PAREN_SPACE,
    RE_RANGE_IN_PAREN,
    RE_HALFWIDTH_PAREN,
    RE_SHORT_CHAPTER,
    RE_SHORT_PARAGRAPH,
    RE_LONG_PARAGRAPH,
    RE_TABLE_BARE_PN,
    RE_FM_DESCRIPTION_PN,
    RE_BARE_PN_LINE,
    RE_SQUARE_BRACKET_PN,
    RE_BQ_PN_LINE,
    RE_STANDALONE_PN,
    RE_SLASH_IN_PAREN,
    # Internal fragments
    VOL,
    PP,
)


# ============================================================
# Primary patterns — assert(match)  ⇒  valid PN format
#                     assert(not)   ⇒  invalid PN format
# ============================================================

class TestPNAnchorRe:
    """PN_ANCHOR_RE — 段首 [VVV-NNN-PPP] 或 [NNN-PPP]"""

    # ── 2-segment: [NNN-PPP] ──────────────────────────────────

    def test_standard(self):
        """valid: 标准 3-3"""
        m = PN_ANCHOR_RE.match("[003-042] 内容开始")
        assert m
        assert m.group(1) == "003"
        assert m.group(2) == "042"
        assert m.group(3) is None
        assert m.group(4) == "内容开始"

    def test_4digit_paragraph(self):
        """valid: 4 位段落号"""
        m = PN_ANCHOR_RE.match("[003-1042] 长段落号")
        assert m
        assert m.group(2) == "1042"

    def test_pprefix(self):
        """valid: P 前缀章节"""
        m = PN_ANCHOR_RE.match("[P01-001] 序章")
        assert m
        assert m.group(1) == "P01"

    def test_all_digit_first(self):
        """valid: 全数字第一段"""
        m = PN_ANCHOR_RE.match("[123-001] 全数字")
        assert m
        assert m.group(1) == "123"

    def test_mixed_first(self):
        """valid: 字母数字混合第一段"""
        m = PN_ANCHOR_RE.match("[A1B-001] 字母数字混合")
        assert m
        assert m.group(1) == "A1B"

    # ── 3-segment: VVV-NNN-PPP ──────────────────────────────

    def test_volume_letter(self):
        """valid: 字母 VOL 三段"""
        m = PN_ANCHOR_RE.match("[GEN-001-001] 创世记")
        assert m
        assert m.group(1) == "GEN"
        assert m.group(2) == "001"
        assert m.group(3) == "001"
        assert m.group(4) == "创世记"

    def test_volume_digit_start(self):
        """valid: 数字开头 VOL"""
        m = PN_ANCHOR_RE.match("[2CO-001-001] 哥林多后书")
        assert m
        assert m.group(1) == "2CO"
        assert m.group(2) == "001"
        assert m.group(3) == "001"

    def test_volume_alnum(self):
        """valid: 字母数字混合 VOL"""
        m = PN_ANCHOR_RE.match("[1SA-003-016] 撒母耳记上")
        assert m
        assert m.group(1) == "1SA"
        assert m.group(2) == "003"
        assert m.group(3) == "016"

    def test_volume_4digit_chapter(self):
        """valid: 4 位中段"""
        m = PN_ANCHOR_RE.match("[BPL-1965-001] 合伙人信")
        assert m
        assert m.group(1) == "BPL"
        assert m.group(2) == "1965"
        assert m.group(3) == "001"

    def test_volume_4digit_paragraph(self):
        """valid: 4 位末段"""
        m = PN_ANCHOR_RE.match("[GEN-001-1234] 4 位段号")
        assert m
        assert m.group(3) == "1234"

    def test_triple_all_digit(self):
        """valid: 全数字三段"""
        m = PN_ANCHOR_RE.match("[123-456-789] 全数字三段")
        assert m
        assert m.group(1) == "123"
        assert m.group(2) == "456"
        assert m.group(3) == "789"

    # ── Negative ────────────────────────────────────────────

    def test_no_bracket(self):
        """invalid: 无方括号"""
        assert not PN_ANCHOR_RE.match("003-042 无括号")

    def test_not_at_start(self):
        """invalid: 段首空格"""
        assert not PN_ANCHOR_RE.match("  [003-042] 空格开头")

    def test_first_too_short(self):
        """invalid: 第一段 2 位"""
        assert not PN_ANCHOR_RE.match("[03-042] 第一段太短")

    def test_first_too_long(self):
        """invalid: 第一段 4 位"""
        assert not PN_ANCHOR_RE.match("[1234-042] 第一段太长")

    # ── 3-segment VOL width is 1–4 (RFC-memex-0039) ─────────
    # Original spec required exactly 3 chars; relaxed for multi-volume wikis
    # using short codes (1/2/V1) or 4-char codes (BPLI/2024).

    def test_vol_one_char(self):
        """valid: VVV 1 字符（如双卷小说卷号 1/2）"""
        m = PN_ANCHOR_RE.match("[1-001-001] 卷一第 1 章第 1 段")
        assert m
        assert m.group(1) == "1"
        assert m.group(2) == "001"
        assert m.group(3) == "001"

    def test_vol_two_char(self):
        """valid: VVV 2 字符（如 BH 简写）"""
        m = PN_ANCHOR_RE.match("[BH-001-001] 2 字符卷号")
        assert m
        assert m.group(1) == "BH"

    def test_vol_four_char(self):
        """valid: VVV 4 字符（如 BPLI/2024 风格卷号）"""
        m = PN_ANCHOR_RE.match("[BPLI-001-001] 4 字符卷号")
        assert m
        assert m.group(1) == "BPLI"

    def test_vol_four_digit(self):
        """valid: VVV 4 位数字（如 2024 年份卷号）"""
        m = PN_ANCHOR_RE.match("[2024-001-001] 4 位数字卷号")
        assert m
        assert m.group(1) == "2024"

    def test_vol_five_char_rejected(self):
        """invalid: VVV 5 字符超上限"""
        assert not PN_ANCHOR_RE.match("[ABCDE-001-001] 5 字符卷号超上限")

    def test_paragraph_too_short(self):
        """invalid: 段号 2 位"""
        assert not PN_ANCHOR_RE.match("[003-42] 段号太短")

    def test_paragraph_too_long(self):
        """invalid: 段号 5 位"""
        assert not PN_ANCHOR_RE.match("[003-12345] 段号太长")

    def test_third_too_short(self):
        """invalid: 第三段 2 位"""
        assert not PN_ANCHOR_RE.match("[GEN-001-01] 第三段太短")

    def test_third_too_long(self):
        """invalid: 第三段 5 位"""
        assert not PN_ANCHOR_RE.match("[2CO-001-12345] 第三段太长")


class TestImagePnRe:
    """IMAGE_PN_RE — ::: image pn=NNN-PPP"""

    def test_standard(self):
        """valid: 标准格式"""
        m = IMAGE_PN_RE.match("::: image pn=003-042")
        assert m
        assert m.group(1) == "003"
        assert m.group(2) == "042"

    def test_4digit_paragraph(self):
        """valid: 4 位段落号"""
        m = IMAGE_PN_RE.match("::: image pn=003-1042")
        assert m
        assert m.group(2) == "1042"

    def test_extra_content(self):
        """valid: 后跟额外内容"""
        m = IMAGE_PN_RE.match("::: image pn=003-042  caption text")
        assert m
        assert m.group(1) == "003"

    def test_volume_prefix(self):
        """valid: VOL-prefix"""
        m = IMAGE_PN_RE.match("::: image pn=GEN-001-001")
        assert m
        assert m.group(1) == "GEN"
        assert m.group(2) == "001"

    def test_missing_pn(self):
        """invalid: 缺 pn="""
        assert not IMAGE_PN_RE.match("::: image caption only")

    def test_first_too_short(self):
        """invalid: 第一段 2 位"""
        assert not IMAGE_PN_RE.match("::: image pn=03-042")

    def test_first_too_long(self):
        """invalid: 第一段 5 位"""
        assert not IMAGE_PN_RE.match("::: image pn=1003-042")

    def test_paragraph_too_short(self):
        """invalid: 段号 2 位"""
        assert not IMAGE_PN_RE.match("::: image pn=003-42")


class TestPnCiteRe:
    """PN_CITE_RE — （NNN-PPP）引注"""

    def test_standard(self):
        """valid: 标准引注"""
        m = PN_CITE_RE.search("正文内容（003-042）更多内容")
        assert m
        assert m.group(1) == "003"
        assert m.group(2) == "042"
        assert m.group(3) is None

    def test_4digit_paragraph(self):
        """valid: 4 位段落号"""
        m = PN_CITE_RE.search("（003-1042）")
        assert m
        assert m.group(2) == "1042"

    def test_volume_citation(self):
        """valid: VOL-prefix 引注"""
        m = PN_CITE_RE.search("前文（GEN-001-001）更多内容")
        assert m
        assert m.group(1) == "GEN"
        assert m.group(2) == "001"
        assert m.group(3) == "001"

    def test_volume_digit_start(self):
        """valid: 数字开头 VOL 引注"""
        m = PN_CITE_RE.search("（2CO-001-001）")
        assert m
        assert m.group(1) == "2CO"
        assert m.group(2) == "001"
        assert m.group(3) == "001"

    def test_pprefix(self):
        """valid: P 前缀"""
        m = PN_CITE_RE.search("（P01-002）")
        assert m
        assert m.group(1) == "P01"
        assert m.group(2) == "002"

    def test_no_match_empty(self):
        """invalid: 无括号文本"""
        assert not PN_CITE_RE.search("无引注的文本")

    def test_halfwidth_no_match(self):
        """invalid: 半角括号（非全角）"""
        assert not PN_CITE_RE.search("(003-042)")

    def test_first_too_short(self):
        """invalid: 第一段 2 位"""
        assert not PN_CITE_RE.search("（03-042）")

    def test_first_too_long(self):
        """invalid: 第一段 4 位"""
        assert not PN_CITE_RE.search("（1234-042）")

    def test_paragraph_too_short(self):
        """invalid: 段号 2 位"""
        assert not PN_CITE_RE.search("（003-42）")


class TestRePnFull:
    """RE_PN_FULL — 纯计数用（全角括号）"""

    def test_count_matches(self):
        """valid: 连续 3 个全角 PN"""
        text = "（001-001）（001-002）（001-003）"
        assert len(RE_PN_FULL.findall(text)) == 3

    def test_with_text(self):
        """valid: 文本中穿插"""
        text = "前文（001-005）中段（002-010）后文"
        assert len(RE_PN_FULL.findall(text)) == 2

    def test_volume(self):
        """valid: VOL-prefix"""
        text = "（GEN-001-001）和（GEN-001-002）"
        assert len(RE_PN_FULL.findall(text)) == 2


class TestRePnHalf:
    """RE_PN_HALF — 英文半角括号 (NNN-PPP)"""

    def test_standard(self):
        """valid: 标准"""
        assert RE_PN_HALF.search("(003-042)")

    def test_volume(self):
        """valid: VOL 三段"""
        assert RE_PN_HALF.search("(GEN-001-001)")

    def test_fullwidth_no_match(self):
        """invalid: 全角括号不被半角模式匹配"""
        assert not RE_PN_HALF.search("（003-042）")


class TestReBarePn:
    """RE_BARE_PN — 裸 PN 整串"""

    def test_standard(self):
        """valid: 3-3"""
        assert RE_BARE_PN.match("003-042")

    def test_4digit_paragraph(self):
        """valid: 4 位段号"""
        assert RE_BARE_PN.match("003-1042")

    def test_all_digit_3seg(self):
        """valid: 全数字三段"""
        assert RE_BARE_PN.match("123-456-789")

    def test_volume_letter(self):
        """valid: 字母 VOL 三段"""
        assert RE_BARE_PN.match("GEN-001-001")

    def test_volume_digit_start(self):
        """valid: 数字开头 VOL 三段"""
        assert RE_BARE_PN.match("2CO-001-001")

    def test_pprefix(self):
        """valid: P 前缀"""
        assert RE_BARE_PN.match("P01-002")

    def test_extra_text_no_match(self):
        """invalid: 后跟文本"""
        assert not RE_BARE_PN.match("003-042 extra")

    def test_first_too_short(self):
        """invalid: 第一段 2 位"""
        assert not RE_BARE_PN.match("03-042")

    def test_first_too_long(self):
        """invalid: 第一段 5 位"""
        assert not RE_BARE_PN.match("1003-042")

    # ── 3-segment VOL width is 1–4 (RFC-memex-0039) ─────────

    def test_two_char_vol_3seg(self):
        """valid: 2 字符 VVV 在三段 PN 中合法"""
        assert RE_BARE_PN.match("BH-1977-001")

    def test_one_char_vol_3seg(self):
        """valid: 1 字符 VVV 在三段 PN 中合法"""
        assert RE_BARE_PN.match("3-032-001")

    def test_four_char_vol_3seg(self):
        """valid: 4 字符 VVV"""
        assert RE_BARE_PN.match("BPLI-1977-001")
        assert RE_BARE_PN.match("2024-001-001")

    def test_five_char_vol_3seg_rejected(self):
        """invalid: 5 字符 VVV 超上限"""
        assert not RE_BARE_PN.match("ABCDE-001-001")

    def test_two_char_first_2seg_rejected(self):
        """invalid: 2 字符第一段在两段 PN 中（NNN 必须 3 字符）"""
        assert not RE_BARE_PN.match("BH-001")
        assert not RE_BARE_PN.match("03-042")

    def test_five_char_first(self):
        """invalid: 5 字符第一段"""
        assert not RE_BARE_PN.match("ABCDE-001")

    def test_empty(self):
        """invalid: 空串"""
        assert not RE_BARE_PN.match("")


# ============================================================
# Lint patterns — assert(match)  ⇒  error detected
#                   assert(not)   ⇒  no false positive (ok)
# ============================================================

class TestReCommaInParen:
    """RE_COMMA_IN_PAREN — （001-038，003-001）"""

    def test_chinese_comma(self):
        """error: 中文逗号合并两个 PN"""
        assert RE_COMMA_IN_PAREN.search("（001-038，003-001）")

    def test_halfwidth_comma(self):
        """error: 英文逗号合并两个 PN"""
        assert RE_COMMA_IN_PAREN.search("（001-038,003-001）")

    def test_single_pn_no_match(self):
        """ok: 单 PN 不误报"""
        assert not RE_COMMA_IN_PAREN.search("（001-038）")

    def test_separate_parens_no_match(self):
        """ok: 分开括号不误报"""
        assert not RE_COMMA_IN_PAREN.search("（001-038）（003-001）")


class TestReHalfwidthParen:
    """RE_HALFWIDTH_PAREN — (NNN-PPP), CJK-only lint (English wikis use half-width as correct form)."""

    def test_standard(self):
        """error: 半角括号"""
        assert RE_HALFWIDTH_PAREN.search("(003-042)")

    def test_in_text(self):
        """error: 正文中半角括号"""
        assert RE_HALFWIDTH_PAREN.search("文本(003-042)文本")

    def test_fullwidth_no_match(self):
        """ok: 全角括号不误报"""
        assert not RE_HALFWIDTH_PAREN.search("（003-042）")


class TestReShortChapter:
    """RE_SHORT_CHAPTER — （03-042）"""

    def test_2digit(self):
        """error: 章节 2 位"""
        assert RE_SHORT_CHAPTER.search("（03-042）")

    def test_1digit(self):
        """error: 章节 1 位"""
        assert RE_SHORT_CHAPTER.search("（3-042）")

    def test_3digit_no_match(self):
        """ok: 3 位不误报"""
        assert not RE_SHORT_CHAPTER.search("（003-042）")


class TestReShortParagraph:
    """RE_SHORT_PARAGRAPH — （003-42）"""

    def test_2digit(self):
        """error: 段号 2 位"""
        assert RE_SHORT_PARAGRAPH.search("（003-42）")

    def test_1digit(self):
        """error: 段号 1 位"""
        assert RE_SHORT_PARAGRAPH.search("（003-4）")

    def test_3digit_no_match(self):
        """ok: 3 位不误报"""
        assert not RE_SHORT_PARAGRAPH.search("（003-042）")


class TestReLongParagraph:
    """RE_LONG_PARAGRAPH — （003-12345）"""

    def test_5digit(self):
        """error: 段号 5 位"""
        assert RE_LONG_PARAGRAPH.search("（003-12345）")

    def test_6digit(self):
        """error: 段号 6 位"""
        assert RE_LONG_PARAGRAPH.search("（003-123456）")

    def test_4digit_no_match(self):
        """ok: 4 位不误报（合法）"""
        assert not RE_LONG_PARAGRAPH.search("（003-0420）")


class TestReRangeInParen:
    """RE_RANGE_IN_PAREN — （003-042至004-001）"""

    def test_standard(self):
        """error: 括号内范围词"至" """
        assert RE_RANGE_IN_PAREN.search("（003-042至004-001）")

    def test_single_no_match(self):
        """ok: 单 PN 不误报"""
        assert not RE_RANGE_IN_PAREN.search("（003-042）")


class TestReSpaceAfterParen:
    """RE_SPACE_AFTER_PAREN — （ 003-042）"""

    def test_leading_space(self):
        """error: 括号内前导空格"""
        assert RE_SPACE_AFTER_PAREN.search("（ 003-042）")

    def test_no_space_no_match(self):
        """ok: 无空格不误报"""
        assert not RE_SPACE_AFTER_PAREN.search("（003-042）")


class TestReParenSpace:
    """RE_PAREN_SPACE — （003-042）（ 003-043）尾随括号前导"""

    def test_standard(self):
        """error: 接连括号间有空格"""
        assert RE_PAREN_SPACE.search("（003-042）（ 003-043）")

    def test_no_space_no_match(self):
        """ok: 无空格不误报"""
        assert not RE_PAREN_SPACE.search("（003-042）（003-043）")


class TestReTableBarePn:
    """RE_TABLE_BARE_PN — | 001-054 |"""

    def test_standard(self):
        """error: 表格裸 PN"""
        assert RE_TABLE_BARE_PN.search("| 001-054 |")

    def test_with_text(self):
        """error: 后跟内容仍为裸 PN"""
        assert RE_TABLE_BARE_PN.search("| 001-054 | 内容")

    def test_parens_no_match(self):
        """ok: 带括号不误报"""
        assert not RE_TABLE_BARE_PN.search("| （001-054） |")


class TestReFmDescriptionPn:
    """RE_FM_DESCRIPTION_PN — description: 含（NNN-PPP）"""

    def test_standard(self):
        """error: frontmatter 含 PN"""
        assert RE_FM_DESCRIPTION_PN.search("description: 详见（003-042）")

    def test_vol_citation(self):
        """error: VOL 引注在 frontmatter"""
        assert RE_FM_DESCRIPTION_PN.search("description: 参考（GEN-001-001）")

    def test_no_pn_no_match(self):
        """ok: 无 PN 不误报"""
        assert not RE_FM_DESCRIPTION_PN.search("description: 概述文本")


class TestReBarePnLine:
    """RE_BARE_PN_LINE — 裸 PN 独占一行"""

    def test_standard(self):
        """error: 裸 PN 行"""
        assert RE_BARE_PN_LINE.search("003-042\n")

    def test_trailing_spaces(self):
        """error: 尾随空格仍为裸 PN"""
        assert RE_BARE_PN_LINE.search("003-042  \n")

    def test_vol_line(self):
        """error: VOL 三段裸 PN 行"""
        assert RE_BARE_PN_LINE.search("GEN-001-001\n")

    def test_with_parens_no_match(self):
        """ok: 带括号不误报"""
        assert not RE_BARE_PN_LINE.search("（003-042）")


class TestReSquareBracketPn:
    """RE_SQUARE_BRACKET_PN — [003-042] 在非章节页"""

    def test_standard(self):
        """error: 方括号 PN 在正文"""
        assert RE_SQUARE_BRACKET_PN.search("见[003-042]")

    def test_at_start_matches(self):
        """error: 段首方括号也被检测"""
        assert RE_SQUARE_BRACKET_PN.search("[003-042] 内容")

    def test_vol(self):
        """error: VOL 方括号"""
        assert RE_SQUARE_BRACKET_PN.search("见[GEN-001-001]")

    def test_double_bracket_no_match(self):
        """ok: 双括号不误报"""
        assert not RE_SQUARE_BRACKET_PN.search("[[003-042]]")


class TestReBqPnLine:
    """RE_BQ_PN_LINE — blockquote 纯 PN 行"""

    def test_single(self):
        """error: 引文块中纯 PN 行"""
        assert RE_BQ_PN_LINE.search("> （003-042）")

    def test_multiple(self):
        """error: 多 PN 纯行"""
        assert RE_BQ_PN_LINE.search("> （003-042）（003-043）")

    def test_with_text_no_match(self):
        """ok: 含文本不误报"""
        assert not RE_BQ_PN_LINE.search("> 这里（003-042）有一句")


class TestReStandalonePn:
    """RE_STANDALONE_PN — 行外纯 PN 行"""

    def test_single(self):
        """error: 单 PN 行"""
        assert RE_STANDALONE_PN.search("（003-042）")

    def test_multiple(self):
        """error: 多 PN 行"""
        assert RE_STANDALONE_PN.search("（003-042）（003-043）")

    def test_with_text_no_match(self):
        """ok: 含文本不误报"""
        assert not RE_STANDALONE_PN.search("前文（003-042）后文")


class TestReSlashInParen:
    """RE_SLASH_IN_PAREN — （001-038/002-001）或 顿号"""

    def test_slash(self):
        """error: 斜杠合并两个 PN"""
        assert RE_SLASH_IN_PAREN.search("（001-038/002-001）")

    def test_dunhao(self):
        """error: 顿号合并两个 PN"""
        assert RE_SLASH_IN_PAREN.search("（001-038、002-001）")

    def test_slash_partial(self):
        """error: 斜杠后短号省略"""
        assert RE_SLASH_IN_PAREN.search("（001-038/002）")

    def test_single_no_match(self):
        """ok: 单 PN 不误报"""
        assert not RE_SLASH_IN_PAREN.search("（001-038）")


# ============================================================
# Real-world error examples — all are errors from wiki scans
# ============================================================

class TestRealWorldErrors:
    """Actual PN errors found across wikis during PN lint sweeps."""

    # ── A: comma-separated PNs in one paren pair ──────────────

    def test_comma_sep_halfwidth(self):
        """error: ai-history/tongjian 半角逗号合并（005-002, 005-003）"""
        assert RE_COMMA_IN_PAREN.search("（005-002, 005-003）")

    def test_comma_sep_fullwidth(self):
        """error: tongjian/shiji-kb 全角逗号合并（007-036，007-062）"""
        assert RE_COMMA_IN_PAREN.search("（007-036，007-062）")

    def test_triple_comma_sep(self):
        """error: tongjian 三重逗号（008-040，008-051，008-052，008-053）"""
        assert RE_COMMA_IN_PAREN.search("（008-040，008-051，008-052，008-053）")

    # ── G: slash-separated PNs ────────────────────────────────

    def test_slash_short_ref(self):
        """error: tongjian 斜杠短省略（025-045/046）"""
        assert RE_SLASH_IN_PAREN.search("（025-045/046）")

    def test_slash_triple(self):
        """error: tongjian 三重斜线（016-060/073/087）"""
        assert RE_SLASH_IN_PAREN.search("（016-060/073/087）")

    def test_slash_cross_volume(self):
        """error: tongjian 跨卷斜线（028-031/029-012）"""
        assert RE_SLASH_IN_PAREN.search("（028-031/029-012）")

    def test_slash_full_form(self):
        """error: tongjian 全形式斜线（100-063/100-066）"""
        assert RE_SLASH_IN_PAREN.search("（100-063/100-066）")

    # ── F: digit length errors ────────────────────────────────

    def test_chapter_2digit(self):
        """error: tongjian 章节 2 位（25-220）"""
        assert RE_SHORT_CHAPTER.search("（25-220）")
        assert RE_SHORT_CHAPTER.search("（46-055）")

    def test_chapter_1digit(self):
        """error: shiji-kb 章节 1 位（3-001）"""
        assert RE_SHORT_CHAPTER.search("（3-001）")

    def test_paragraph_2digit(self):
        """error: shiji-kb 段号 2 位（001-23）"""
        assert RE_SHORT_PARAGRAPH.search("（001-23）")

    def test_paragraph_1digit(self):
        """error: shiji-kb 段号 1 位（001-4）"""
        assert RE_SHORT_PARAGRAPH.search("（001-4）")

    # ── H: bare PN in table ───────────────────────────────────

    def test_table_bare(self):
        """error: ai-history 表格裸 PN | 001-032 |"""
        assert RE_TABLE_BARE_PN.search("| 001-032 |")

    # ── I: frontmatter PN ─────────────────────────────────────

    def test_fm_pn(self):
        """error: ai-history frontmatter 含 PN"""
        assert RE_FM_DESCRIPTION_PN.search("description: 详见（005-002）")

    # ── E: half-width parens (CJK-only) ───────────────────────

    def test_halfwidth_paren_real(self):
        """error: ai-history 半角括号 (015-039) / (009-010)"""
        assert RE_HALFWIDTH_PAREN.search("(015-039)")
        assert RE_HALFWIDTH_PAREN.search("(009-010)")

    # ── K: square bracket in non-chapter pages ────────────────

    def test_square_bracket_nonchapter(self):
        """error: ggs 非章节页方括号 PN [003-042]"""
        assert RE_SQUARE_BRACKET_PN.search("见[003-042]")

    # ── C: blockquote PN on same line ─────────────────────────

    def test_bq_same_line(self):
        """ok: 引文与 PN 同行不应视为纯 PN 行；error: 单独占行应匹配"""
        assert not RE_BQ_PN_LINE.search("> 引文（006-001）")
        assert RE_BQ_PN_LINE.search("> （006-001）")

    # ── J: bare PN line ───────────────────────────────────────

    def test_bare_line_real(self):
        """error: 裸 PN 行 003-042；ok: 带括号不误报"""
        assert RE_BARE_PN_LINE.search("003-042\n")
        assert not RE_BARE_PN_LINE.search("（003-042）")


# ============================================================
# Fragments (VOL, PP)
# ============================================================

class TestFragments:

    def test_vol_exactly_3(self):
        """valid: VOL 恰好 3 位"""
        import re
        assert re.fullmatch(VOL, "GEN")
        assert re.fullmatch(VOL, "2CO")
        assert re.fullmatch(VOL, "1SA")
        assert re.fullmatch(VOL, "P01")
        assert re.fullmatch(VOL, "001")
        assert re.fullmatch(VOL, "ABC")

    def test_vol_reject_short(self):
        """invalid: VOL（2 段 PN 首段）不足 3 位"""
        import re
        assert not re.fullmatch(VOL, "BH")
        assert not re.fullmatch(VOL, "A")
        assert not re.fullmatch(VOL, "3")
        assert not re.fullmatch(VOL, "03")

    def test_vv_accepts_1_to_4(self):
        """valid: VV（3 段 PN 卷号）1–4 字符 (RFC-memex-0039)"""
        import re
        for s in ("1", "V1", "BH", "GEN", "2CO", "BPLI", "2024"):
            assert re.fullmatch(VV, s), f"VV 应接受 {s!r}"

    def test_vv_reject_long(self):
        """invalid: VV 超过 4 字符"""
        import re
        assert not re.fullmatch(VV, "ABCDE")
        assert not re.fullmatch(VV, "12345")

    def test_vv_reject_empty(self):
        """invalid: VV 空串"""
        import re
        assert not re.fullmatch(VV, "")

    def test_vol_reject_long(self):
        """invalid: VOL 超过 3 位"""
        import re
        assert not re.fullmatch(VOL, "ABCD")
        assert not re.fullmatch(VOL, "ABCDE")

    def test_vol_reject_empty(self):
        """invalid: 空串"""
        import re
        assert not re.fullmatch(VOL, "")

    def test_pp_matches(self):
        """valid: PP 3-4 位"""
        import re
        assert re.fullmatch(PP, "003")
        assert re.fullmatch(PP, "1003")
        assert not re.fullmatch(PP, "03")
        assert not re.fullmatch(PP, "10003")
        assert not re.fullmatch(PP, "")

    def test_pp_range(self):
        """"""
        import re
        for length in (3, 4):
            assert re.fullmatch(PP, "1" * length), f"valid: {length} 位"
        for length in (0, 1, 2, 5):
            assert not re.fullmatch(PP, "1" * length), f"invalid: {length} 位"
