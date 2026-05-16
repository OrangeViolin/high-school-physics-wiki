"""test_page_bucket.py — page_bucket() / page_path() 单元测试。

覆盖：ASCII、CJK、Unicode、边界情况、page_path() 拼接。
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from page_bucket import page_bucket, page_path

# ─── ASCII ────────────────────────────────────────────────────────────────────

def test_ascii_basic():
    assert page_bucket("About") == "ab"

def test_ascii_uppercase_normalized():
    assert page_bucket("Chapter-1") == "ch"

def test_ascii_all_caps():
    assert page_bucket("AI") == "ai"

def test_ascii_number_prefix():
    assert page_bucket("3-Body-Problem") == "3b"

def test_ascii_single_char():
    # 只有一个 ASCII 字母数字时，补 "0"
    assert page_bucket("A") == "a0"

def test_ascii_hyphen_skipped():
    # 连字符不是 alnum，跳过
    assert page_bucket("-Test") == "te"

def test_ascii_appendix():
    assert page_bucket("Appendix-A") == "ap"

def test_ascii_front_matter():
    assert page_bucket("Front-Matter") == "fr"

def test_ascii_toc():
    assert page_bucket("TOC") == "to"

# ─── CJK ──────────────────────────────────────────────────────────────────────

def test_cjk_liu_bei():
    try:
        import pypinyin  # noqa: F401
    except ImportError:
        import pytest; pytest.skip("pypinyin not installed")
    assert page_bucket("刘备") == "li"

def test_cjk_cao_cao():
    try:
        import pypinyin  # noqa: F401
    except ImportError:
        import pytest; pytest.skip("pypinyin not installed")
    assert page_bucket("曹操") == "ca"

def test_cjk_zhuge_liang():
    try:
        import pypinyin  # noqa: F401
    except ImportError:
        import pytest; pytest.skip("pypinyin not installed")
    result = page_bucket("诸葛亮")
    assert len(result) == 2
    assert result.isalpha()

# ─── Edge cases ───────────────────────────────────────────────────────────────

def test_empty_string():
    result = page_bucket("")
    assert len(result) >= 1  # fallback

def test_leading_punct_stripped():
    # 标点被剥离后处理剩余
    result = page_bucket("《三国演义》")
    assert len(result) == 2

# ─── page_path ────────────────────────────────────────────────────────────────

def test_page_path_ascii():
    assert page_path("About") == "ab/About.md"

def test_page_path_chapter():
    assert page_path("Chapter-1") == "ch/Chapter-1.md"

def test_page_path_cjk():
    try:
        import pypinyin  # noqa: F401
    except ImportError:
        import pytest; pytest.skip("pypinyin not installed")
    assert page_path("刘备") == "li/刘备.md"

def test_page_path_has_md_suffix():
    result = page_path("SomePage")
    assert result.endswith(".md")

def test_page_path_has_bucket_prefix():
    result = page_path("SomePage")
    assert "/" in result
