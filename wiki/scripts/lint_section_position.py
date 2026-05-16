#!/usr/bin/env python3
"""
lint_section_position.py — 古籍分节位置检测

检测古籍章节文件中，标题（## / ###）出现在非顶级段落（[N.M]）之前的位置错误。
适用于 PN 段落编号的古籍文本。

检测算法：
  找到标题行后，向下找第一个非空行。若该行以 [N.M] 开头（子段落），
  则判定为分节位置错误。

数据依赖:
  reads: wiki/public/pages/ 下的章节页面文件 (*.md)

用法:
    python3 wiki/scripts/lint_section_position.py          # 全库检测
    python3 wiki/scripts/lint_section_position.py --file 章节文件.md
    python3 wiki/scripts/lint_section_position.py --json    # JSON 格式输出
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]
PAGES_DIR = ROOT / "wiki" / "public" / "pages"


def detect_errors(lines: list[str]) -> list[tuple[int, str, int, str]]:
    """返回所有分节位置错误。

    每条结果：(标题行号（1-indexed）, 标题行内容, 段落行号, 段落编号)
    """
    errors: list[tuple[int, str, int, str]] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r'^#{2,3}\s', line.strip()):
            j = i + 1
            while j < len(lines):
                next_line = lines[j].strip()
                if not next_line or next_line == '---' or next_line.startswith(':::'):
                    j += 1
                    continue
                pn_match = re.match(r'^\[(\d+(?:\.\d+)*)\]', next_line)
                if pn_match:
                    if '.' in pn_match.group(1):  # 非顶级段落
                        errors.append((i + 1, line, j + 1, pn_match.group(1)))
                    break
                else:
                    break
        i += 1
    return errors


def scan_file(filepath: Path) -> list[tuple[int, str, int, str]]:
    """扫描单个文件，返回分节位置错误列表。"""
    try:
        text = filepath.read_text(encoding="utf-8")
    except Exception as e:
        print(f"无法读取 {filepath}: {e}", file=sys.stderr)
        return []

    # 跳过 frontmatter
    body = text
    if body.startswith("---"):
        end = body.find("---", 3)
        if end != -1:
            body = body[end + 3:]

    lines = body.split("\n")
    return detect_errors(lines)


def main():
    ap = argparse.ArgumentParser(description="古籍分节位置错误检测")
    ap.add_argument("--file", type=str, help="只检测单个文件（相对于 pages 目录）")
    ap.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = ap.parse_args()

    if args.file:
        files = [PAGES_DIR / args.file]
    else:
        files = sorted(PAGES_DIR.rglob("*.md"))

    all_errors: dict[str, list[dict]] = {}

    for f in files:
        if not f.exists():
            print(f"文件不存在: {f}", file=sys.stderr)
            continue
        errors = scan_file(f)
        if errors:
            all_errors[f.name] = [
                {"标题行号": e[0], "标题行": e[1].strip(), "段落行号": e[2], "段落编号": e[3]}
                for e in errors
            ]

    total = sum(len(v) for v in all_errors.values())

    if args.json:
        print(json.dumps({
            "total_errors": total,
            "files": len(all_errors),
            "details": all_errors,
        }, ensure_ascii=False, indent=2))
        return

    if not all_errors:
        print("✅ 未发现分节位置错误。")
        return

    print(f"共发现 {total} 处分节位置错误，涉及 {len(all_errors)} 个文件：\n")
    for fname, errors in sorted(all_errors.items()):
        print(f"  📄 {fname}")
        for e in errors:
            print(f"     第 {e['标题行号']} 行: {e['标题行']}")
            print(f"         → 后接子段落 [{e['段落编号']}]（第 {e['段落行号']} 行）")
        print()

    print(f"总览: {len(all_errors)} 个文件, {total} 处错误")


if __name__ == "__main__":
    main()
