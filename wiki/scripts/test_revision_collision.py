#!/usr/bin/env python3
"""test_revision_collision.py — RFC-memex-0035 回归测试。

验证 record_revision.py 在 revert（A→B→A）场景下不会产生重复 rev_id，
而是生成 ``<base>.2`` 形态的唯一 ID。

运行：
    python3 wiki/scripts/test_revision_collision.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
RECORD = SCRIPT_DIR / "record_revision.py"


def _record(public: Path, page: str, content: str, summary: str, ts: str) -> str:
    """写入页面 content，运行 record_revision.py，返回最后一条 recent.lite 的 rev_id。"""
    page_file = public / "pages" / f"{page}.md"
    page_file.parent.mkdir(parents=True, exist_ok=True)
    page_file.write_text(content, encoding="utf-8")
    result = subprocess.run(
        ["python3", str(RECORD), page,
         "--public", str(public),
         "--author", "tester",
         "--summary", summary,
         "--timestamp", ts],
        capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"record_revision failed: {result.stderr}")
    last = json.loads(
        (public / "recent.lite.jsonl").read_text().splitlines()[-1])
    return last["rev_id"]


def _read_jsonl(p: Path) -> list[dict]:
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def _history_ids(public: Path, page: str) -> list[str]:
    """从 history/<bucket>/<page>.jsonl 读所有 id（按 bucket 推断目录）。"""
    bucket = page[:2].lower() if len(page) >= 2 else page[0].lower()
    candidates = list((public / "history").glob(f"*/{page}.jsonl"))
    if not candidates:
        return []
    return [e.get("id") for e in _read_jsonl(candidates[0])]


def test_revert_creates_unique_rev_id():
    """A → B → A：第三次写入应当产生 <base>.2，而非重复第一次的 rev_id。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        # record_revision 需要 git 仓库 + docs/wiki 结构
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        public = root / "docs" / "wiki"
        public.mkdir(parents=True)

        rid_1 = _record(public, "test", "content A\n", "v1",
                        "2026-01-01T00:00:00+00:00")
        rid_2 = _record(public, "test", "content B different\n", "v2",
                        "2026-01-02T00:00:00+00:00")
        rid_3 = _record(public, "test", "content A\n", "v3 revert",
                        "2026-01-03T00:00:00+00:00")

        # 断言
        assert rid_1 != rid_2, f"rid_1={rid_1} == rid_2={rid_2} 不该相同"
        assert rid_3 == f"{rid_1}.2", \
            f"revert 应产生 {rid_1}.2，实际 {rid_3}"

        ids = _history_ids(public, "test")
        assert len(ids) == 3, f"history 应 3 条，实际 {len(ids)}"
        assert len(set(ids)) == 3, f"history rev_id 应全唯一，实际有重复：{ids}"
        assert rid_1 in ids and rid_2 in ids and rid_3 in ids, \
            f"history 应含三个 id，实际 {ids}"

        # recent.diff.jsonl 每条 rev_id 唯一
        diff_ids = [e["rev_id"] for e in _read_jsonl(public / "recent.diff.jsonl")]
        assert len(diff_ids) == len(set(diff_ids)), \
            f"recent.diff 应全唯一，实际 {diff_ids}"

        print(f"✓ test_revert_creates_unique_rev_id passed")
        print(f"  rid_1={rid_1}  rid_2={rid_2}  rid_3={rid_3}")


def test_multi_revert_increments_suffix():
    """A → B → A → C → A：每次 revert 后缀递增。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        public = root / "docs" / "wiki"
        public.mkdir(parents=True)

        rid_1 = _record(public, "test", "A\n", "v1", "2026-01-01T00:00:00+00:00")
        _record(public, "test", "B\n", "v2", "2026-01-02T00:00:00+00:00")
        rid_3 = _record(public, "test", "A\n", "v3", "2026-01-03T00:00:00+00:00")
        _record(public, "test", "C\n", "v4", "2026-01-04T00:00:00+00:00")
        rid_5 = _record(public, "test", "A\n", "v5", "2026-01-05T00:00:00+00:00")

        assert rid_3 == f"{rid_1}.2", f"第一次 revert 应为 {rid_1}.2，实际 {rid_3}"
        assert rid_5 == f"{rid_1}.3", f"第二次 revert 应为 {rid_1}.3，实际 {rid_5}"

        ids = _history_ids(public, "test")
        assert len(set(ids)) == len(ids), f"全部唯一，实际 {ids}"

        print(f"✓ test_multi_revert_increments_suffix passed")
        print(f"  ids={ids}")


def test_consecutive_same_content_skipped():
    """A → A（连续相同）：第二次应被 dedup 跳过，rev_id 不变。"""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        subprocess.run(["git", "init", "-q"], cwd=root, check=True)
        public = root / "docs" / "wiki"
        public.mkdir(parents=True)

        rid_1 = _record(public, "test", "A\n", "v1", "2026-01-01T00:00:00+00:00")

        # 第二次写相同内容
        page_file = public / "pages" / "test.md"
        page_file.write_text("A\n", encoding="utf-8")
        result = subprocess.run(
            ["python3", str(RECORD), "test",
             "--public", str(public),
             "--author", "tester",
             "--summary", "v1-dup",
             "--timestamp", "2026-01-02T00:00:00+00:00"],
            capture_output=True, text=True)
        assert "内容与 latest 相同" in result.stdout, \
            f"应触发 dedup 跳过，实际输出 {result.stdout}"

        ids = _history_ids(public, "test")
        assert ids == [rid_1], f"history 应只有 1 条，实际 {ids}"

        print(f"✓ test_consecutive_same_content_skipped passed")


if __name__ == "__main__":
    try:
        test_revert_creates_unique_rev_id()
        test_multi_revert_increments_suffix()
        test_consecutive_same_content_skipped()
        print("\n✓ 所有测试通过")
    except AssertionError as e:
        print(f"\n✗ 测试失败: {e}")
        sys.exit(1)
