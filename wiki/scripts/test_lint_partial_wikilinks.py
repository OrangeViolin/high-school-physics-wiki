#!/usr/bin/env python3
"""test_lint_partial_wikilinks.py — lint_partial_wikilinks 回归测试。

验证 fix_page 的替换逻辑：
  - 单词中间 wikilink 正确展开纯文本
  - 两侧字母不被重复

运行：
    python3 wiki/scripts/test_lint_partial_wikilinks.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lint_partial_wikilinks import PARTIAL_RE


def _display_text(link_content: str) -> str:
    if '|' in link_content:
        return link_content.split('|', 1)[1]
    return link_content


def fix(text: str) -> str:
    """模拟 fix_page 的替换逻辑（直接操作字符串，不读写文件）。"""
    def replace_match(m: re.Match) -> str:
        return _display_text(m.group(1))
    return PARTIAL_RE.sub(replace_match, text)


# — 测试用例 —

def test_noop_no_link():
    """无 wikilink 的纯文本保持不变。"""
    assert fix("GROSSBERG") == "GROSSBERG"


def test_noop_normal_link():
    """正常 wikilink（不在单词内部）不受影响。"""
    assert fix("[[RSA]]加密") == "[[RSA]]加密"


def test_noop_display_link():
    """带显示文本的正常 wikilink 不受影响。"""
    assert fix("[[密码学|RSA]]体系") == "[[密码学|RSA]]体系"


def test_simple_midword():
    """单词中间无 pipe 的 wikilink 修复。"""
    assert fix("GR[[OSS]]BERG") == "GROSSBERG", fix("GR[[OSS]]BERG")


def test_pipe_midword():
    """单词中间带 pipe 的 wikilink 修复。"""
    assert fix("TATTE[[密码学|RSA]]LL") == "TATTERSALL", fix("TATTE[[密码学|RSA]]LL")


def test_midword_sentence():
    """句子中嵌含单词内部 wikilink。"""
    src = "使用 TATTE[[密码学|RSA]]LL 算法进行 GR[[OSS]]BERG 加密"
    exp = "使用 TATTERSALL 算法进行 GROSSBERG 加密"
    assert fix(src) == exp, fix(src)


def test_multiline():
    """多行文本中多个单词内部 wikilink。"""
    src = """RE[[微积分|AD]]ER 是阅读者。
TATTE[[RSA]]LL 是算法。"""
    exp = """READER 是阅读者。
TATTERSALL 是算法。"""
    assert fix(src) == exp, repr(fix(src))


def test_noop_partial_digits():
    """数字不受影响（正则限定 [A-Za-z]）。"""
    assert fix("WIN[[95]]") == "WIN[[95]]"


def test_noop_no_letters():
    """相邻字符不是字母的 wikilink 不受影响。"""
    assert fix("测试[[链接]]") == "测试[[链接]]"


def test_midword_mixed_caps():
    """大小写混合单词。"""
    assert fix("My[[SQL]]DB") == "MySQLDB"
    assert fix("S[[K]]I") == "SKI"


def test_multiple_in_one_word():
    """同一单词内多个 wikilink（极端情况）。"""
    assert fix("A[[B]]C[[D]]E") == "ABCDE"


def test_display_text_helpers():
    """_display_text 提取正确。"""
    assert _display_text("target|display") == "display"
    assert _display_text("target") == "target"


def test_for_duplicated_letters():
    """回归：不重复两侧字母（曾因 replace_match 错误包含左右字符导致 GROSSBBERG）。"""
    for src, exp in [
        ("R[[O]]B", "ROB"),
        ("A[[B]]B", "ABB"),
        ("N[[O]]NO", "NONO"),
        ("P[[IPE]]LINE", "PIPELINE"),
    ]:
        assert fix(src) == exp, f"fix({src!r}) = {fix(src)!r}, expected {exp!r}"


# — 入口 —

if __name__ == "__main__":
    tests = [k for k in dir() if k.startswith("test_")]
    passed = 0
    failed = 0
    for name in tests:
        try:
            globals()[name]()
            print(f"  ✓ {name}")
            passed += 1
        except Exception as e:
            print(f"  ✗ {name}: {e}")
            failed += 1
    print(f"\n{passed} passed, {failed} failed")
    sys.exit(1 if failed else 0)
