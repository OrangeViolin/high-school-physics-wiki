#!/usr/bin/env python3
"""test_check_size_loss.py — check_size_loss.py 单元测试。

运行：
    python3 wiki/scripts/butler/test_check_size_loss.py
    python3 -m pytest wiki/scripts/butler/test_check_size_loss.py -v
"""
from __future__ import annotations

import json
import sys
import tempfile
import textwrap
from pathlib import Path
from unittest.mock import patch

# 确保 check_size_loss 和 page_utils 可导入
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_size_loss as csl


# ── 辅助函数 ─────────────────────────────────────────────────────────────────

def make_history(tmp: Path, slug: str, entries: list[dict],
                 bucket: str | None = None) -> Path:
    """在 tmp/history/ 下写入 JSONL history 文件，可指定分桶子目录。"""
    hist_dir = tmp / 'history'
    if bucket:
        hist_dir = hist_dir / bucket
    hist_dir.mkdir(parents=True, exist_ok=True)
    h_file = hist_dir / f'{slug}.jsonl'
    h_file.write_text('\n'.join(json.dumps(e, ensure_ascii=False) for e in entries),
                      encoding='utf-8')
    return tmp / 'history'


def make_page(tmp: Path, slug: str, content: str,
              bucket: str | None = None) -> Path:
    """在 tmp/pages/ 下写入页面文件，可指定分桶子目录。"""
    pages_dir = tmp / 'pages'
    if bucket:
        pages_dir = pages_dir / bucket
    pages_dir.mkdir(parents=True, exist_ok=True)
    (pages_dir / f'{slug}.md').write_text(content, encoding='utf-8')
    return tmp / 'pages'


# ── _rev_size / _rev_summary 兼容性 ──────────────────────────────────────────

def test_rev_size_v2():
    assert csl._rev_size({'sz': 1234}) == 1234

def test_rev_size_v1():
    assert csl._rev_size({'size': 1234}) == 1234

def test_rev_size_v2_priority():
    assert csl._rev_size({'sz': 100, 'size': 200}) == 100

def test_rev_size_missing():
    assert csl._rev_size({}) == 0

def test_rev_summary_v2():
    assert csl._rev_summary({'su': 'enrich: 内在价值'}) == 'enrich: 内在价值'

def test_rev_summary_v1():
    assert csl._rev_summary({'summary': 'edit: page'}) == 'edit: page'

def test_rev_summary_missing():
    assert csl._rev_summary({}) == ''


# ── find_history_file ─────────────────────────────────────────────────────────

def test_find_history_flat():
    with tempfile.TemporaryDirectory() as d:
        hist_dir = make_history(Path(d), '内在价值', [{'sz': 100}])
        result = csl.find_history_file('内在价值', hist_dir)
        assert result is not None
        assert result.name == '内在价值.jsonl'

def test_find_history_bucketed():
    with tempfile.TemporaryDirectory() as d:
        hist_dir = make_history(Path(d), '内在价值', [{'sz': 100}], bucket='ne')
        result = csl.find_history_file('内在价值', hist_dir)
        assert result is not None
        assert result.name == '内在价值.jsonl'

def test_find_history_missing():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'history').mkdir()
        result = csl.find_history_file('不存在页面', Path(d) / 'history')
        assert result is None


# ── extract_sections / extract_fm_fields ─────────────────────────────────────

def test_extract_sections_basic():
    content = '## 参考文献\n正文\n## 生平'
    assert csl.extract_sections(content) == {'## 参考文献', '## 生平'}

def test_extract_sections_empty():
    assert csl.extract_sections('没有标题') == set()

def test_extract_fm_fields():
    content = '---\nid: test\nsources: [a]\n---\n正文'
    fields = csl.extract_fm_fields(content)
    assert 'id:' in fields
    assert 'sources:' in fields

def test_extract_fm_fields_no_fm():
    assert csl.extract_fm_fields('纯正文，无 frontmatter') == set()


# ── read_last_revision ────────────────────────────────────────────────────────

def test_read_last_revision_v2():
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / 'page.jsonl'
        h.write_text('{"sz":100}\n{"sz":200}\n', encoding='utf-8')
        rev = csl.read_last_revision(h)
        assert rev == {'sz': 200}

def test_read_last_revision_empty():
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / 'page.jsonl'
        h.write_text('', encoding='utf-8')
        assert csl.read_last_revision(h) is None

def test_read_last_revision_bad_json():
    with tempfile.TemporaryDirectory() as d:
        h = Path(d) / 'page.jsonl'
        h.write_text('{bad json}\n', encoding='utf-8')
        assert csl.read_last_revision(h) is None


# ── check() 端到端 ────────────────────────────────────────────────────────────

OLD_CONTENT = textwrap.dedent("""\
    ---
    id: test-page
    type: concept
    label: 测试页
    ---

    ## 简介

    这是原始内容，共有足够多的文字来触发字数检测。
    这是原始内容，共有足够多的文字来触发字数检测。

    ## 参考文献

    - 参考资料一
""")

NEW_CONTENT_SAFE = OLD_CONTENT  # 内容不变

NEW_CONTENT_SECTION_LOST = textwrap.dedent("""\
    ---
    id: test-page
    type: concept
    label: 测试页
    ---

    ## 简介

    这是原始内容，共有足够多的文字来触发字数检测。
    这是原始内容，共有足够多的文字来触发字数检测。
""")  # 删掉了 ## 参考文献

NEW_CONTENT_SIZE_CRITICAL = "---\nid: test-page\ntype: concept\nlabel: 测试页\n---\n\n极短。\n"


def _run_check(slug: str, hist_entries: list[dict], old_content: str,
               new_content: str, threshold: float = 0.20,
               bucket: str | None = None) -> tuple[int, dict]:
    """在临时目录中构造环境并运行 check()，返回 (exit_code, result_json)。"""
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        hist_dir  = make_history(tmp, slug, hist_entries, bucket=bucket)
        pages_dir = make_page(tmp, slug, new_content, bucket=bucket)

        with (
            patch('check_size_loss.get_wiki_root', return_value=tmp),
            patch('check_size_loss.get_history',   return_value=hist_dir),
            patch('check_size_loss.get_pages',      return_value=pages_dir),
            patch('check_size_loss.read_git_previous', return_value=old_content),
        ):
            captured = []
            original_print = __builtins__['print'] if isinstance(__builtins__, dict) else print

            import io, contextlib
            stdout_buf = io.StringIO()
            with contextlib.redirect_stdout(stdout_buf):
                rc = csl.check(slug, threshold, quiet=False)

            out = stdout_buf.getvalue().strip()
            result = json.loads(out) if out else {}
            return rc, result


def test_check_no_history():
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        (tmp / 'history').mkdir()
        (tmp / 'pages').mkdir()
        with (
            patch('check_size_loss.get_wiki_root', return_value=tmp),
            patch('check_size_loss.get_history',   return_value=tmp / 'history'),
            patch('check_size_loss.get_pages',      return_value=tmp / 'pages'),
        ):
            import io, contextlib
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = csl.check('不存在页面', 0.20, quiet=False)
            assert rc == 0
            assert json.loads(buf.getvalue())['reason'] == 'no_history'


def test_check_safe():
    slug = 'test-safe'
    old_size = len(OLD_CONTENT.encode('utf-8'))
    rc, result = _run_check(slug, [{'sz': old_size}], OLD_CONTENT, NEW_CONTENT_SAFE)
    assert rc == 0
    assert result['verdict'] == 'safe'


def test_check_critical_section_lost():
    slug = 'test-section'
    old_size = len(OLD_CONTENT.encode('utf-8'))
    rc, result = _run_check(slug, [{'sz': old_size}], OLD_CONTENT, NEW_CONTENT_SECTION_LOST)
    assert rc == 2
    assert result['verdict'] == 'critical'
    assert '## 参考文献' in result['lost_sections']


def test_check_critical_size():
    slug = 'test-size'
    old_size = len(OLD_CONTENT.encode('utf-8'))
    new_size = len(NEW_CONTENT_SIZE_CRITICAL.encode('utf-8'))
    rc, result = _run_check(slug, [{'sz': new_size}], OLD_CONTENT, NEW_CONTENT_SIZE_CRITICAL)
    assert rc == 2
    assert result['verdict'] == 'critical'
    assert result['loss_ratio'] >= 0.20


def test_check_warning():
    slug = 'test-warn'
    # 构造轻度缩减（15%）
    old = OLD_CONTENT * 3
    new = OLD_CONTENT * 3
    # 删掉约 15% 的字节
    cut = int(len(new.encode('utf-8')) * 0.85)
    new_trimmed = new.encode('utf-8')[:cut].decode('utf-8', errors='ignore')
    old_size = len(old.encode('utf-8'))
    new_size = len(new_trimmed.encode('utf-8'))
    rc, result = _run_check(slug, [{'sz': new_size}], old, new_trimmed)
    assert rc == 1
    assert result['verdict'] == 'warning'


def test_check_v1_compat():
    """v1 history 格式（size 字段）应正常工作。"""
    slug = 'test-v1'
    old_size = len(OLD_CONTENT.encode('utf-8'))
    rc, result = _run_check(slug, [{'size': old_size, 'summary': 'edit'}],
                            OLD_CONTENT, NEW_CONTENT_SAFE)
    assert rc == 0
    assert result['verdict'] == 'safe'


def test_check_bucketed():
    """分桶目录结构（中文 slug）应正常工作。"""
    slug = '内在价值'
    old_size = len(OLD_CONTENT.encode('utf-8'))
    rc, result = _run_check(slug, [{'sz': old_size}], OLD_CONTENT, NEW_CONTENT_SAFE,
                            bucket='ne')
    assert rc == 0
    assert result['verdict'] == 'safe'


# ── 运行 ─────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    tests = [v for k, v in list(globals().items()) if k.startswith('test_')]
    passed = failed = 0
    for t in tests:
        try:
            t()
            print(f'  ✓ {t.__name__}')
            passed += 1
        except Exception as e:
            print(f'  ✗ {t.__name__}: {e}')
            failed += 1
    print(f'\n{passed} passed, {failed} failed')
    sys.exit(0 if failed == 0 else 1)
