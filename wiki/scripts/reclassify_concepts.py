#!/usr/bin/env python3
"""
reclassify_concepts.py — 将 concept 页面按 tags 重分类为细化子类型。

ai-history 细化类型（仍保持英文 type 值）：
  theory       — 理论、定律、假说
  system       — 具体AI程序/模型（有时被误标为 concept）
  organization — 机构/实验室（有时被误标为 concept）
  era          — 历史时期/AI寒冬等

优先级（高→低，先匹配先得）：
  theory       [理论, 假说, 定律, 法则, 框架, 原理]
  system       [程序, 模型, 框架, 平台, 系统, 工具, 语言]  （需同时有具体名称特征）
  organization [实验室, 研究院, 公司, 机构, 大学, 学院]
  era          [寒冬, 春天, 时代, 纪元, 黄金期]

不迁移：已经是 person/chapter/list/overview 等非 concept 的页面。

用法：
  python3 wiki/scripts/reclassify_concepts.py [--dry-run]
"""
from __future__ import annotations
import re, json, sys, subprocess
from pathlib import Path
from collections import defaultdict
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT = get_wiki_root()
_SCRIPTS_DIR = Path(__file__).resolve().parent
PAGES_DIR = get_pages(WIKI_ROOT)
REG_PATH  = get_registry(WIKI_ROOT)
RECORD    = _SCRIPTS_DIR / "record_revision.py"

RULES: list[tuple[str, set[str]]] = [
    ("theory", {
        "定律", "假说", "原理", "法则",
        "宇宙社会学", "信息论", "复杂度理论", "计算理论",
    }),
    ("organization", {
        "实验室", "研究院", "研究所", "公司", "机构",
        "大学", "学院", "协会", "基金会",
        "Bell Labs", "MIT", "Stanford", "CMU", "DeepMind", "OpenAI",
    }),
    ("era", {
        "AI寒冬", "寒冬", "AI冬天", "黄金期", "繁荣期",
        "第一次AI寒冬", "第二次AI寒冬",
    }),
]

# description 关键词补充判断（当 tags 无法确定时）
DESC_THEORY_RE = re.compile(r'理论|定律|假说|法则|原理', re.IGNORECASE)
DESC_ORG_RE    = re.compile(r'实验室|研究院|研究所|公司|机构|大学|学院')
DESC_ERA_RE    = re.compile(r'寒冬|冬天|黄金期|繁荣期|时期|纪元|阶段')


def target_type(tags: list[str], description: str) -> str | None:
    tag_set = set(tags)
    for new_type, trigger_tags in RULES:
        if tag_set & trigger_tags:
            return new_type

    # 通过 description 补充
    if DESC_THEORY_RE.search(description):
        return "theory"
    if DESC_ORG_RE.search(description):
        return "organization"
    if DESC_ERA_RE.search(description):
        return "era"
    return None


def main():
    dry_run = "--dry-run" in sys.argv

    data  = json.loads(REG_PATH.read_text(encoding="utf-8"))
    pages = data["pages"]

    counts: dict[str, int] = defaultdict(int)
    examples: dict[str, list[str]] = defaultdict(list)

    for md in sorted(PAGES_DIR.rglob("*.md")):
        slug = md.stem
        meta = pages.get(slug, {})
        if meta.get("type") != "concept":
            continue

        tags        = meta.get("tags", [])
        description = meta.get("description", "")
        new_type    = target_type(tags, description)
        if not new_type:
            continue

        counts[new_type] += 1
        if len(examples[new_type]) < 5:
            examples[new_type].append(slug)

        if dry_run:
            continue

        text     = md.read_text(encoding="utf-8")
        new_text = re.sub(
            r'^type: concept$', f'type: {new_type}',
            text, flags=re.MULTILINE, count=1
        )
        if new_text == text:
            continue
        md.write_text(new_text, encoding="utf-8")
        subprocess.run(
            [sys.executable, str(RECORD), slug,
             "--summary", f"分类调整: concept→{new_type}",
             "--author", "butler"],
            capture_output=True, cwd=ROOT.parent,
        )

    print(f"{'[DRY RUN] ' if dry_run else ''}迁移结果：")
    total = 0
    for new_type, cnt in sorted(counts.items(), key=lambda x: -x[1]):
        total += cnt
        print(f"  {new_type:15s} {cnt:4d}  例: {', '.join(examples[new_type])}")
    print(f"  {'─'*35}")
    print(f"  {'合计':15s} {total:4d}")


if __name__ == "__main__":
    main()
