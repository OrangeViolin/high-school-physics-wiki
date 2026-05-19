"""test_page_utils.py — find_page_file() / iter_pages() 单元测试。

使用临时目录模拟平铺和分桶两种结构，验证函数在两种情况下均正确工作。
"""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from page_utils import find_page_file, iter_pages


def _make_flat(root: Path, slugs: list[str]) -> dict[str, Path]:
    """在 root 下创建平铺 pages/，返回 slug→Path。"""
    pages = root / "pages"
    pages.mkdir()
    result = {}
    for s in slugs:
        p = pages / f"{s}.md"
        p.write_text(f"# {s}\n")
        result[s] = p
    return result


def _make_bucketed(root: Path, slug_bucket: dict[str, str]) -> dict[str, Path]:
    """在 root 下创建分桶 pages/，slug_bucket = {slug: bucket}，返回 slug→Path。"""
    pages = root / "pages"
    result = {}
    for slug, bucket in slug_bucket.items():
        d = pages / bucket
        d.mkdir(parents=True, exist_ok=True)
        p = d / f"{slug}.md"
        p.write_text(f"# {slug}\n")
        result[slug] = p
    return result


# ─── find_page_file: 平铺结构 ─────────────────────────────────────────────────

def test_find_flat_existing():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        paths = _make_flat(root, ["About", "Chapter-1"])
        pages = root / "pages"
        assert find_page_file("About", pages) == paths["About"]

def test_find_flat_missing():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _make_flat(root, ["About"])
        pages = root / "pages"
        assert find_page_file("NonExistent", pages) is None

# ─── find_page_file: 分桶结构 ─────────────────────────────────────────────────

def test_find_bucketed_existing():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        paths = _make_bucketed(root, {"About": "ab", "Chapter-1": "ch"})
        pages = root / "pages"
        assert find_page_file("About", pages) == paths["About"]
        assert find_page_file("Chapter-1", pages) == paths["Chapter-1"]

def test_find_bucketed_missing():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _make_bucketed(root, {"About": "ab"})
        pages = root / "pages"
        assert find_page_file("NonExistent", pages) is None

def test_find_bucketed_deep_nesting():
    """支持任意深度子目录（rglob 回退）。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        pages = root / "pages"
        d = pages / "a" / "b"
        d.mkdir(parents=True)
        p = d / "DeepPage.md"
        p.write_text("# deep\n")
        assert find_page_file("DeepPage", pages) == p

def test_find_flat_first_wins_over_bucket():
    """平铺路径优先：pages/Slug.md 存在时不进入 rglob。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        pages = root / "pages"
        pages.mkdir()
        flat = pages / "Slug.md"
        flat.write_text("flat\n")
        bucket = pages / "sl"
        bucket.mkdir()
        bucketed = bucket / "Slug.md"
        bucketed.write_text("bucketed\n")
        result = find_page_file("Slug", pages)
        assert result == flat

# ─── iter_pages ───────────────────────────────────────────────────────────────

def test_iter_flat():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        paths = _make_flat(root, ["A", "B", "C"])
        pages = root / "pages"
        found = list(iter_pages(pages))
        assert len(found) == 3
        assert set(p.stem for p in found) == {"A", "B", "C"}

def test_iter_bucketed():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _make_bucketed(root, {"About": "ab", "Chapter-1": "ch", "Index": "in"})
        pages = root / "pages"
        found = list(iter_pages(pages))
        assert len(found) == 3
        assert set(p.stem for p in found) == {"About", "Chapter-1", "Index"}

def test_iter_mixed():
    """混合：一些在根目录，一些在桶子目录。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        pages = root / "pages"
        pages.mkdir()
        (pages / "Flat.md").write_text("flat\n")
        bkt = pages / "ch"
        bkt.mkdir()
        (bkt / "Bucketed.md").write_text("bucketed\n")
        found = list(iter_pages(pages))
        assert len(found) == 2
        assert set(p.stem for p in found) == {"Flat", "Bucketed"}

def test_iter_sorted():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _make_bucketed(root, {"Zebra": "ze", "Apple": "ap", "Mango": "ma"})
        pages = root / "pages"
        found = list(iter_pages(pages))
        names = [p.stem for p in found]
        assert names == sorted(names)

def test_iter_custom_pattern():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        pages = root / "pages"
        pages.mkdir()
        (pages / "page.md").write_text("")
        (pages / "data.json").write_text("")
        found_md = list(iter_pages(pages, "*.md"))
        found_json = list(iter_pages(pages, "*.json"))
        assert len(found_md) == 1
        assert len(found_json) == 1

def test_iter_empty_dir():
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        pages = root / "pages"
        pages.mkdir()
        found = list(iter_pages(pages))
        assert found == []


# ─── strip_frontmatter ────────────────────────────────────────────────────────

from page_utils import strip_frontmatter, strip_wikilinks, plain_text


def test_strip_frontmatter_basic():
    content = "---\nid: foo\ntype: concept\n---\n# Title\n\nbody"
    assert strip_frontmatter(content) == "# Title\n\nbody"


def test_strip_frontmatter_preserves_body_exactly():
    """frontmatter 之后的内容一字不改。"""
    body = "# 标题\n\n段落一\n\n段落二\n"
    content = f"---\nid: x\n---\n{body}"
    assert strip_frontmatter(content) == body


def test_strip_frontmatter_no_frontmatter():
    content = "# Title\n\nbody"
    assert strip_frontmatter(content) == content


def test_strip_frontmatter_empty_frontmatter():
    content = "---\n---\n# Title"
    assert strip_frontmatter(content) == "# Title"


def test_strip_frontmatter_does_not_match_mid_document():
    """文档中间出现 --- 不视为 frontmatter。"""
    content = "# Title\n\n---\nid: x\n---\nbody"
    assert strip_frontmatter(content) == content


# ─── strip_wikilinks：各语法形式 ──────────────────────────────────────────────

def test_wikilink_bare():
    assert strip_wikilinks("[[page]]") == "page"


def test_wikilink_labelled():
    assert strip_wikilinks("[[page|surface]]") == "surface"


def test_wikilink_with_anchor():
    assert strip_wikilinks("[[page#section]]") == "page"


def test_wikilink_anchor_only():
    """[[#section]] 是纯锚点引用，整体替换为空串。"""
    assert strip_wikilinks("[[#section]]") == ""


def test_wikilink_relation_prefix():
    assert strip_wikilinks("[[relation:page]]") == "page"


def test_wikilink_relation_with_surface():
    assert strip_wikilinks("[[relation:page|surface]]") == "surface"


def test_wikilink_anchor_and_surface():
    """同时含 #section 和 |surface 时，surface 优先。"""
    assert strip_wikilinks("[[page#sec|surface]]") == "surface"


def test_wikilink_inline_mixed():
    assert strip_wikilinks("foo [[bar]] baz") == "foo bar baz"


def test_wikilink_cjk_surface():
    assert strip_wikilinks("foo [[bar|巴兹]] end") == "foo 巴兹 end"


def test_wikilink_multiple_on_one_line():
    line = "[[危机纪元]]期间，以[[林格]]博士为负责人，[[斐兹罗]]将军为军方代表。"
    assert strip_wikilinks(line) == "危机纪元期间，以林格博士为负责人，斐兹罗将军为军方代表。"


def test_wikilink_relation_colon_multichar():
    """关系前缀可含多个字符。"""
    assert strip_wikilinks("[[authored-by:张三]]") == "张三"


# ─── strip_wikilinks：保留内容不应被改动 ──────────────────────────────────────

def test_pn_halfwidth_preserved():
    assert strip_wikilinks("证明了 (2-11-003)") == "证明了 (2-11-003)"


def test_pn_fullwidth_preserved():
    assert strip_wikilinks("证明了（2-11-003）") == "证明了（2-11-003）"


def test_pn_p_prefix_preserved():
    assert strip_wikilinks("(001-P01)") == "(001-P01)"


def test_fenced_block_backtick_preserved():
    src = "before [[link]]\n```\n[[should stay]]\n```\nafter [[link2]]"
    result = strip_wikilinks(src)
    assert "[[should stay]]" in result
    assert "[[link2]]" not in result
    assert "link2" in result


def test_fenced_block_tilde_preserved():
    src = "before [[link]]\n~~~\n[[should stay]]\n~~~\nafter [[link2]]"
    result = strip_wikilinks(src)
    assert "[[should stay]]" in result
    assert "link2" in result


def test_fenced_block_multiline():
    src = "```python\ndef f(): pass\n[[still here]]\n```\n[[gone]]"
    result = strip_wikilinks(src)
    assert "[[still here]]" in result
    assert "[[gone]]" not in result


def test_no_wikilinks_unchanged():
    line = "纯文本段落，没有标注。（2-10-061）"
    assert strip_wikilinks(line) == line


# ─── plain_text：组合函数 ──────────────────────────────────────────────────────

def test_plain_text_strips_both():
    content = "---\nid: foo\n---\n# Title\n\n[[link]] text（1-01-001）\n"
    result = plain_text(content)
    assert result.startswith("# Title")
    assert "[[" not in result
    assert "（1-01-001）" in result


def test_plain_text_no_frontmatter():
    content = "# Title\n\n[[link|显示]] text\n"
    result = plain_text(content)
    assert result == "# Title\n\n显示 text\n"


def test_plain_text_preserves_blockquote():
    content = "---\nid: x\n---\n> 引文原文（2-10-061）\n"
    result = plain_text(content)
    assert result == "> 引文原文（2-10-061）\n"


# ─── strip_wikilinks prefer="page" ────────────────────────────────────────────

def test_prefer_page_labelled():
    assert strip_wikilinks("[[page|surface]]", prefer="page") == "page"


def test_prefer_page_bare():
    assert strip_wikilinks("[[page]]", prefer="page") == "page"


def test_prefer_page_anchor():
    assert strip_wikilinks("[[page#section]]", prefer="page") == "page"


def test_prefer_page_anchor_only():
    assert strip_wikilinks("[[#section]]", prefer="page") == ""


def test_prefer_page_relation():
    assert strip_wikilinks("[[relation:page]]", prefer="page") == "page"


def test_prefer_page_relation_with_surface():
    assert strip_wikilinks("[[relation:page|surface]]", prefer="page") == "page"


def test_prefer_surface_is_default():
    """prefer="surface" 是默认值，与显式传入结果相同。"""
    text = "[[page|surface]]"
    assert strip_wikilinks(text) == strip_wikilinks(text, prefer="surface")


def test_prefer_page_fenced_preserved():
    src = "[[gone]]\n```\n[[stay]]\n```\n[[also_gone]]"
    result = strip_wikilinks(src, prefer="page")
    assert "[[stay]]" in result
    assert "[[gone]]" not in result
    assert "also_gone" in result
