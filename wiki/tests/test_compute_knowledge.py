"""test_compute_knowledge.py — compute_knowledge.py 幂等性测试。

覆盖：
  - snapshot_body 字段剥离
  - 内容与上次一致时跳过写入（latest + timeline 都不动）
  - 内容真变化时正常写入
  - 跨秒后 generated 不同但仍判定为 unchanged
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import time
import subprocess
from pathlib import Path

SCRIPTS = Path(__file__).parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
from compute_knowledge import snapshot_body, snapshot_key


# ── snapshot_body / snapshot_key ────────────────────────────────────────────

def test_snapshot_body_strips_generated():
    snap = {"K": 100, "page_count": 5, "generated": "2026-01-01T00:00:00Z"}
    body = snapshot_body(snap)
    assert "generated" not in body
    assert body == {"K": 100, "page_count": 5}


def test_snapshot_body_handles_missing_generated():
    snap = {"K": 100}
    assert snapshot_body(snap) == {"K": 100}


def test_snapshot_key_extracts_date():
    assert snapshot_key({"generated": "2026-06-01T12:34:56Z"}) == "2026-06-01"
    assert snapshot_key({}) == ""


# ── 端到端幂等性（通过子进程跑真实脚本）────────────────────────────────────

def _make_minimal_wiki(tmp: Path) -> Path:
    """构造最小可用的 wiki 结构供 compute_knowledge 跑通。返回 wiki_root。"""
    wiki = tmp / "wiki"
    pages = wiki / "docs" / "wiki" / "pages" / "te"
    pages.mkdir(parents=True)
    data = wiki / "docs" / "wiki" / "data"
    data.mkdir(parents=True)

    # 写两个最小页面
    (pages / "test1.md").write_text(
        "---\nid: test1\ntype: concept\nlabel: T1\nquality: standard\n---\n正文内容",
        encoding="utf-8")
    (pages / "test2.md").write_text(
        "---\nid: test2\ntype: concept\nlabel: T2\nquality: featured\n---\n另一页",
        encoding="utf-8")

    # 写最小 pages.json（compute_knowledge 需要它）
    pages_json = {
        "_schema_version": 2,
        "pages": {
            "test1": {"type": "concept", "label": "T1", "quality": "standard",
                      "total_bytes": 100, "total_refs": 0},
            "test2": {"type": "concept", "label": "T2", "quality": "featured",
                      "total_bytes": 200, "total_refs": 1},
        },
        "alias_index": {"test1": "test1", "test2": "test2", "T1": "test1", "T2": "test2"},
        "page_count": 2,
        "generated": "2026-01-01T00:00:00Z",
    }
    (wiki / "docs" / "wiki" / "pages.json").write_text(
        json.dumps(pages_json, ensure_ascii=False), encoding="utf-8")

    return wiki


def _run_compute(wiki: Path) -> subprocess.CompletedProcess:
    """在 wiki 根目录下跑 compute_knowledge.py。"""
    env = os.environ.copy()
    env["WIKI_ROOT"] = str(wiki)
    return subprocess.run(
        ["python3", str(SCRIPTS / "compute_knowledge.py")],
        capture_output=True, text=True, env=env, cwd=str(wiki))


def test_compute_knowledge_initial_write():
    """空 timeline → 第一次跑写入两个文件。"""
    with tempfile.TemporaryDirectory() as tmp:
        wiki = _make_minimal_wiki(Path(tmp))
        latest = wiki / "docs" / "wiki" / "data" / "knowledge_latest.json"
        timeline = wiki / "docs" / "wiki" / "data" / "knowledge_timeline.jsonl"

        result = _run_compute(wiki)
        assert result.returncode == 0, f"stderr: {result.stderr}"
        assert latest.exists()
        assert timeline.exists()
        snap = json.loads(latest.read_text())
        assert snap["page_count"] == 2
        assert "generated" in snap


def test_compute_knowledge_skip_when_unchanged():
    """两次连续跑：第二次内容一致 → 跳过，两个文件 mtime 不变。"""
    with tempfile.TemporaryDirectory() as tmp:
        wiki = _make_minimal_wiki(Path(tmp))
        latest = wiki / "docs" / "wiki" / "data" / "knowledge_latest.json"
        timeline = wiki / "docs" / "wiki" / "data" / "knowledge_timeline.jsonl"

        _run_compute(wiki)
        mtime_latest = latest.stat().st_mtime
        mtime_timeline = timeline.stat().st_mtime
        time.sleep(1.1)  # 跨秒确保如真写入则 mtime 必然变

        result = _run_compute(wiki)
        assert "跳过写入" in result.stdout, f"应跳过: {result.stdout}"
        assert latest.stat().st_mtime == mtime_latest, "latest mtime 不该变"
        assert timeline.stat().st_mtime == mtime_timeline, "timeline mtime 不该变"


def test_compute_knowledge_writes_when_pages_change():
    """改了 pages 内容 → 触发写入。"""
    with tempfile.TemporaryDirectory() as tmp:
        wiki = _make_minimal_wiki(Path(tmp))
        latest = wiki / "docs" / "wiki" / "data" / "knowledge_latest.json"

        _run_compute(wiki)
        mtime_latest = latest.stat().st_mtime
        time.sleep(1.1)

        # 改 pages.json：增加一个 entry
        pages_json = json.loads(
            (wiki / "docs" / "wiki" / "pages.json").read_text())
        pages_json["pages"]["test3"] = {
            "type": "concept", "label": "T3", "quality": "premium",
            "total_bytes": 50, "total_refs": 0,
        }
        pages_json["page_count"] = 3
        (wiki / "docs" / "wiki" / "pages.json").write_text(
            json.dumps(pages_json, ensure_ascii=False))

        result = _run_compute(wiki)
        assert result.returncode == 0
        assert "跳过写入" not in result.stdout, "改了内容应当写入"
        assert latest.stat().st_mtime > mtime_latest


def test_compute_knowledge_timeline_no_duplicate_when_unchanged():
    """跑多次但内容不变 → timeline 不积累重复条目。"""
    with tempfile.TemporaryDirectory() as tmp:
        wiki = _make_minimal_wiki(Path(tmp))
        timeline = wiki / "docs" / "wiki" / "data" / "knowledge_timeline.jsonl"

        _run_compute(wiki)
        lines_after_1 = timeline.read_text().strip().splitlines()
        assert len(lines_after_1) == 1

        # 再跑 3 次
        for _ in range(3):
            time.sleep(1.1)
            _run_compute(wiki)

        lines_after_4 = timeline.read_text().strip().splitlines()
        assert len(lines_after_4) == 1, \
            f"timeline 不该增长：跑 4 次内容相同应仍只有 1 条，实际 {len(lines_after_4)}"
