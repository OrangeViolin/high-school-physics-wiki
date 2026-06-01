"""test_build_registry.py — build_registry.py 单元测试。

覆盖：
  - write_json 幂等性（内容未变时不写文件，保持 mtime + timestamp）
  - build_registry 扫描 pages 目录、alias_index、wikilink 计数
  - strip_lite 字段裁剪
  - 基础 lint 行为
"""
from __future__ import annotations

import json
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from build_registry import build_registry, write_json, strip_lite


# ── 辅助 ─────────────────────────────────────────────────────────────────────

def make_page(pages_root: Path, slug: str, body: str = "", **frontmatter) -> Path:
    """在 pages_root 下创建带 frontmatter 的 md 文件，返回路径。"""
    fm_lines = ["---"]
    fm_lines.append(f"id: {slug}")
    for k, v in frontmatter.items():
        if isinstance(v, list):
            fm_lines.append(f"{k}: {json.dumps(v, ensure_ascii=False)}")
        elif isinstance(v, bool):
            fm_lines.append(f"{k}: {'true' if v else 'false'}")
        else:
            fm_lines.append(f"{k}: {v}")
    fm_lines.append("---")
    fm_lines.append(body)
    p = pages_root / f"{slug}.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("\n".join(fm_lines), encoding="utf-8")
    return p


# ── write_json 幂等性 ───────────────────────────────────────────────────────

def test_write_json_creates_when_absent():
    """文件不存在时写入并返回 True。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "out.json"
        wrote = write_json(path, {"generated": "2026-01-01", "pages": {"x": 1}})
        assert wrote is True
        assert path.exists()


def test_write_json_skips_when_unchanged():
    """内容（除 generated 外）一致 → 不写、返回 False、mtime 保持。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "out.json"
        write_json(path, {"generated": "2026-01-01", "pages": {"x": 1}})
        mtime_before = path.stat().st_mtime
        # 暂停 100ms 确保如真写入则 mtime 必然变化
        time.sleep(0.1)
        wrote = write_json(path, {"generated": "2026-06-30", "pages": {"x": 1}})
        assert wrote is False
        assert path.stat().st_mtime == mtime_before, "skip 时 mtime 不该变"


def test_write_json_writes_when_body_changes():
    """内容（除 generated 外）真变化 → 正常写入，返回 True。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "out.json"
        write_json(path, {"generated": "2026-01-01", "pages": {"x": 1}})
        time.sleep(0.1)
        wrote = write_json(path, {"generated": "2026-06-30", "pages": {"x": 2}})
        assert wrote is True
        data = json.loads(path.read_text())
        assert data["pages"] == {"x": 2}
        assert data["generated"] == "2026-06-30"


def test_write_json_preserves_old_generated_on_skip():
    """skip 时整个文件保留不动，包括旧的 generated。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "out.json"
        write_json(path, {"generated": "OLD-TIMESTAMP", "pages": {"x": 1}})
        write_json(path, {"generated": "NEW-TIMESTAMP", "pages": {"x": 1}})
        data = json.loads(path.read_text())
        assert data["generated"] == "OLD-TIMESTAMP", "skip 时应保留旧时间戳"


def test_write_json_recovers_from_corrupt_old_file():
    """旧文件无效 JSON → 当作不存在，强制重写。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "out.json"
        path.write_text("not json {{", encoding="utf-8")
        wrote = write_json(path, {"generated": "2026-01-01", "pages": {}})
        assert wrote is True
        assert json.loads(path.read_text())["pages"] == {}


def test_write_json_custom_timestamp_key():
    """timestamp_key 参数可定制（不只是 'generated'）。"""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "out.json"
        write_json(path, {"built_at": "T1", "data": [1, 2, 3]},
                   timestamp_key="built_at")
        wrote = write_json(path, {"built_at": "T2", "data": [1, 2, 3]},
                           timestamp_key="built_at")
        assert wrote is False


# ── strip_lite 字段裁剪 ─────────────────────────────────────────────────────

def test_strip_lite_keeps_essentials():
    """lite 只保留 type/label/aliases/path 四个字段。"""
    entry = {
        "type": "concept",
        "label": "测试",
        "aliases": ["alt"],
        "path": "te/test.md",
        "prose_len": 100,
        "wikilink_count": 5,
        "tags": ["x"],
        "description": "...",
    }
    lite = strip_lite(entry)
    assert set(lite.keys()) == {"type", "label", "aliases", "path"}
    assert lite["label"] == "测试"


def test_strip_lite_handles_missing_fields():
    """缺字段时只输出存在的键，不抛 KeyError。"""
    lite = strip_lite({"type": "x"})
    assert lite == {"type": "x"}


# ── build_registry 基础 ─────────────────────────────────────────────────────

def test_build_registry_empty_dir():
    """空目录 → pages={}, alias_index={}, page_count=0。"""
    with tempfile.TemporaryDirectory() as tmp:
        reg = build_registry(Path(tmp))
        assert reg["pages"] == {}
        assert reg["alias_index"] == {}
        assert reg["page_count"] == 0
        assert reg["_schema_version"] == 2
        assert "generated" in reg


def test_build_registry_single_page():
    """单页 → pages 含 entry，alias_index 含 pid 与 label。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_page(root, "test", body="内容",
                  type="concept", label="测试页", aliases=["别名1", "别名2"])
        reg = build_registry(root)
        assert "test" in reg["pages"]
        assert reg["pages"]["test"]["type"] == "concept"
        assert reg["pages"]["test"]["label"] == "测试页"
        # alias_index 注册 pid + label + aliases
        assert reg["alias_index"]["test"] == "test"
        assert reg["alias_index"]["测试页"] == "test"
        assert reg["alias_index"]["别名1"] == "test"
        assert reg["alias_index"]["别名2"] == "test"


def test_build_registry_chapter_label_excluded_from_alias():
    """type=chapter 的 label 不进 alias_index（避免 chapter 标题与实体页冲突）。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_page(root, "ch01", body="章节正文",
                  type="chapter", label="第一章")
        reg = build_registry(root)
        assert "ch01" in reg["alias_index"]
        assert "第一章" not in reg["alias_index"], "chapter label 不该进 alias"


def test_build_registry_wikilink_count():
    """total_refs 反映 wikilink 引用次数，自引用不计。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_page(root, "A", body="链接到 [[B]] 和 [[C]]",
                  type="concept", label="A")
        make_page(root, "B", body="另一页链 [[A]] [[A]]",  # 同页多次只算 1
                  type="concept", label="B")
        make_page(root, "C", body="只是被链接",
                  type="concept", label="C")
        reg = build_registry(root)
        # A 被 B 引用 1 次（同页去重）→ total_refs=1
        # B 被 A 引用 1 次 → total_refs=1
        # C 被 A 引用 1 次 → total_refs=1
        assert reg["pages"]["A"]["total_refs"] == 1
        assert reg["pages"]["B"]["total_refs"] == 1
        assert reg["pages"]["C"]["total_refs"] == 1


def test_build_registry_wikilink_via_alias():
    """通过 alias 引用也计入 total_refs。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        make_page(root, "A", body="链接到 [[别名]]", type="concept", label="A")
        make_page(root, "B", body="无引用", type="concept", label="B真名",
                  aliases=["别名"])
        reg = build_registry(root)
        assert reg["pages"]["B"]["total_refs"] == 1


def test_build_registry_page_count_matches():
    """page_count 字段等于 pages 字典大小。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        for slug in ["A", "B", "C", "D"]:
            make_page(root, slug, type="concept", label=slug)
        reg = build_registry(root)
        assert reg["page_count"] == 4
        assert len(reg["pages"]) == 4


def test_build_registry_bucketed_paths():
    """pages 在子目录（桶）内时，path 字段含相对路径。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "te").mkdir()
        make_page(root / "te", "test", type="concept", label="test")
        reg = build_registry(root)
        assert reg["pages"]["test"]["path"] == "te/test.md"


# ── 集成：end-to-end ────────────────────────────────────────────────────────

def test_end_to_end_idempotent_build():
    """模拟 build_registry.py main：连续两次跑同一目录，第二次应 skip。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "pages"
        out = Path(tmp) / "pages.json"
        root.mkdir()
        make_page(root, "x", type="concept", label="X")
        # 第一次：写入
        reg1 = build_registry(root)
        assert write_json(out, reg1) is True
        mtime1 = out.stat().st_mtime
        time.sleep(1.1)  # generated 精确到秒，需跨秒才能验证 generated 真的会刷
        # 第二次：内容未变（generated 字段更新但被过滤）→ skip
        reg2 = build_registry(root)
        assert reg2["generated"] != reg1["generated"], "跨秒后 generated 必然不同"
        assert write_json(out, reg2) is False
        assert out.stat().st_mtime == mtime1


def test_end_to_end_write_after_page_added():
    """加新页后内容变化，应触发写入。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "pages"
        out = Path(tmp) / "pages.json"
        root.mkdir()
        make_page(root, "x", type="concept", label="X")
        write_json(out, build_registry(root))
        time.sleep(0.1)
        make_page(root, "y", type="concept", label="Y")
        assert write_json(out, build_registry(root)) is True
