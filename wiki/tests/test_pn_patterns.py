"""test_pn_patterns.py — pn_patterns.py 正则回归测试集。

覆盖所有导出模式的正向匹配、反向拒匹和边界条件。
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
    RE_BARE_PN,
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
    CH,
    VOL,
    PP,
    SS,
)


# ============================================================
# Primary patterns
# ============================================================

class TestPNAnchorRe:
    """PN_ANCHOR_RE — 段首 [NNN-PPP] 或 [NNN-PPP-SSS]"""

    def test_standard(self):
        m = PN_ANCHOR_RE.match("[003-042] 内容开始")
        assert m, "标准 3-3 应匹配"
        assert m.group(1) == "003"
        assert m.group(2) == "042"
        assert m.group(3) is None
        assert m.group(4) == "内容开始"

    def test_with_subsegment(self):
        m = PN_ANCHOR_RE.match("[003-042-001] 子段落")
        assert m, "带 -SSS 应匹配"
        assert m.group(1) == "003"
        assert m.group(2) == "042"
        assert m.group(3) == "001"
        assert m.group(4) == "子段落"

    def test_4digit_chapter(self):
        m = PN_ANCHOR_RE.match("[1003-042] 长章节号")
        assert m, "4 位章节号应匹配"
        assert m.group(1) == "1003"

    def test_4digit_paragraph(self):
        m = PN_ANCHOR_RE.match("[003-1042] 长段落号")
        assert m, "4 位段落号应匹配"
        assert m.group(2) == "1042"

    def test_pprefix(self):
        m = PN_ANCHOR_RE.match("[P01-001] 序章")
        assert m, "P 前缀章节应匹配"
        assert m.group(1) == "P01"

    def test_no_bracket(self):
        assert not PN_ANCHOR_RE.match("003-042 无括号"), "无方括号不应匹配"

    def test_not_at_start(self):
        assert not PN_ANCHOR_RE.match("  [003-042] 空格开头"), "段首空格不应匹配"

    def test_chapter_too_short(self):
        assert not PN_ANCHOR_RE.match("[03-042] 章节号太短"), "2 位章节号不应匹配"

    def test_paragraph_too_short(self):
        assert not PN_ANCHOR_RE.match("[003-42] 段号太短"), "2 位段号不应匹配"

    # ── VOL prefix tests ────────────────────────────────────────

    def test_volume_prefix(self):
        m = PN_ANCHOR_RE.match("[BH-1977-001] 伯克希尔 1977")
        assert m, "VOL-prefix 应匹配"
        assert m.group(1) == "BH"
        assert m.group(2) == "1977"
        assert m.group(3) == "001"
        assert m.group(4) == "伯克希尔 1977"

    def test_volume_no_subsegment(self):
        m = PN_ANCHOR_RE.match("[MT-004-001] 年会记录")
        assert m, "VOL 无子段应匹配"
        assert m.group(1) == "MT"
        assert m.group(2) == "004"
        assert m.group(3) == "001"

    def test_single_digit_volume(self):
        m = PN_ANCHOR_RE.match("[3-032-102] 三体第三部")
        assert m, "1 位数字 VOL 应匹配"
        assert m.group(1) == "3"
        assert m.group(2) == "032"
        assert m.group(3) == "102"

    def test_volume_long_prefix(self):
        m = PN_ANCHOR_RE.match("[BPL-1965-001] 合伙人信")
        assert m, "3 字母 VOL 应匹配"
        assert m.group(1) == "BPL"


class TestImagePnRe:
    """IMAGE_PN_RE — ::: image pn=NNN-PPP"""

    def test_standard(self):
        m = IMAGE_PN_RE.match("::: image pn=003-042")
        assert m, "标准格式应匹配"
        assert m.group(1) == "003"
        assert m.group(2) == "042"

    def test_4digit(self):
        m = IMAGE_PN_RE.match("::: image pn=1003-042")
        assert m, "4 位章节号应匹配"
        assert m.group(1) == "1003"

    def test_extra_content(self):
        m = IMAGE_PN_RE.match("::: image pn=003-042  caption text")
        assert m, "后跟额外内容应匹配"
        assert m.group(1) == "003"

    def test_missing_pn(self):
        assert not IMAGE_PN_RE.match("::: image caption only"), "缺 pn= 不应匹配"

    def test_wrong_format(self):
        assert not IMAGE_PN_RE.match("::: image pn=03-042"), "章节号太短不应匹配"

    # ── VOL prefix tests ────────────────────────────────────────

    def test_volume_prefix(self):
        m = IMAGE_PN_RE.match("::: image pn=BH-1977-001")
        assert m, "VOL-prefix 图片 PN 应匹配"
        assert m.group(1) == "BH"
        assert m.group(2) == "1977"

    def test_volume_long_prefix(self):
        m = IMAGE_PN_RE.match("::: image pn=BPL-1965-001")
        assert m, "长 VOL 应匹配"
        assert m.group(1) == "BPL"


class TestPnCiteRe:
    """PN_CITE_RE — （NNN-PPP）引注"""

    def test_standard(self):
        m = PN_CITE_RE.search("正文内容（003-042）更多内容")
        assert m, "标准引注应匹配"
        assert m.group(1) == "003"
        assert m.group(2) == "042"

    def test_4digit_chapter(self):
        m = PN_CITE_RE.search("（1003-042）")
        assert m, "4 位章节号应匹配"
        assert m.group(1) == "1003"

    def test_4digit_paragraph(self):
        m = PN_CITE_RE.search("（003-1042）")
        assert m, "4 位段落号应匹配"
        assert m.group(2) == "1042"

    def test_no_match_empty(self):
        assert not PN_CITE_RE.search("无引注的文本"), "无括号不应匹配"

    def test_halfwidth_no_match(self):
        assert not PN_CITE_RE.search("(003-042)"), "半角括号不应匹配"

    # ── VOL prefix tests ────────────────────────────────────────

    def test_volume_citation(self):
        m = PN_CITE_RE.search("前文（BH-1977-001）更多内容")
        assert m, "VOL-prefix 引注应匹配"
        assert m.group(1) == "BH"
        assert m.group(2) == "1977"


class TestRePnFull:
    """RE_PN_FULL — 纯计数用（无捕获组）"""

    def test_count_matches(self):
        text = "（001-001）（001-002）（001-003）"
        assert len(RE_PN_FULL.findall(text)) == 3

    def test_with_text(self):
        text = "前文（001-005）中段（002-010）后文"
        assert len(RE_PN_FULL.findall(text)) == 2

    def test_volume(self):
        text = "（BH-1977-001）和（BH-1977-002）"
        assert len(RE_PN_FULL.findall(text)) == 2, "VOL-prefix 引注应被计数"


class TestReBarePn:
    """RE_BARE_PN — 裸 PN 整串（支持 VOL 前缀后放宽为 1-4 位字母数字）"""

    def test_standard(self):
        assert RE_BARE_PN.match("003-042"), "3-3 应匹配"

    def test_with_subsegment(self):
        assert RE_BARE_PN.match("003-042-001"), "带 SSS 应匹配"

    def test_4digit(self):
        assert RE_BARE_PN.match("1003-042"), "4-3 应匹配"

    def test_extra_text_no_match(self):
        assert not RE_BARE_PN.match("003-042 extra"), "后跟文本不应匹配"

    def test_short_chapter_no_longer_rejected(self):
        """RE_BARE_PN 支持 VOL 格式（[A-Z0-9]{1,4}），2 位数字也被接受"""
        assert RE_BARE_PN.match("03-042"), "放宽后 2 位数字应匹配"

    def test_volume_prefix(self):
        assert RE_BARE_PN.match("BH-1977-001"), "VOL-prefix 3 段应匹配"

    def test_volume_no_subsegment(self):
        assert RE_BARE_PN.match("MT-004-001"), "VOL-prefix 无子段应匹配"

    def test_short_volume(self):
        assert RE_BARE_PN.match("3-032-001"), "1 位数字 VOL 应匹配"


# ============================================================
# Lint patterns — each should match bad forms and reject good forms
# ============================================================

class TestReCommaInParen:
    """RE_COMMA_IN_PAREN — （001-038，003-001）"""

    def test_chinese_comma(self):
        assert RE_COMMA_IN_PAREN.search("（001-038，003-001）"), "中文逗号合并应匹配"

    def test_halfwidth_comma(self):
        assert RE_COMMA_IN_PAREN.search("（001-038,003-001）"), "英文逗号合并应匹配"

    def test_single_pn_no_match(self):
        assert not RE_COMMA_IN_PAREN.search("（001-038）"), "单 PN 不应匹配"

    def test_separate_parens_no_match(self):
        assert not RE_COMMA_IN_PAREN.search("（001-038）（003-001）"), "分开括号不应匹配"


class TestReHalfwidthParen:
    """RE_HALFWIDTH_PAREN — (NNN-PPP)"""

    def test_standard(self):
        assert RE_HALFWIDTH_PAREN.search("(003-042)"), "半角括号应匹配"

    def test_in_text(self):
        assert RE_HALFWIDTH_PAREN.search("文本(003-042)文本"), "正文中半角应匹配"

    def test_fullwidth_no_match(self):
        assert not RE_HALFWIDTH_PAREN.search("（003-042）"), "全角括号不应匹配"


class TestReShortChapter:
    """RE_SHORT_CHAPTER — （03-042）"""

    def test_2digit(self):
        assert RE_SHORT_CHAPTER.search("（03-042）"), "2 位章节应匹配"

    def test_1digit(self):
        assert RE_SHORT_CHAPTER.search("（3-042）"), "1 位章节应匹配"

    def test_3digit_no_match(self):
        assert not RE_SHORT_CHAPTER.search("（003-042）"), "3 位不应匹配"


class TestReShortParagraph:
    """RE_SHORT_PARAGRAPH — （003-42）"""

    def test_2digit(self):
        assert RE_SHORT_PARAGRAPH.search("（003-42）"), "2 位段号应匹配"

    def test_1digit(self):
        assert RE_SHORT_PARAGRAPH.search("（003-4）"), "1 位段号应匹配"

    def test_3digit_no_match(self):
        assert not RE_SHORT_PARAGRAPH.search("（003-042）"), "3 位不应匹配"


class TestReLongParagraph:
    """RE_LONG_PARAGRAPH — （003-12345）"""

    def test_5digit(self):
        assert RE_LONG_PARAGRAPH.search("（003-12345）"), "5 位段号应匹配"

    def test_6digit(self):
        assert RE_LONG_PARAGRAPH.search("（003-123456）"), "6 位段号应匹配"

    def test_4digit_no_match(self):
        assert not RE_LONG_PARAGRAPH.search("（003-0420）"), "4 位不应匹配（合法）"


class TestReRangeInParen:
    """RE_RANGE_IN_PAREN — （003-042至004-001）"""

    def test_standard(self):
        assert RE_RANGE_IN_PAREN.search("（003-042至004-001）"), "括号内范围应匹配"

    def test_single_no_match(self):
        assert not RE_RANGE_IN_PAREN.search("（003-042）"), "单 PN 不应匹配"


class TestReSpaceAfterParen:
    """RE_SPACE_AFTER_PAREN — （ 003-042）"""

    def test_leading_space(self):
        assert RE_SPACE_AFTER_PAREN.search("（ 003-042）"), "括号内前导空格应匹配"

    def test_no_space_no_match(self):
        assert not RE_SPACE_AFTER_PAREN.search("（003-042）"), "无空格不应匹配"


class TestReParenSpace:
    """RE_PAREN_SPACE — （003-042）（ 003-043）尾随括号前导"""

    def test_standard(self):
        assert RE_PAREN_SPACE.search("（003-042）（ 003-043）"), "接连括号有空格应匹配"

    def test_no_space_no_match(self):
        assert not RE_PAREN_SPACE.search("（003-042）（003-043）"), "无空格不应匹配"


class TestReTableBarePn:
    """RE_TABLE_BARE_PN — | 001-054 |"""

    def test_standard(self):
        assert RE_TABLE_BARE_PN.search("| 001-054 |"), "表格裸 PN 应匹配"

    def test_with_text(self):
        assert RE_TABLE_BARE_PN.search("| 001-054 | 内容"), "后跟内容的表格行应匹配"

    def test_parens_no_match(self):
        assert not RE_TABLE_BARE_PN.search("| （001-054） |"), "带括号不应匹配"


class TestReFmDescriptionPn:
    """RE_FM_DESCRIPTION_PN — description: 含（NNN-PPP）"""

    def test_standard(self):
        assert RE_FM_DESCRIPTION_PN.search("description: 详见（003-042）"), "frontmatter 含 PN 应匹配"

    def test_no_pn_no_match(self):
        assert not RE_FM_DESCRIPTION_PN.search("description: 概述文本"), "无 PN 不应匹配"


class TestReBarePnLine:
    """RE_BARE_PN_LINE — 裸 PN 独占一行"""

    def test_standard(self):
        assert RE_BARE_PN_LINE.search("003-042\n"), "裸 PN 行应匹配"

    def test_trailing_spaces(self):
        assert RE_BARE_PN_LINE.search("003-042  \n"), "尾随空格仍应匹配"

    def test_with_parens_no_match(self):
        assert not RE_BARE_PN_LINE.search("（003-042）"), "带括号不应匹配"


class TestReSquareBracketPn:
    """RE_SQUARE_BRACKET_PN — [003-042] 在非章节页"""

    def test_standard(self):
        assert RE_SQUARE_BRACKET_PN.search("见[003-042]"), "方括号 PN 在正文应匹配"

    def test_at_start_matches(self):
        """段首 [NNN-PPP] 在正则会匹配（区分章节页/实体页由上层逻辑处理）"""
        assert RE_SQUARE_BRACKET_PN.search("[003-042] 内容"), "段首方括号仍被匹配（regex 层无法判断 page type）"

    def test_double_bracket_no_match(self):
        """[[wikilink]] 格式不应误报"""
        assert not RE_SQUARE_BRACKET_PN.search("[[003-042]]"), "双括号不应匹配"


class TestReBqPnLine:
    """RE_BQ_PN_LINE — blockquote 纯 PN 行"""

    def test_single(self):
        assert RE_BQ_PN_LINE.search("> （003-042）"), "单 PN 引文行应匹配"

    def test_multiple(self):
        assert RE_BQ_PN_LINE.search("> （003-042）（003-043）"), "多 PN 引文行应匹配"

    def test_with_text_no_match(self):
        assert not RE_BQ_PN_LINE.search("> 这里（003-042）有一句"), "含文本不应匹配"


class TestReStandalonePn:
    """RE_STANDALONE_PN — 行外纯 PN 行"""

    def test_single(self):
        assert RE_STANDALONE_PN.search("（003-042）"), "单 PN 行应匹配"

    def test_multiple(self):
        assert RE_STANDALONE_PN.search("（003-042）（003-043）"), "多 PN 行应匹配"

    def test_with_text_no_match(self):
        assert not RE_STANDALONE_PN.search("前文（003-042）后文"), "含文本不应匹配"


class TestReSlashInParen:
    """RE_SLASH_IN_PAREN — （001-038/002-001）或 顿号"""

    def test_slash(self):
        assert RE_SLASH_IN_PAREN.search("（001-038/002-001）"), "斜杠合并应匹配"

    def test_dunhao(self):
        assert RE_SLASH_IN_PAREN.search("（001-038、002-001）"), "顿号合并应匹配"

    def test_slash_partial(self):
        assert RE_SLASH_IN_PAREN.search("（001-038/002）"), "斜杠后短号应匹配"

    def test_single_no_match(self):
        assert not RE_SLASH_IN_PAREN.search("（001-038）"), "单 PN 不应匹配"


# ============================================================
# Fragments (CH, PP, SS)
# ============================================================

class TestFragments:

    def test_ch_matches(self):
        import re
        assert re.fullmatch(CH, "003")
        assert re.fullmatch(CH, "1003")
        assert re.fullmatch(CH, "P01")
        assert not re.fullmatch(CH, "03")

    def test_pp_matches(self):
        import re
        assert re.fullmatch(PP, "003")
        assert re.fullmatch(PP, "1003")
        assert not re.fullmatch(PP, "03")

    def test_ss_matches(self):
        import re
        assert re.fullmatch(SS, "001")
        assert not re.fullmatch(SS, "01")
        assert not re.fullmatch(SS, "0001")

    def test_vol_matches(self):
        import re
        assert re.fullmatch(VOL, "BH"), "2 字母 VOL"
        assert re.fullmatch(VOL, "BPL"), "3 字母 VOL"
        assert re.fullmatch(VOL, "ESS"), "3 字母 VOL"
        assert re.fullmatch(VOL, "3"), "1 位数字 VOL（首字符无要求）"
        assert re.fullmatch(VOL, "A"), "1 字母 VOL"
        assert re.fullmatch(VOL, "ABCD"), "4 字母 VOL"
        assert not re.fullmatch(VOL, "03"), "0 开头的数字不是字母开头"
        assert not re.fullmatch(VOL, ""), "空串不匹配"
        assert not re.fullmatch(VOL, "ABCDE"), "5 字符超长不匹配"
