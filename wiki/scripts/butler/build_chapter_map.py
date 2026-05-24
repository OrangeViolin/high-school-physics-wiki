#!/usr/bin/env python3
"""
build_chapter_map.py — 从 wiki 语料自动生成 local/butler/chapter-map.md。

通过 local/config/butler.json 读取：
  corpus_file           语料文件路径（相对 WIKI_ROOT）
  chapter_pattern       章节标题正则（含可选捕获组 1=章节号）
  chapter_title_offset  标题行偏移，默认 1（AIMA 中标题在 CHAPTER 行之后 1 行）
  preface_pattern       前言标题正则（如 "^## Preface$"）
  preface_nnn           前言 NNN 值（如 "P01"）
  epilogue_pattern      后记标题正则（如 "^## 后记"）
  epilogue_nnn          后记 NNN 值（如 "020"）
  appendix_pattern      附录标题正则（含捕获组 1=字母，如 "^# APPENDIX ([A-Z])$"）
  nnn_map               标题→NNN 显式映射（dict，如 {"前言　耶利的问题": "P03"}）

来源: RFC-aima-0046, RFC-ggs-0013

用法：
    python3 build_chapter_map.py            # 生成 local/butler/chapter-map.md
    python3 build_chapter_map.py --dry-run  # 预览不写文件
    python3 build_chapter_map.py --wiki-root /path/to/wiki
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_local_config

# 中文数字→阿拉伯数字映射
_CHINESE_DIGITS = {
    '一': 1, '二': 2, '三': 3, '四': 4, '五': 5,
    '六': 6, '七': 7, '八': 8, '九': 9, '十': 10,
    '百': 100, '千': 1000,
}


def _parse_chinese_num(s: str) -> int | None:
    """中文数字串 → int，如 '十九' → 19；也接受纯阿拉伯数字（向后兼容）。"""
    if not s:
        return None
    s = s.strip()
    # 纯阿拉伯数字（向后兼容英文 wiki）
    try:
        return int(s)
    except ValueError:
        pass
    # 抽取连续中文数字
    m = re.search(r'[一二三四五六七八九十百千万]+', s)
    if not m:
        return None
    s = m.group(0)
    result = 0
    current = 0
    for ch in s:
        val = _CHINESE_DIGITS.get(ch)
        if val is None:
            return None
        if val >= 10:
            if current == 0:
                current = 1
            result += current * val
            current = 0
        else:
            current = val
    result += current
    return result if result > 0 else None


def _strip_title_markup(line: str) -> str:
    """去除 markdown 标题前缀和加粗标记，返回纯文本标题。"""
    title = line.strip()
    title = re.sub(r'^#+\s*', '', title)
    title = re.sub(r'^\*{1,2}(.*?)\*{1,2}$', r'\1', title)
    return title.strip()


def extract_sections(lines: list[str], config: dict) -> list[tuple[str, str, str]]:
    """
    扫描语料，返回 [(nnn, part_label, title)] 列表。
    nnn: PN 前缀（如 "P01"、"001"、"A01"）
    part_label: 人类可读部分名（如 "Preface"、"Chapter 1"、"Appendix A"）
    title: 语料章节标题文本
    """
    re_chapter = re.compile(config.get("chapter_pattern", r'^##\s+第\s*(\d+)\s*章'))
    re_preface = re.compile(config.get("preface_pattern", r'^##\s+前言')) if config.get("preface_pattern") else None
    re_epilogue = re.compile(config.get("epilogue_pattern")) if config.get("epilogue_pattern") else None
    # 附录检测：使用配置的正则，或默认检测 "# APPENDIX X" 格式
    re_appendix = re.compile(config.get("appendix_pattern", r'^# APPENDIX ([A-Z])$'))
    title_offset = int(config.get("chapter_title_offset", 1))
    preface_nnn = config.get("preface_nnn", "P01")
    epilogue_nnn = config.get("epilogue_nnn")
    nnn_map: dict[str, str] = config.get("nnn_map", {})

    sections: list[tuple[str, str, str]] = []

    for i, line in enumerate(lines):
        stripped = line.rstrip()

        # 前言（匹配优先于普通章节）
        if re_preface and re_preface.match(stripped):
            title = _strip_title_markup(stripped)
            sections.append((preface_nnn, "Preface", title))
            continue

        # 普通章节
        m = re_chapter.match(stripped)
        if m:
            title = _strip_title_markup(stripped) if title_offset == 0 else None

            # 优先使用 nnn_map 显式映射
            if title and title in nnn_map:
                sections.append((nnn_map[title], title, title))
                continue

            # 提取章节号：优先捕获组，无捕获组时从全匹配中找数字
            try:
                raw_num = m.group(1)
            except IndexError:
                raw_num = m.group(0)

            chapter_num = _parse_chinese_num(raw_num)
            if chapter_num is not None:
                nnn = f"{chapter_num:03d}"
                if title_offset > 0 and i + title_offset < len(lines):
                    title = _strip_title_markup(lines[i + title_offset])
                elif not title:
                    title = _strip_title_markup(stripped)
                sections.append((nnn, f"Chapter {chapter_num}", title))
                continue

            # 无捕获组且提取失败时，检查 nnn_map（用全匹配行文本）
            if not raw_num or (title and title in nnn_map):
                if title and title in nnn_map:
                    sections.append((nnn_map[title], title, title))
                continue

        # 后记
        if re_epilogue and re_epilogue.match(stripped):
            title = _strip_title_markup(stripped)
            nnn = epilogue_nnn or nnn_map.get(title, "EP")
            sections.append((nnn, "Epilogue", title))
            continue

        # 附录
        if re_appendix is not None:
            am = re_appendix.match(stripped)
            if am:
                letter = am.group(1)
                appendix_num = ord(letter) - ord('A') + 1
                nnn = f"A{appendix_num:02d}"
                if title_offset > 0 and i + title_offset < len(lines):
                    title = _strip_title_markup(lines[i + title_offset])
                else:
                    title = _strip_title_markup(stripped)
                sections.append((nnn, f"Appendix {letter}", title))

    return sections


def build_chapter_map(wiki_root: Path, dry_run: bool = False) -> None:
    config_path = get_local_config(wiki_root) / "butler.json"
    config: dict = json.loads(config_path.read_text()) if config_path.exists() else {}

    corpus_rel = config.get("corpus_file", "corpus/语料.md")
    corpus_path = wiki_root / corpus_rel
    if not corpus_path.exists():
        print(f"错误：语料文件不存在：{corpus_path}", file=sys.stderr)
        sys.exit(1)

    lines = corpus_path.read_text(encoding="utf-8").splitlines()
    sections = extract_sections(lines, config)

    if not sections:
        print("警告：未在语料中找到任何章节，请检查 butler.json 中的正则配置。", file=sys.stderr)
        sys.exit(1)

    # 计算列宽（对齐）
    max_nnn = max(len(s[0]) for s in sections)
    max_part = max(len(s[1]) for s in sections)

    rows = []
    for nnn, part, title in sections:
        rows.append(f"| `{nnn}`{' ' * (max_nnn - len(nnn))}   | {part}{' ' * (max_part - len(part))} | {title} |")

    header = f"""\
# PN 章节映射表

PN 格式：`NNN-PPP`（章节编号三位零填充 + 段号三位零填充）

语料来源：`{corpus_rel}`

## 章节编号映射

| PN 前缀 | 对应部分 | 语料章节标题 |
|---------|----------|-------------|
{chr(10).join(rows)}
"""

    out_path = wiki_root / "local" / "butler" / "chapter-map.md"

    if dry_run:
        print("--- 预览（dry-run，不写文件）---")
        print(header)
        print(f"--- 目标路径：{out_path} ---")
        return

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(header, encoding="utf-8")
    print(f"已写入 {out_path}（{len(sections)} 章节）")


def main() -> None:
    parser = argparse.ArgumentParser(description="从 wiki 语料生成 local/butler/chapter-map.md")
    parser.add_argument("--wiki-root", type=Path, default=None, help="wiki 根目录（默认 $WIKI_ROOT 或 cwd）")
    parser.add_argument("--dry-run", action="store_true", help="预览输出，不写文件")
    args = parser.parse_args()

    wiki_root = args.wiki_root or get_wiki_root()
    build_chapter_map(wiki_root, dry_run=args.dry_run)


if __name__ == "__main__":
    main()
