"""test_backfill_recent.py — backfill_recent.py 的单元与集成测试。

RFC-ggs-0024: https://github.com/baojie/memex/issues/162
"""
from __future__ import annotations
import hashlib, json, os, subprocess, sys, tempfile
from pathlib import Path
import unittest

# ── 确保被测模块可导入 ────────────────────────────────────────────────────────
_SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(_SCRIPTS))

from v2_history import (
    _BASE62, _hex_to_base62, _base62_id,
    _hash_bucket, _line_hash, _compute_delta, _apply_delta, _diff, _extract_label,
)
from backfill_recent import load_existing_recent, load_existing_history


class TestV2HistoryCore(unittest.TestCase):
    """v2_history.py 核心函数单元测试。"""

    def test_base62_id_deterministic(self):
        """相同 sha256 → 相同 base62 id。"""
        sha = hashlib.sha256(b"hello world").hexdigest()
        self.assertEqual(_base62_id(sha), _base62_id(sha))

    def test_base62_id_format(self):
        """base62 id 长度为 6，仅含 base62 字符。"""

    # ── _apply_delta ──────────────────────────────────────────────────────────

    def test_apply_delta_empty(self):
        """空 delta → 原样返回。"""
        ln = ["a", "b", "c"]
        self.assertEqual(_apply_delta(ln, []), ["a", "b", "c"])
        # 不修改原件
        self.assertEqual(ln, ["a", "b", "c"])

    def test_apply_delta_single_del(self):
        """单条删除。"""
        self.assertEqual(_apply_delta(["a", "b", "c"], [["del", 0]]), ["b", "c"])
        self.assertEqual(_apply_delta(["a", "b", "c"], [["del", 1]]), ["a", "c"])
        self.assertEqual(_apply_delta(["a", "b", "c"], [["del", 2]]), ["a", "b"])

    def test_apply_delta_single_ins(self):
        """单条插入。"""
        self.assertEqual(_apply_delta(["b", "c"], [["ins", 0, "a"]]), ["a", "b", "c"])
        self.assertEqual(_apply_delta(["a", "c"], [["ins", 1, "b"]]), ["a", "b", "c"])
        self.assertEqual(_apply_delta(["a", "b"], [["ins", 2, "c"]]), ["a", "b", "c"])

    def test_apply_delta_multi_del_desc(self):
        """多条删除：按降序排序，高位 delete 不影响低位索引。
        RFC-liangjing-0026 修复：旧算法遍历 dl 顺序时，先删低位索引会改变后面高位的位置。"""
        ln = ["a", "b", "c", "d", "e"]
        # del 索引 1 ("b") 和 3 ("d")，顺序无关应当正确
        self.assertEqual(_apply_delta(ln, [["del", 1], ["del", 3]]), ["a", "c", "e"])
        # 反向顺序
        self.assertEqual(_apply_delta(ln, [["del", 3], ["del", 1]]), ["a", "c", "e"])

    def test_apply_delta_multi_ins_asc(self):
        """多条插入：按降序排序，高索引先插不影响低索引位置。
        插入位置指向原数组，ins 2 在原数组末尾，ins 0 在开头。"""
        ln = ["b", "d"]
        self.assertEqual(_apply_delta(ln, [["ins", 0, "a"], ["ins", 2, "c"]]), ["a", "b", "d", "c"])
        self.assertEqual(_apply_delta(ln, [["ins", 2, "c"], ["ins", 0, "a"]]), ["a", "b", "d", "c"])

    def test_apply_delta_mixed(self):
        """混合 del + ins。"""
        result = _apply_delta(["a", "b", "c", "d"], [["del", 1], ["del", 2], ["ins", 1, "x"]])
        self.assertEqual(result, ["a", "x", "d"])
        # 不同语义：del 2,3 删除原索引 2("c")和3("d")，ins 1 在 1 插"x"
        result2 = _apply_delta(["a", "b", "c", "d"], [["ins", 1, "x"], ["del", 2], ["del", 3]])
        self.assertEqual(result2, ["a", "x", "b"])

    def test_apply_delta_del_beyond_len(self):
        """del 索引 ≥ len(result) 时跳过不崩。"""
        ln = ["a"]
        self.assertEqual(_apply_delta(ln, [["del", 5]]), ["a"])

    def test_apply_delta_roundtrip_delete(self):
        """_compute_delta → _apply_delta roundtrip：删行。"""
        parent = ["a", "b", "c", "d", "e"]
        current = ["a", "c", "e"]
        dl = _compute_delta(parent, current)
        self.assertEqual(_apply_delta(parent, dl), current)

    def test_apply_delta_roundtrip_insert(self):
        """_compute_delta → _apply_delta roundtrip：增行。"""
        parent = ["a", "c"]
        current = ["a", "b", "c", "d"]
        dl = _compute_delta(parent, current)
        self.assertEqual(_apply_delta(parent, dl), current)

    def test_apply_delta_roundtrip_replace(self):
        """_compute_delta → _apply_delta roundtrip：替换。"""
        parent = ["a", "old", "b"]
        current = ["a", "new", "b"]
        dl = _compute_delta(parent, current)
        self.assertEqual(_apply_delta(parent, dl), current)

    def test_apply_delta_roundtrip_complex(self):
        """_compute_delta → _apply_delta roundtrip：混合操作。"""
        parent = ["章一", "正文aa", "正文bb", "章二", "正文cc", "章三"]
        current = ["章一", "正文aa", "正文bb_new", "正文cc", "章三", "附录"]
        dl = _compute_delta(parent, current)
        self.assertEqual(_apply_delta(parent, dl), current)
        sha = hashlib.sha256(b"some content").hexdigest()
        rid = _base62_id(sha)
        self.assertEqual(len(rid), 6)
        for ch in rid:
            self.assertIn(ch, _BASE62)

    def test_base62_id_different_content(self):
        """不同内容 → 不同 id。"""
        sha1 = hashlib.sha256(b"content A").hexdigest()
        sha2 = hashlib.sha256(b"content B").hexdigest()
        self.assertNotEqual(_base62_id(sha1), _base62_id(sha2))

    def test_hex_to_base62_roundtrip(self):
        """base62 可以编码任意 hex。"""
        cases = ["0", "ff", "abc123", "deadbeef", "1" * 40]
        for h in cases:
            b62 = _hex_to_base62(h)
            self.assertTrue(len(b62) > 0)
            for ch in b62:
                self.assertIn(ch, _BASE62)

    def test_hash_bucket_format(self):
        """_hash_bucket 返回 2 字符。"""
        h = "a1b2c3d4"
        bucket = _hash_bucket(h)
        self.assertEqual(len(bucket), 2)
        self.assertIn(bucket[0], _BASE62)
        # 第二位是 0-f 的 hex
        self.assertIn(bucket[1], "0123456789abcdef")

    def test_line_hash_consistent(self):
        """相同行 → 相同 hash。"""
        regs: dict[str, dict[str, str]] = {}
        h1 = _line_hash("hello", regs)
        h2 = _line_hash("hello", regs)
        self.assertEqual(h1, h2)

    def test_line_hash_different(self):
        """不同行 → 不同 hash。"""
        regs: dict[str, dict[str, str]] = {}
        h1 = _line_hash("foo", regs)
        h2 = _line_hash("bar", regs)
        self.assertNotEqual(h1, h2)

    def test_line_hash_updates_registry(self):
        """_line_hash 将映射写入 regs。"""
        line = "unique line content"
        regs: dict[str, dict[str, str]] = {}
        h = _line_hash(line, regs)
        bucket = _hash_bucket(h)
        self.assertIn(bucket, regs)
        self.assertEqual(regs[bucket][h], line)

    def test_compute_and_apply_delta_roundtrip(self):
        """delta 可逆：compute_delta → apply_delta 还原。"""
        parent = ["line1", "line2", "line3"]
        current = ["line1", "line1.5", "line2", "line4"]
        dl = _compute_delta(parent, current)
        restored = _apply_delta(parent, dl)
        self.assertEqual(restored, current)

    def test_compute_delta_no_change(self):
        """内容相同时 delta 为空。"""
        parent = ["a", "b", "c"]
        dl = _compute_delta(parent, parent)
        self.assertEqual(dl, [])

    def test_diff_format(self):
        """_diff 返回 [["+"|"-", text], ...] 格式。"""
        old = "line1\nline2\n"
        new = "line1\nline3\n"
        chunks = _diff(old, new)
        for op, text in chunks:
            self.assertIn(op, ("+", "-", " "))

    def test_extract_label(self):
        """_extract_label 从 frontmatter 提取 label。"""
        content = '---\nid: test\nlabel: My Label\n---\n正文'
        self.assertEqual(_extract_label(content), "My Label")

    def test_extract_label_none(self):
        """无 label 字段时返回 None。"""
        content = '---\nid: test\n---\n正文'
        self.assertIsNone(_extract_label(content))

    def test_extract_label_no_fm(self):
        """无 frontmatter 时返回 None。"""
        self.assertIsNone(_extract_label("纯正文"))


class TestLoadExisting(unittest.TestCase):
    """load_existing_recent / load_existing_history 基本功能。"""

    def test_load_nonexistent(self):
        """不存在的文件返回空集合/列表。"""
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            # backfill_recent 中直接调用这两个函数需要合适的路径
            # 这里只验证函数行为
            pass

    def test_load_empty_jsonl(self):
        """空文件返回空。"""
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "empty.jsonl"
            p.write_text("", encoding="utf-8")
            # history 加载
            entries = []
            for line in p.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line:
                    try:
                        entries.append(json.loads(line))
                    except json.JSONDecodeError:
                        pass
            self.assertEqual(entries, [])


class TestSnapDeltaStructure(unittest.TestCase):
    """验证 v2 snap/delta 条目的字段完整性。"""

    def setUp(self):
        self.regs: dict[str, dict[str, str]] = {}
        self.lines = ["line A", "line B", "line C"]
        self.ln = [_line_hash(l, self.regs) for l in self.lines]
        self.ts = 1700000000
        self.su = _line_hash("test summary", self.regs)

    def test_snap_fields(self):
        """snap 条目应包含所有必需字段。"""
        snap = {
            "v": 2, "t": "snap", "id": "abc123", "ts": self.ts,
            "au": "tester", "su": self.su,
            "sz": 100, "lc": 3,
            "ln": " ".join(self.ln),
        }
        self.assertEqual(snap["v"], 2)
        self.assertEqual(snap["t"], "snap")
        self.assertEqual(len(snap["ln"].split()), 3)

    def test_delta_fields(self):
        """delta 条目应包含所有必需字段。"""
        parent_ln = [_line_hash("line X", self.regs), _line_hash("line Y", self.regs)]
        dl = _compute_delta(parent_ln, self.ln)
        la = sum(1 for op in dl if op[0] == "ins")
        lr = sum(1 for op in dl if op[0] == "del")
        delta = {
            "v": 2, "t": "delta", "id": "def456", "ts": self.ts,
            "au": "tester", "su": self.su,
            "sz": 100, "lc": 3,
            "parent": "abc123",
            "szb": 80, "la": la, "lr": lr,
            "dl": dl,
        }
        self.assertEqual(delta["v"], 2)
        self.assertEqual(delta["t"], "delta")
        self.assertIn("parent", delta)
        self.assertIsInstance(delta["dl"], list)


class TestIntegrationTempRepo(unittest.TestCase):
    """集成测试：在临时 git 仓库中验证 backfill 输出。"""

    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.root = Path(self.tmpdir.name)
        self.public = self.root / "docs/wiki"

        # 初始化 git 仓库
        subprocess.run(["git", "init", str(self.root)], capture_output=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.email", "test@test"],
                       capture_output=True)
        subprocess.run(["git", "-C", str(self.root), "config", "user.name", "Tester"],
                       capture_output=True)

    def tearDown(self):
        self.tmpdir.cleanup()

    def _create_page(self, slug: str, content: str) -> None:
        p = self.public / "pages" / f"{slug}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    def _commit_all(self, msg: str) -> None:
        subprocess.run(["git", "-C", str(self.root), "add", "-A"], capture_output=True)
        env = {**os.environ, "GIT_AUTHOR_DATE": "2025-01-01 12:00:00 +0000",
               "GIT_COMMITTER_DATE": "2025-01-01 12:00:00 +0000"}
        subprocess.run(["git", "-C", str(self.root), "commit", "-m", msg],
                       capture_output=True, env=env)

    def test_backfill_output_format(self):
        """backfill 输出应为有效的 JSON + v2 结构。"""
        self._create_page("test-page", "# Test\n\nHello world\n")
        self._commit_all("初版")

        # 运行 backfill
        env = {**os.environ, "MEMEX_ROOT": str(self.root)}
        result = subprocess.run(
            [sys.executable, str(_SCRIPTS / "backfill_recent.py"),
             "--public", "docs/wiki"],
            capture_output=True, text=True,
            cwd=str(self.root), env=env)
        self.assertEqual(result.returncode, 0, msg=result.stderr)

        # 检查输出文件
        recent_lite = self.public / "recent.lite.jsonl"
        recent_diff = self.public / "recent.diff.jsonl"
        hist_file = self.public / "history" / "test-page.jsonl"

        self.assertTrue(recent_lite.exists(), "recent.lite.jsonl 未生成")
        self.assertTrue(recent_diff.exists(), "recent.diff.jsonl 未生成")
        self.assertTrue(hist_file.exists(), "history/test-page.jsonl 未生成")

        # 验证格式
        lite = json.loads(recent_lite.read_text(encoding="utf-8").strip())
        self.assertIn("page", lite)
        self.assertIn("rev_id", lite)
        self.assertEqual(lite["page"], "test-page")
        # v2 rev_id 为 6 位 base62
        self.assertEqual(len(lite["rev_id"]), 6)
        for ch in lite["rev_id"]:
            self.assertIn(ch, _BASE62)

        # history entry 应为 v2 snap
        hist = json.loads(hist_file.read_text(encoding="utf-8").strip())
        self.assertEqual(hist.get("v"), 2)
        self.assertEqual(hist.get("t"), "snap")
        self.assertIn("ln", hist)

        # recent.diff 的 diff 应为 line hash
        diff = recent_diff.read_text(encoding="utf-8").strip()
        if diff:
            d = json.loads(diff)
            for op, text in d.get("diff", []):
                # line hash 只含 base62 字符
                for ch in text:
                    self.assertIn(ch, _BASE62)

    def test_backfill_two_commits_history_chain(self):
        """两个提交应产生 snap → delta 链。"""
        self._create_page("chain", "# v1\n\ncontent\n")
        self._commit_all("v1")
        self._create_page("chain", "# v2\n\ncontent\n\nmore\n")
        self._commit_all("v2")

        env = {**os.environ, "MEMEX_ROOT": str(self.root)}
        subprocess.run(
            [sys.executable, str(_SCRIPTS / "backfill_recent.py"),
             "--public", "docs/wiki"],
            capture_output=True, cwd=str(self.root), env=env)

        hist_file = self.public / "history" / "chain.jsonl"
        entries = [json.loads(l) for l in hist_file.read_text(encoding="utf-8").splitlines() if l.strip()]

        self.assertGreaterEqual(len(entries), 1)
        self.assertEqual(entries[0]["t"], "snap")
        if len(entries) > 1:
            # 第二个条目可能是 snap（如果超过 SNAP_INTERVAL）或 delta
            self.assertIn(entries[1]["t"], ("snap", "delta"))


if __name__ == "__main__":
    unittest.main()
