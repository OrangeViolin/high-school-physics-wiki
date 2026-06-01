"""test_build_fts_index.py — build_fts_index.py 回归测试。

聚焦 RFC-memex-0039 修复：
  1. 双卷 wiki 的章节去重键使用 pn_prefix（而非 int chapter），避免跨卷碰撞
  2. 排序键以 pn_prefix 优先，保证 (vol1-ch1, vol1-ch2, vol2-ch1, vol2-ch2) 顺序
  3. 单卷 wiki 行为不变（向后兼容）
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parent.parent / "scripts" / "build_fts_index.py"


def _make_wiki(root: Path, chapters: list[dict], pn_format: str | None = None) -> None:
    """构造最小 wiki 结构：local/config/srh1.config.json + docs/wiki/pages/。

    每个 chapter dict:
      {
        "filename": "001-vol1-ch1.md",
        "fm": {"id": "...", "type": "chapter", "chapter": 1,
               "chapter_title": "...", "pn_prefix": "1-001"},
        "paragraphs": [("1-001-001", "正文一"), ("1-001-002", "正文二")],
      }
    """
    pages = root / "docs" / "wiki" / "pages"
    pages.mkdir(parents=True)
    cfg_dir = root / "local" / "config"
    cfg_dir.mkdir(parents=True)
    (cfg_dir / "srh1.config.json").write_text(json.dumps({
        "pagesDir": "docs/wiki/pages",
        "outputPath": "docs/wiki/data/fts-index.json",
        "pageType": "chapter",
        "chapterNumField": "chapter_num",
        "chapterTitleField": "chapter_title",
        "idField": "id",
        "paragraphJoin": " ",
        "pnFormat": pn_format or "{chapter_num:03d}-{pn_counter:03d}",
    }, ensure_ascii=False), encoding="utf-8")

    for ch in chapters:
        fm_lines = ["---"]
        for k, v in ch["fm"].items():
            if isinstance(v, str):
                fm_lines.append(f'{k}: "{v}"')
            else:
                fm_lines.append(f'{k}: {v}')
        fm_lines.append("---")
        body = "\n".join(f"[{pn}] {text}" for pn, text in ch["paragraphs"])
        (pages / ch["filename"]).write_text(
            "\n".join(fm_lines) + "\n\n" + body + "\n",
            encoding="utf-8",
        )


def _run_build(wiki_root: Path) -> dict:
    """运行 build_fts_index 并返回输出索引 JSON。"""
    result = subprocess.run(
        [sys.executable, str(SCRIPT), str(wiki_root)],
        capture_output=True, text=True, cwd=str(wiki_root),
    )
    assert result.returncode == 0, f"build failed: {result.stderr}"
    out = wiki_root / "docs" / "wiki" / "data" / "fts-index.json"
    assert out.exists(), f"output not produced: stdout={result.stdout!r}"
    return json.loads(out.read_text(encoding="utf-8"))


# ============================================================
# RFC-memex-0039: 双卷去重
# ============================================================

def test_two_volumes_no_dedup_collision(tmp_path):
    """双卷 wiki：两卷各 3 章、章号 1-3 重叠 → 输出应保留全部 6 章。

    修复前：seen 用 int chapter_num，1/2/3 跨卷碰撞 → 仅 3 章保留。
    修复后：seen 用 pn_prefix（1-001 / 2-001）字符串，无碰撞。
    """
    chapters = []
    for vol in (1, 2):
        for ch in (1, 2, 3):
            chapters.append({
                "filename": f"v{vol}-c{ch}.md",
                "fm": {
                    "id": f"v{vol}-c{ch}",
                    "type": "chapter",
                    "chapter": ch,
                    "chapter_title": f"卷{vol}第{ch}章",
                    "pn_prefix": f"{vol}-{ch:03d}",
                },
                "paragraphs": [
                    (f"{vol}-{ch:03d}-001", f"卷{vol}第{ch}章第一段正文"),
                    (f"{vol}-{ch:03d}-002", f"卷{vol}第{ch}章第二段正文"),
                ],
            })
    # 三段 PN 需要 3 段 pnFormat（避免默认 [A-Za-z0-9]+-\d{3} 截断卷号）
    _make_wiki(tmp_path, chapters, pn_format="{vol}-{ch:03d}-{ppp:03d}")
    index = _run_build(tmp_path)

    assert len(index["chapters"]) == 6, \
        f"双卷各 3 章应保留全部 6 章，实际 {len(index['chapters'])}"
    # 段落数 = 6 章 × 2 段 = 12
    assert len(index["entries"]) == 12, \
        f"段落总数应为 12，实际 {len(index['entries'])}"


def test_two_volumes_sort_order(tmp_path):
    """双卷排序：vol1-ch1, vol1-ch2, vol2-ch1, vol2-ch2 顺序。

    修复前：sort by int chapter → vol1-ch1 与 vol2-ch1 排序键相同，顺序不稳定。
    修复后：sort by (pn_prefix, seq) → 卷内章序正确，卷间也有序。
    """
    chapters = []
    # 故意以乱序写入磁盘
    for vol, ch in [(2, 2), (1, 1), (2, 1), (1, 2)]:
        chapters.append({
            "filename": f"v{vol}-c{ch}.md",
            "fm": {
                "id": f"v{vol}-c{ch}",
                "type": "chapter",
                "chapter": ch,
                "chapter_title": f"卷{vol}第{ch}章",
                "pn_prefix": f"{vol}-{ch:03d}",
            },
            "paragraphs": [(f"{vol}-{ch:03d}-001", f"卷{vol}章{ch}")],
        })
    _make_wiki(tmp_path, chapters, pn_format="{vol}-{ch:03d}-{ppp:03d}")
    index = _run_build(tmp_path)

    titles = [c["t"] for c in index["chapters"]]
    assert titles == ["卷1第1章", "卷1第2章", "卷2第1章", "卷2第2章"], \
        f"排序错误：{titles}"


# ============================================================
# 向后兼容：单卷 standard 方案
# ============================================================

def test_single_volume_standard_unchanged(tmp_path):
    """单卷 standard 方案：pn_prefix 也存在（NNN），不影响去重与排序。"""
    chapters = [
        {
            "filename": f"c{ch}.md",
            "fm": {
                "id": f"c{ch}",
                "type": "chapter",
                "chapter": ch,
                "chapter_title": f"第{ch}章",
                "pn_prefix": f"{ch:03d}",
            },
            "paragraphs": [(f"{ch:03d}-001", f"第{ch}章正文")],
        }
        for ch in (3, 1, 2)  # 乱序
    ]
    _make_wiki(tmp_path, chapters)
    index = _run_build(tmp_path)

    titles = [c["t"] for c in index["chapters"]]
    assert titles == ["第1章", "第2章", "第3章"], f"单卷排序：{titles}"
    assert len(index["entries"]) == 3


def test_no_pn_prefix_fallback_to_seq(tmp_path):
    """无 pn_prefix 时回退按 chapter int 去重（兼容旧 wiki 结构）。"""
    chapters = []
    for ch in (1, 2, 3):
        chapters.append({
            "filename": f"c{ch}.md",
            "fm": {
                "id": f"c{ch}",
                "type": "chapter",
                "chapter": ch,
                "chapter_title": f"第{ch}章",
                # 故意不给 pn_prefix
            },
            "paragraphs": [(f"{ch:03d}-001", f"第{ch}章")],
        })
    # 添加重复章号文件（同章重复出现）
    chapters.append({
        "filename": "c1-dup.md",
        "fm": {
            "id": "c1-dup",
            "type": "chapter",
            "chapter": 1,
            "chapter_title": "第1章重复",
        },
        "paragraphs": [("001-099", "重复段")],
    })
    _make_wiki(tmp_path, chapters)
    index = _run_build(tmp_path)

    # 无 pn_prefix → 回退 int 去重 → 章 1 重复仅保留首个
    assert len(index["chapters"]) == 3
