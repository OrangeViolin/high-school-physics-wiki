"""test_crud_python.py — 页面定位 CRUD 正确性测试（Python 脚本层）。

测试目标：在分桶结构下，创建/读取/更新/删除操作能正确定位页面文件。

CRUD 映射：
  C — find_page_file 在写入后能找到正确路径
  R — find_page_file / iter_pages 能读取分桶页面
  U — 通过 find_page_file 定位后写入新内容
  D — 删除文件后 find_page_file 返回 None

另外测试 build_registry 在分桶结构下正确生成 path 字段。
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))

from page_bucket import page_bucket, page_path
from page_utils import find_page_file, iter_pages

BUILD_REGISTRY = SCRIPTS / "build_registry.py"


# ─── 辅助 ─────────────────────────────────────────────────────────────────────

def _write_page(pages_root: Path, slug: str, content: str, bucketed: bool = True) -> Path:
    """将页面写入 pages_root（分桶或平铺），返回实际写入路径。"""
    if bucketed:
        rel = page_path(slug)
        dest = pages_root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
    else:
        dest = pages_root / f"{slug}.md"
    dest.write_text(content, encoding="utf-8")
    return dest


SAMPLE_CONTENT = """\
---
id: {slug}
type: concept
label: {slug}
---
# {slug}

测试页面内容。
"""


# ─── C: Create — 写入分桶路径，registry 正确记录 ─────────────────────────────

def test_create_bucketed_path_correct():
    """页面写入 bucket/slug.md，路径由 page_path() 决定。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slug = "Chapter-5"
        dest = _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))
        expected = pages / page_path(slug)
        assert dest == expected
        assert dest.exists()


def test_create_registry_records_correct_path():
    """build_registry.py 对分桶结构生成的 path 字段包含 bucket 前缀。"""
    if not BUILD_REGISTRY.exists():
        pytest.skip("build_registry.py 不存在")
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slugs = {"About": "ab", "Chapter-1": "ch", "Index": "in"}
        for slug, _ in slugs.items():
            _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))

        out = Path(tmp) / "pages.json"
        r = subprocess.run(
            [sys.executable, str(BUILD_REGISTRY), str(pages), "--out", str(out)],
            capture_output=True, text=True
        )
        assert r.returncode == 0, f"build_registry failed: {r.stderr}"

        registry = json.loads(out.read_text())
        for slug, bucket in slugs.items():
            path = registry["pages"][slug]["path"]
            assert path.startswith(f"{bucket}/"), \
                f"{slug}: expected path starting with '{bucket}/', got {path!r}"
            assert path.endswith(f"/{slug}.md"), \
                f"{slug}: path should end with '/{slug}.md', got {path!r}"


def test_create_flat_also_registered():
    """平铺页面（无桶）也能被 build_registry 正确收录。"""
    if not BUILD_REGISTRY.exists():
        pytest.skip("build_registry.py 不存在")
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        pages.mkdir()
        slug = "FlatPage"
        (pages / f"{slug}.md").write_text(SAMPLE_CONTENT.format(slug=slug))

        out = Path(tmp) / "pages.json"
        r = subprocess.run(
            [sys.executable, str(BUILD_REGISTRY), str(pages), "--out", str(out)],
            capture_output=True, text=True
        )
        assert r.returncode == 0
        registry = json.loads(out.read_text())
        assert slug in registry["pages"]


# ─── R: Read — find_page_file 在分桶结构下正确定位 ───────────────────────────

def test_read_bucketed_page():
    """find_page_file 能找到分桶目录中的页面。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slug = "About"
        dest = _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))
        found = find_page_file(slug, pages)
        assert found is not None
        assert found == dest


def test_read_content_correct():
    """找到的文件内容与写入内容一致。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slug = "Preface"
        content = SAMPLE_CONTENT.format(slug=slug)
        _write_page(pages, slug, content)
        found = find_page_file(slug, pages)
        assert found is not None
        assert found.read_text(encoding="utf-8") == content


def test_read_missing_returns_none():
    """不存在的 slug 返回 None，不抛出异常。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        pages.mkdir()
        assert find_page_file("NonExistent", pages) is None


def test_read_iter_finds_all_bucketed():
    """iter_pages 能遍历所有分桶页面，无遗漏。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slugs = ["About", "Chapter-1", "Chapter-2", "Index", "TOC"]
        for slug in slugs:
            _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))
        found_stems = {p.stem for p in iter_pages(pages)}
        assert found_stems == set(slugs)


def test_read_registry_path_matches_disk():
    """registry 中的 path 字段与磁盘实际路径完全对应。"""
    if not BUILD_REGISTRY.exists():
        pytest.skip("build_registry.py 不存在")
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slugs = ["About", "Chapter-1", "Front-Matter"]
        for slug in slugs:
            _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))
        out = Path(tmp) / "pages.json"
        subprocess.run(
            [sys.executable, str(BUILD_REGISTRY), str(pages), "--out", str(out)],
            check=True, capture_output=True
        )
        registry = json.loads(out.read_text())
        for slug in slugs:
            path = registry["pages"][slug]["path"]
            full = pages / path
            assert full.exists(), f"registry path {path!r} 不存在于磁盘"


# ─── U: Update — 通过 find_page_file 定位后更新内容 ─────────────────────────

def test_update_bucketed_page():
    """通过 find_page_file 定位分桶页面后，写入新内容成功。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slug = "Chapter-3"
        _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))

        found = find_page_file(slug, pages)
        assert found is not None

        new_content = SAMPLE_CONTENT.format(slug=slug) + "\n## 更新节\n\n已更新。\n"
        found.write_text(new_content, encoding="utf-8")

        found2 = find_page_file(slug, pages)
        assert found2 is not None
        assert "更新节" in found2.read_text(encoding="utf-8")


def test_update_preserves_bucket_location():
    """更新页面内容后，文件仍在原分桶目录（路径不变）。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slug = "Appendix-A"
        dest = _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))

        found = find_page_file(slug, pages)
        found.write_text("updated content\n", encoding="utf-8")

        found2 = find_page_file(slug, pages)
        assert found2 == dest  # 路径不变


def test_update_flat_page_via_find():
    """平铺页面也能通过 find_page_file 定位并更新。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        pages.mkdir()
        slug = "FlatPage"
        flat = pages / f"{slug}.md"
        flat.write_text("old content\n")

        found = find_page_file(slug, pages)
        assert found == flat
        found.write_text("new content\n")
        assert flat.read_text() == "new content\n"


# ─── D: Delete — 删除后 find_page_file 返回 None ─────────────────────────────

def test_delete_bucketed_page():
    """删除分桶页面后，find_page_file 返回 None。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slug = "Temp-Page"
        _write_page(pages, slug, SAMPLE_CONTENT.format(slug=slug))

        found = find_page_file(slug, pages)
        assert found is not None
        found.unlink()

        assert find_page_file(slug, pages) is None


def test_delete_updates_iter():
    """删除页面后，iter_pages 不再返回该页面。"""
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slugs = ["PageA", "PageB", "PageC"]
        for s in slugs:
            _write_page(pages, s, SAMPLE_CONTENT.format(slug=s))

        # 删除 PageB
        found = find_page_file("PageB", pages)
        found.unlink()

        remaining = {p.stem for p in iter_pages(pages)}
        assert "PageB" not in remaining
        assert {"PageA", "PageC"} == remaining


def test_delete_registry_rebuilt():
    """删除页面后，重建 registry，该页面不再出现。"""
    if not BUILD_REGISTRY.exists():
        pytest.skip("build_registry.py 不存在")
    with tempfile.TemporaryDirectory() as tmp:
        pages = Path(tmp) / "pages"
        slugs = ["PageA", "PageB"]
        for s in slugs:
            _write_page(pages, s, SAMPLE_CONTENT.format(slug=s))

        out = Path(tmp) / "pages.json"
        # 删除 PageB
        find_page_file("PageB", pages).unlink()
        subprocess.run(
            [sys.executable, str(BUILD_REGISTRY), str(pages), "--out", str(out)],
            check=True, capture_output=True
        )
        registry = json.loads(out.read_text())
        assert "PageA" in registry["pages"]
        assert "PageB" not in registry["pages"]
