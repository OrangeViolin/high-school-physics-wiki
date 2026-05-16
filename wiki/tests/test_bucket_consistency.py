"""test_bucket_consistency.py — 验证 aima wiki 分桶结构的端到端一致性。

检查项：
  C1  pages.json 中每个 slug 的 path 字段与磁盘实际文件路径一致
  C2  磁盘实际文件都有对应的 pages.json 条目（无孤儿文件）
  C3  pages.json 的 path 分桶前缀与 page_bucket(slug) 算法输出一致
  C4  history/ 分桶结构与 pages/ 分桶结构镜像一致（有 history 的 slug）
  C5  pages.lite.json 的 path 字段与 pages.json 一致
  C6  slug 与文件名（去 .md）匹配
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from page_bucket import page_bucket

AIMA_WIKI = Path(__file__).parents[3] / "aima" / "docs" / "wiki"
PAGES_DIR = AIMA_WIKI / "pages"
PAGES_JSON = AIMA_WIKI / "pages.json"
PAGES_LITE = AIMA_WIKI / "pages.lite.json"
HISTORY_DIR = AIMA_WIKI / "history"


def _load_pages_json():
    return json.loads(PAGES_JSON.read_text(encoding="utf-8"))


def _all_disk_pages():
    """返回磁盘上所有 .md 文件：{slug: Path}"""
    result = {}
    for p in PAGES_DIR.rglob("*.md"):
        result[p.stem] = p
    return result


# ─── 前置：wiki 是否可用 ───────────────────────────────────────────────────────

@pytest.fixture(scope="module")
def pages_data():
    if not PAGES_JSON.exists():
        pytest.skip(f"pages.json 不存在: {PAGES_JSON}")
    return _load_pages_json()

@pytest.fixture(scope="module")
def disk_pages():
    if not PAGES_DIR.exists():
        pytest.skip(f"pages/ 目录不存在: {PAGES_DIR}")
    return _all_disk_pages()


# ─── C1: pages.json path → 磁盘文件存在 ──────────────────────────────────────

def test_c1_all_paths_exist_on_disk(pages_data):
    """pages.json 中每个 path 对应的磁盘文件都必须存在。"""
    missing = []
    for slug, info in pages_data["pages"].items():
        path = info.get("path", "")
        full = PAGES_DIR / path
        if not full.exists():
            missing.append(f"{slug} → pages/{path}")
    assert not missing, f"pages.json path 在磁盘上不存在 ({len(missing)} 个):\n" + "\n".join(missing[:10])


# ─── C2: 磁盘文件都有 pages.json 条目 ────────────────────────────────────────

def test_c2_no_orphan_files(pages_data, disk_pages):
    """磁盘上的 .md 文件必须在 pages.json 中有对应条目。"""
    known = set(pages_data["pages"].keys())
    orphans = [slug for slug in disk_pages if slug not in known]
    assert not orphans, f"磁盘上存在孤儿文件 ({len(orphans)} 个): {orphans[:10]}"


# ─── C3: path 分桶前缀与算法一致 ─────────────────────────────────────────────

def test_c3_bucket_prefix_matches_algorithm(pages_data):
    """pages.json 中 path 的分桶前缀 == page_bucket(slug) 算法输出。"""
    mismatches = []
    for slug, info in pages_data["pages"].items():
        path = info.get("path", "")
        if "/" not in path:
            continue  # 平铺文件，跳过分桶检查
        actual_bucket = path.split("/")[0]
        expected_bucket = page_bucket(slug)
        if actual_bucket != expected_bucket:
            mismatches.append(f"{slug}: path={actual_bucket!r} but algorithm={expected_bucket!r}")
    assert not mismatches, f"分桶前缀不一致 ({len(mismatches)} 个):\n" + "\n".join(mismatches[:10])


# ─── C4: history/ 分桶与 pages/ 镜像一致 ─────────────────────────────────────

def test_c4_history_bucket_mirrors_pages(pages_data):
    """每个有 history .jsonl 的 slug，其历史文件分桶必须与 pages/ 一致。"""
    if not HISTORY_DIR.exists():
        pytest.skip("history/ 目录不存在")
    mismatches = []
    for slug, info in pages_data["pages"].items():
        path = info.get("path", "")
        if "/" not in path:
            continue
        page_bkt = path.split("/")[0]
        hist_file = HISTORY_DIR / page_bkt / f"{slug}.jsonl"
        hist_flat = HISTORY_DIR / f"{slug}.jsonl"
        # 有历史文件时，必须在对应的分桶目录下
        if hist_flat.exists():
            mismatches.append(f"{slug}: history 在根目录（未分桶），但 pages 在 {page_bkt}/")
        elif hist_file.exists():
            pass  # 正确
        # 无历史文件时不做要求
    assert not mismatches, f"history 分桶不一致:\n" + "\n".join(mismatches[:10])


# ─── C5: pages.lite.json 与 pages.json 的 path 一致 ──────────────────────────

def test_c5_lite_path_matches_full(pages_data):
    """pages.lite.json 中的 path 字段与 pages.json 中的一致。"""
    if not PAGES_LITE.exists():
        pytest.skip("pages.lite.json 不存在")
    lite = json.loads(PAGES_LITE.read_text(encoding="utf-8"))
    lite_pages = lite.get("pages", lite)  # lite 可能是 {slug: {path:...}} 直接格式
    full_pages = pages_data["pages"]
    mismatches = []
    for slug, info in lite_pages.items():
        lite_path = info.get("path", "")
        full_path = full_pages.get(slug, {}).get("path", "")
        if lite_path != full_path:
            mismatches.append(f"{slug}: lite={lite_path!r} full={full_path!r}")
    assert not mismatches, f"pages.lite.json path 与 pages.json 不一致:\n" + "\n".join(mismatches[:10])


# ─── C6: slug 与文件名匹配 ────────────────────────────────────────────────────

def test_c6_slug_matches_filename(pages_data):
    """path 末尾的文件名（去 .md）必须等于 slug。"""
    mismatches = []
    for slug, info in pages_data["pages"].items():
        path = info.get("path", "")
        filename_slug = Path(path).stem
        if filename_slug != slug:
            mismatches.append(f"path={path!r} but slug={slug!r}")
    assert not mismatches, f"slug 与文件名不符:\n" + "\n".join(mismatches[:10])


# ─── C7: page_count 字段与实际条目数一致 ─────────────────────────────────────

def test_c7_page_count_accurate(pages_data):
    """pages.json 的 page_count 字段与 pages 键数一致。"""
    declared = pages_data.get("page_count", -1)
    actual = len(pages_data["pages"])
    assert declared == actual, f"page_count={declared} 但实际 {actual} 个条目"
