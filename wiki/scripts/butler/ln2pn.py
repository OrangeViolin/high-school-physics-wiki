#!/usr/bin/env python3
"""
给定语料文件行号，返回对应的 PN（NNN-PPP）。

PN 格式：NNN-PPP
  NNN = 零填充章节号
        前言（单前言 wiki）→ preface_nnn（如 P01）
        多版前言 wiki     → P01/P02/P03（按 preface_nnn_map）
        第 N 章           → 001-016
  PPP = 章内自然段序号（001起），空行分隔的文字块为一段
        忽略标题行（以 # 开头）、空行、纯图片行（以 ![ 开头）

配置（local/config/butler.json，可选）：
  corpus_file      语料文件相对于 WIKI_ROOT 的路径
  chapter_pattern  章节标题正则（含一个捕获组为章节号）
  preface_pattern  前言标题正则
  preface_nnn      单前言 NNN 值（如 "P01"）；与 preface_nnn_map 二选一
  preface_nnn_map  多版前言映射 {"1":"P01","2":"P02","3":"P03"}

来源: RFC-aima-0045

用法:
    python3 ln2pn.py --line 1234
输出:
    章节: 第5章 (NNN=005), 段落: PPP=023, PN=005-023
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_local_config

WIKI_ROOT = get_wiki_root()
_config_path = get_local_config(WIKI_ROOT) / "butler.json"
_config = json.loads(_config_path.read_text()) if _config_path.exists() else {}

CORPUS_FILE = WIKI_ROOT / _config.get("corpus_file", "corpus/人工智能简史3版定.md")
RE_CHAPTER  = re.compile(_config.get("chapter_pattern", r'^##\s+第\s*(\d+)\s*章'))
RE_PREFACE  = re.compile(_config.get("preface_pattern", r'^##\s+第\s*([123])\s*版前言'))
_PREFACE_NNN_SINGLE = _config.get("preface_nnn", None)
_PREFACE_NNN_MAP    = _config.get("preface_nnn_map", {"1": "P01", "2": "P02", "3": "P03"})

# 忽略行：标题、空行、纯图片行（段落计数跳过这些）
RE_SKIP = re.compile(r'^(\s*$|#|!\[)')


def build_section_map(lines: list[str]) -> list[tuple[int, str, str]]:
    """
    扫描语料，返回章节分段信息列表。
    每项 = (start_line_0indexed, nnn_str, section_label)
    最后一项的范围延伸至文件末。
    """
    sections: list[tuple[int, str, str]] = []

    for i, line in enumerate(lines):
        m = RE_PREFACE.match(line)
        if m:
            if _PREFACE_NNN_SINGLE is not None:
                nnn = _PREFACE_NNN_SINGLE
                label = 'Preface'
            else:
                groups = m.groups()
                key = groups[0] if groups else '1'
                nnn = _PREFACE_NNN_MAP.get(key, f'P0{key}')
                label = f'第{key}版前言'
            sections.append((i, nnn, label))
            continue

        m = RE_CHAPTER.match(line)
        if m:
            n = int(m.group(1))
            nnn = str(n).zfill(3)
            label = f'Chapter {n}' if _PREFACE_NNN_SINGLE is not None else f'第{n}章'
            sections.append((i, nnn, label))

    return sections


def line_to_pn(line_number: int, lines: list[str], sections: list[tuple[int, str, str]]) -> dict:
    """
    给定 1-indexed 行号，返回 PN 信息字典。
    """
    idx = line_number - 1  # 转为 0-indexed
    if idx < 0 or idx >= len(lines):
        return {'error': f'行号 {line_number} 超出范围（共 {len(lines)} 行）'}

    # 找所属章节
    current_section = None
    section_start = 0
    for i, (start, nnn, label) in enumerate(sections):
        if start <= idx:
            current_section = (start, nnn, label)
            section_start = start
        else:
            break

    if current_section is None:
        return {
            'nnn': '000',
            'ppp': '000',
            'pn': '000-000',
            'section': '章节前',
            'line': line_number,
        }

    sec_start, nnn, label = current_section

    # 在本章内计数自然段（到目标行）
    para_num = 0
    in_para = False
    for i in range(sec_start + 1, idx + 1):  # 跳过章节标题行本身
        line = lines[i]
        is_blank = not line.strip()
        is_skip = bool(RE_SKIP.match(line))

        if is_blank or is_skip:
            if in_para:
                in_para = False
        else:
            if not in_para:
                para_num += 1
                in_para = True

    ppp = str(max(para_num, 1)).zfill(3)
    pn = f'{nnn}-{ppp}'

    return {
        'nnn': nnn,
        'ppp': ppp,
        'pn': pn,
        'section': label,
        'line': line_number,
    }


def load_corpus() -> list[str]:
    if not CORPUS_FILE.exists():
        print(f'[错误] 语料文件不存在：{CORPUS_FILE}', file=sys.stderr)
        sys.exit(1)
    return CORPUS_FILE.read_text(encoding='utf-8').splitlines()


def main():
    ap = argparse.ArgumentParser(description='行号转 PN（段落编号）')
    ap.add_argument('--line', type=int, required=True, help='1-indexed 行号')
    ap.add_argument('--json', action='store_true', help='JSON 格式输出')
    args = ap.parse_args()

    lines = load_corpus()
    sections = build_section_map(lines)
    result = line_to_pn(args.line, lines, sections)

    if 'error' in result:
        print(f'[错误] {result["error"]}', file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(
            f'章节: {result["section"]} (NNN={result["nnn"]}), '
            f'段落: PPP={result["ppp"]}, PN={result["pn"]}'
        )


if __name__ == '__main__':
    main()
