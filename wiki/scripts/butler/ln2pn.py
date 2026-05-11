#!/usr/bin/env python3
"""
给定语料文件行号，返回对应的 PN（NNN-PPP）。

PN 格式：NNN-PPP
  NNN = 零填充章节号
        第N版前言 → P01/P02/P03
        第N章     → 001-016
  PPP = 章内自然段序号（001起），空行分隔的文字块为一段
        忽略标题行（以 # 开头）、空行、纯图片行（以 ![ 开头）

用法:
    python3 ln2pn.py --line 1234
输出:
    章节: 第5章 (NNN=005), 段落: PPP=023, PN=005-023
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[2]
CORPUS_FILE = ROOT / 'corpus' / '人工智能简史3版定.md'

# 章节标题正则
RE_CHAPTER = re.compile(r'^##\s+第\s*(\d+)\s*章')
RE_PREFACE = re.compile(r'^##\s+第\s*([123])\s*版前言')

# 忽略行：标题、空行、纯图片行（段落计数跳过这些）
RE_SKIP = re.compile(r'^(\s*$|#|!\[)')


def build_section_map(lines: list[str]) -> list[tuple[int, str, str]]:
    """
    扫描语料，返回章节分段信息列表。
    每项 = (start_line_0indexed, nnn_str, section_label)
    最后一项的范围延伸至文件末。
    """
    sections: list[tuple[int, str, str]] = []
    PREFACE_NNN = {'1': 'P01', '2': 'P02', '3': 'P03'}

    for i, line in enumerate(lines):
        m = RE_PREFACE.match(line)
        if m:
            nnn = PREFACE_NNN.get(m.group(1), f'P0{m.group(1)}')
            label = f'第{m.group(1)}版前言'
            sections.append((i, nnn, label))
            continue
        m = RE_CHAPTER.match(line)
        if m:
            n = int(m.group(1))
            nnn = str(n).zfill(3)
            label = f'第{n}章'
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
        # 在任何章节之前（扉页等）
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
            # 空行/跳过行不增加段数
        else:
            # 非空非跳过：内容行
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
        import json
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(
            f'章节: {result["section"]} (NNN={result["nnn"]}), '
            f'段落: PPP={result["ppp"]}, PN={result["pn"]}'
        )


if __name__ == '__main__':
    main()
