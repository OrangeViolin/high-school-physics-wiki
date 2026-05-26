"""test_pn_validator.py — pn_validator.py 回归测试集。

docstring 约定（每行第一个词）：
  valid   = assert 通过 → 合法输入，正确提取/校验
  invalid = assert 不通过 → 非法输入，不应匹配
  error   = assert 通过 → 校验报错
  ok      = assert 不通过 → 不误报
"""
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from pn_validator import extract_pn_refs, extract_keywords, compute_overlap, load_sentence_index, validate


# ============================================================
# extract_pn_refs — PN 引用提取（正则核心）
# ============================================================

class TestExtractPnRefs:
    """extract_pn_refs — 从文本中提取所有 PN 引用"""

    # ── 2-segment: NNN-PPP ────────────────────────────────────

    def test_standard_2seg(self):
        """valid: 标准两段 PN（全角括号）"""
        refs = extract_pn_refs("引文（033-042）更多内容")
        assert len(refs) == 1
        assert refs[0][0] == "033-042"

    def test_halfwidth_bracket(self):
        """valid: 半角括号两段 PN"""
        refs = extract_pn_refs("text (033-042) more")
        assert len(refs) == 1
        assert refs[0][0] == "033-042"

    def test_multiple_2seg(self):
        """valid: 多个两段 PN"""
        refs = extract_pn_refs("（001-005）中段（002-010）后文（003-015）")
        assert len(refs) == 3

    def test_4digit_paragraph(self):
        """valid: 4 位段落号"""
        refs = extract_pn_refs("（033-1042）")
        assert len(refs) == 1
        assert refs[0][0] == "033-1042"

    def test_pprefix(self):
        """valid: P 前缀章节"""
        refs = extract_pn_refs("序章（P01-005）")
        assert len(refs) == 1
        assert refs[0][0] == "P01-005"

    def test_mixed_first_segment(self):
        """valid: 字母数字混合首段"""
        refs = extract_pn_refs("（A1B-042）")
        assert len(refs) == 1
        assert refs[0][0] == "A1B-042"

    # ── 3-segment: VVV-NNN-PPP ────────────────────────────────

    def test_standard_3seg(self):
        """valid: 标准三段 PN（全角括号）"""
        refs = extract_pn_refs("前文（GEN-001-001）更多内容")
        assert len(refs) == 1
        assert refs[0][0] == "GEN-001-001"

    def test_3seg_halfwidth(self):
        """valid: 半角括号三段 PN"""
        refs = extract_pn_refs("text (BPL-001-042) more")
        assert len(refs) == 1
        assert refs[0][0] == "BPL-001-042"

    def test_3seg_digit_start(self):
        """valid: 数字开头 VOL"""
        refs = extract_pn_refs("（2CO-001-001）")
        assert len(refs) == 1
        assert refs[0][0] == "2CO-001-001"

    def test_3seg_4digit_chapter(self):
        """valid: 4 位中段"""
        refs = extract_pn_refs("（BPL-1965-001）")
        assert len(refs) == 1
        assert refs[0][0] == "BPL-1965-001"

    def test_3seg_4digit_paragraph(self):
        """valid: 4 位末段"""
        refs = extract_pn_refs("（GEN-001-1234）")
        assert len(refs) == 1
        assert refs[0][0] == "GEN-001-1234"

    def test_mixed_2seg_and_3seg(self):
        """valid: 2 段和 3 段混合"""
        refs = extract_pn_refs("先（001-005）再（GEN-001-002）后（P01-003）")
        assert len(refs) == 3
        pns = [r[0] for r in refs]
        assert "001-005" in pns
        assert "GEN-001-002" in pns
        assert "P01-003" in pns

    # ── Negative ──────────────────────────────────────────────

    def test_no_pn(self):
        """invalid: 无 PN 文本"""
        refs = extract_pn_refs("这是一段没有引用的纯文本。")
        assert len(refs) == 0

    def test_first_too_short(self):
        """invalid: 第一段 1 位"""
        refs = extract_pn_refs("（3-042）")
        assert len(refs) == 0

    def test_first_too_long(self):
        """invalid: 第一段 5 位"""
        refs = extract_pn_refs("（12345-042）")
        assert len(refs) == 0

    def test_paragraph_too_short(self):
        """invalid: 段号 2 位"""
        refs = extract_pn_refs("（003-42）")
        assert len(refs) == 0

    def test_3seg_first_too_short(self):
        """invalid: 三段 PN 首段 1 位"""
        refs = extract_pn_refs("（B-001-001）")
        assert len(refs) == 0

    def test_3seg_first_too_long(self):
        """invalid: 三段 PN 首段 5 位"""
        refs = extract_pn_refs("（ABCDE-001-001）")
        assert len(refs) == 0

    def test_3seg_third_too_short(self):
        """invalid: 三段 PN 末段 2 位"""
        refs = extract_pn_refs("（GEN-001-01）")
        assert len(refs) == 0

    def test_3seg_middle_too_short(self):
        """invalid: 三段 PN 中段 2 位"""
        refs = extract_pn_refs("（GEN-01-001）")
        assert len(refs) == 0

    def test_bare_number_no_match(self):
        """invalid: 纯数字无括号"""
        refs = extract_pn_refs("033-042")
        assert len(refs) == 0

    def test_single_segment(self):
        """invalid: 单段"""
        refs = extract_pn_refs("（042）")
        assert len(refs) == 0

    def test_empty_string(self):
        """invalid: 空串"""
        refs = extract_pn_refs("")
        assert len(refs) == 0


# ============================================================
# extract_keywords — 关键词提取
# ============================================================

class TestExtractKeywords:
    """extract_keywords — 中英文关键词提取"""

    def test_chinese_bigrams(self):
        """valid: 中文双字提取"""
        kw = extract_keywords("巴菲特投资策略")
        assert "巴菲" in kw
        assert "菲特" in kw
        assert "投资" in kw
        assert "资策" in kw
        assert "策略" in kw

    def test_chinese_trigrams(self):
        """valid: 中文三字提取"""
        kw = extract_keywords("巴菲特投资策略")
        assert "巴菲特" in kw
        assert "菲特投" in kw
        assert "特投资" in kw
        assert "投资策" in kw
        assert "资策略" in kw

    def test_english_words(self):
        """valid: 英文单词提取"""
        kw = extract_keywords("Buffett invests in Coca-Cola")
        assert "buffett" in kw
        assert "invests" in kw
        assert "coca" in kw
        assert "cola" in kw

    def test_english_stopwords_filtered(self):
        """valid: 英文停用词已过滤"""
        kw = extract_keywords("The company is in Omaha")
        assert "the" not in kw
        assert "is" not in kw
        assert "in" not in kw
        assert "company" in kw
        assert "omaha" in kw

    def test_short_english_filtered(self):
        """valid: 短英文词（<3）已过滤"""
        kw = extract_keywords("A B CD XYZ")
        assert "xyz" in kw
        assert all(len(w) >= 3 for w in kw)

    def test_mixed_content(self):
        """valid: 中英文混合"""
        kw = extract_keywords("Buffett 在 Omaha 投资 Coca-Cola")
        assert "buffett" in kw
        assert "omaha" in kw
        assert "投资" in kw

    def test_empty(self):
        """valid: 空字符串返回空集"""
        kw = extract_keywords("")
        assert len(kw) == 0

    def test_punctuation_only(self):
        """valid: 仅标点符号"""
        kw = extract_keywords("！？。，；：")
        assert len(kw) == 0


# ============================================================
# compute_overlap — 关键词重叠度
# ============================================================

class TestComputeOverlap:
    """compute_overlap — 两段文本关键词重叠度"""

    def test_identical(self):
        """valid: 完全相同的文本"""
        overlap = compute_overlap("巴菲特投资可口可乐", "巴菲特投资可口可乐")
        assert overlap >= 0.5

    def test_completely_different(self):
        """valid: 完全不同的文本"""
        overlap = compute_overlap("巴菲特投资可口可乐", "纽约洋基队棒球比赛")
        assert overlap < 0.3

    def test_partial_overlap(self):
        """valid: 部分重叠"""
        overlap = compute_overlap("巴菲特投资可口可乐", "巴菲特出售可口可乐股票")
        assert 0 < overlap < 0.8

    def test_both_empty(self):
        """valid: 两段空文本"""
        overlap = compute_overlap("", "")
        assert overlap == 1.0

    def test_one_empty(self):
        """valid: 一段空文本"""
        overlap = compute_overlap("巴菲特", "")
        assert overlap == 0.0

    def test_english_overlap(self):
        """valid: 英文重叠度"""
        overlap = compute_overlap("Buffett invests in Coca-Cola", "Buffett sells Coca-Cola stock")
        assert overlap > 0

    def test_mixed_overlap(self):
        """valid: 中英文混合重叠度"""
        overlap = compute_overlap("Buffett 投资 Coca-Cola", "Buffett 出售 Coca-Cola")
        assert overlap > 0


# ============================================================
# load_sentence_index — 句子索引加载
# ============================================================

class TestLoadSentenceIndex:
    """load_sentence_index — JSONL 目录加载"""

    def test_directory_not_exists(self):
        """valid: 目录不存在返回空 dict"""
        idx = load_sentence_index(Path("/tmp/nonexistent_dir_xyz_12345"))
        assert idx == {}

    def test_empty_directory(self):
        """valid: 空目录返回空 dict"""
        with tempfile.TemporaryDirectory() as tmp:
            idx = load_sentence_index(Path(tmp))
            assert idx == {}

    def test_single_file(self):
        """valid: 单个 JSONL 文件"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "001.jsonl"
            p.write_text('{"sid": "001-001-s1", "pn": "001-001", "text": "test"}\n', encoding="utf-8")
            idx = load_sentence_index(Path(tmp))
            assert "001" in idx
            assert len(idx["001"]) == 1
            assert idx["001"][0]["pn"] == "001-001"

    def test_multiple_chapters(self):
        """valid: 多个章节文件"""
        with tempfile.TemporaryDirectory() as tmp:
            for ch in ("001", "002"):
                (Path(tmp) / f"{ch}.jsonl").write_text(
                    '{"pn": "xxx", "text": "yyy"}\n', encoding="utf-8"
                )
            idx = load_sentence_index(Path(tmp))
            assert len(idx) == 2

    def test_skip_empty_file(self):
        """valid: 空文件跳过"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "001.jsonl"
            p.write_text("", encoding="utf-8")
            idx = load_sentence_index(Path(tmp))
            assert "001" not in idx

    def test_vvv_prefix_key(self):
        """valid: 三段 PN 前缀（BPL-001.jsonl）"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "BPL-001.jsonl"
            lines = [
                '{"sid": "BPL-001-001-s1", "pn": "BPL-001-001", "text": "test"}\n',
            ]
            p.write_text("".join(lines), encoding="utf-8")
            idx = load_sentence_index(Path(tmp))
            assert "BPL-001" in idx
            assert len(idx["BPL-001"]) == 1
            assert idx["BPL-001"][0]["pn"] == "BPL-001-001"


# ============================================================
# validate — 主校验函数
# ============================================================

class TestValidateOffMode:
    """validate — mode='off' 应始终返回空"""

    def test_off_returns_empty(self):
        """valid: off 模式返回空列表"""
        issues = validate("随便什么内容（001-001）", mode="off")
        assert issues == []


class TestValidateMissingIndex:
    """validate — sentence_index 未找到"""

    def test_warn_no_index(self):
        """valid: warn 模式返回 error issue 但不退出"""
        issues = validate("内容（001-001）", sentence_index_dir="/tmp/nonexistent_xyz", mode="warn")
        assert len(issues) >= 1
        assert any(i["issue"] == "sentence_index 目录未找到" for i in issues)


class TestValidateWithIndex:
    """validate — 带 sentence_index 的完整校验"""

    def _make_index(self, entries: list[dict]) -> Path:
        """创建临时 sentence_index 目录，返回路径。"""
        tmp = Path(tempfile.mkdtemp())
        # 按 chapter 分组
        chapters: dict[str, list[dict]] = {}
        for e in entries:
            pn = e["pn"]
            parts = pn.split("-")
            ch = "-".join(parts[:2]) if len(parts) == 3 else parts[0]
            chapters.setdefault(ch, []).append(e)
        for ch, items in chapters.items():
            (tmp / f"{ch}.jsonl").write_text(
                "".join(json.dumps(item, ensure_ascii=False) + "\n" for item in items),
                encoding="utf-8",
            )
        return tmp

    def test_pn_exists(self):
        """valid: PN 存在，关键词重叠度够"""
        index = self._make_index([
            {"sid": "001-001-s1", "pn": "001-001", "text": "巴菲特 1965 年收购伯克希尔"},
        ])
        issues = validate("（001-001）巴菲特收购了伯克希尔", sentence_index_dir=str(index), threshold=0.01)
        # 重叠度应该足够高，"巴菲特"+"伯克希尔" 都有
        pn_issues = [i for i in issues if i["pn"] == "001-001"]
        assert len(pn_issues) == 0, f"不应报错，实际: {pn_issues}"

    def test_pn_not_in_index(self):
        """error: PN 在 sentence_index 中不存在"""
        index = self._make_index([])
        issues = validate("（001-999）不存在段落", sentence_index_dir=str(index))
        pn_issues = [i for i in issues if i["pn"] == "001-999"]
        assert len(pn_issues) >= 1
        assert "不存在" in pn_issues[0]["issue"]

    def test_low_overlap(self):
        """error: 关键词重叠度低于阈值"""
        index = self._make_index([
            {"sid": "001-001-s1", "pn": "001-001", "text": "纽约洋基队棒球比赛"},
        ])
        issues = validate("（001-001）巴菲特投资可口可乐", sentence_index_dir=str(index), threshold=0.02)
        pn_issues = [i for i in issues if i["pn"] == "001-001"]
        assert len(pn_issues) >= 1
        assert "低于阈值" in pn_issues[0]["issue"]

    def test_3seg_pn_lookup(self):
        """valid: 三段 PN 查表键为 VVV-NNN"""
        index = self._make_index([
            {"sid": "BPL-001-001-s1", "pn": "BPL-001-001", "text": "致伯克希尔全体股东"},
        ])
        issues = validate("（BPL-001-001）致全体股东信", sentence_index_dir=str(index), threshold=0.01)
        pn_issues = [i for i in issues if i["pn"] == "BPL-001-001"]
        assert len(pn_issues) == 0, f"三段 PN 校验不应失败: {pn_issues}"

    def test_3seg_pn_not_found(self):
        """error: 三段 PN 在 sentence_index 中不存在"""
        index = self._make_index([
            {"sid": "BPL-001-001-s1", "pn": "BPL-001-001", "text": "test"},
        ])
        issues = validate("（BPL-002-001）不存在", sentence_index_dir=str(index))
        pn_issues = [i for i in issues if i["pn"] == "BPL-002-001"]
        assert len(pn_issues) >= 1
        assert "不存在" in pn_issues[0]["issue"]

    def test_mixed_2seg_and_3seg(self):
        """valid: 混合 2 段和 3 段 PN 均能正确查表"""
        index = self._make_index([
            {"sid": "001-001-s1", "pn": "001-001", "text": "第一章内容"},
            {"sid": "BPL-001-001-s1", "pn": "BPL-001-001", "text": "巴菲特致股东信"},
        ])
        issues = validate(
            "先（001-001）第一章，再（BPL-001-001）致股东信",
            sentence_index_dir=str(index),
            threshold=0.01,
        )
        pn_1 = [i for i in issues if i["pn"] == "001-001"]
        pn_bpl = [i for i in issues if i["pn"] == "BPL-001-001"]
        assert len(pn_1) == 0, f"2 段不应失败: {pn_1}"
        assert len(pn_bpl) == 0, f"3 段不应失败: {pn_bpl}"


class TestValidateStrictMode:
    """validate — mode='strict' 边界条件"""

    def test_strict_no_index_exits(self):
        """error: strict 模式无 index 应退出"""
        import subprocess
        scripts_dir = str(Path(__file__).parent.parent / "scripts")
        result = subprocess.run(
            [sys.executable, "-c",
             "from pn_validator import validate; validate('a', mode='strict')"],
            capture_output=True, text=True,
            env={"PYTHONPATH": scripts_dir, **{k: v for k, v in __import__('os').environ.items() if k != 'PYTHONPATH'}},
        )
        assert result.returncode == 10
