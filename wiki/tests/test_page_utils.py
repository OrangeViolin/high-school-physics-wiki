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
