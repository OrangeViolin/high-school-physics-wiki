#!/usr/bin/env python3
"""
normalize_table_blocks — 规范化 Pandoc 输出的表格：grid table → pipe table，
并用 :::table 语义块包装。

来源: RFC-aima-0005

处理两种 Pandoc 表格格式：
  1. Pipe table（标准 Markdown，markdown-it 可渲染）→ 直接用 :::table 包装
  2. Grid table（Pandoc 专有，markdown-it 无法渲染）→ 转为 pipe table 再包装

注意：含 spanning cell 的复杂 grid table 需人工复查（脚本会打印警告）。

输出格式:
    ::: table caption="Table N.M Caption."
    | col A | col B |
    |-------|-------|
    | val   | val   |
    :::

用法:
    python3 wiki/scripts/normalize_table_blocks.py docs/wiki/pages/
    python3 wiki/scripts/normalize_table_blocks.py docs/wiki/pages/Chapter-1.md
"""
from __future__ import annotations

import re
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_pages

FRONTMATTER_RE = re.compile(r'\A---\s*\n.*?\n---\s*\n', re.DOTALL)
CAPTION_RE = re.compile(r'^\*?\*?Table\s+([\d.]+)[.:]\*?\*?\s*(.*)')
GRID_TOP_RE = re.compile(r'^\+[-=+]+\+\s*$')
PIPE_ROW_RE = re.compile(r'^\|.+\|')


def is_grid_line(line: str) -> bool:
    return bool(re.match(r'^\+[-=+ |]+\+\s*$', line))


def is_pipe_line(line: str) -> bool:
    return bool(PIPE_ROW_RE.match(line.strip()))


def grid_to_pipe(grid_lines: list[str]) -> tuple[list[str], bool]:
    """
    将 grid table 行列表转为 pipe table 行列表。
    返回 (pipe_lines, has_spanning_cells)。
    has_spanning_cells=True 时需人工复查。
    """
    rows: list[list[str]] = []
    separator_after: list[bool] = []
    has_spanning = False

    i = 0
    while i < len(grid_lines):
        line = grid_lines[i].rstrip()
        if re.match(r'^\+[-+]+\+$', line):
            # 分隔线（非 header）
            if rows:
                separator_after.append(False)
            i += 1
            continue
        if re.match(r'^\+[=+]+\+$', line):
            # header 分隔线
            if rows:
                separator_after[-1] = True  # 上一行是 header
            i += 1
            continue
        if line.startswith('|'):
            # 内容行，解析单元格
            cells = [c.strip() for c in line.strip('|').split('|')]
            # 检查 spanning（空单元格可能是 span）
            if any(c == '' for c in cells[1:-1] if len(cells) > 2):
                has_spanning = True
            # 处理多行单元格：向下合并直到下一个分隔线
            while i + 1 < len(grid_lines):
                next_line = grid_lines[i + 1].rstrip()
                if next_line.startswith('+') or not next_line.startswith('|'):
                    break
                next_cells = [c.strip() for c in next_line.strip('|').split('|')]
                cells = [
                    (a + ' ' + b).strip() if b else a
                    for a, b in zip(cells, next_cells)
                ]
                i += 1
            rows.append(cells)
            separator_after.append(False)
        i += 1

    if not rows:
        return grid_lines, False

    # 确定列宽
    col_count = max(len(r) for r in rows)
    col_widths = [0] * col_count
    for row in rows:
        for j, cell in enumerate(row):
            if j < col_count:
                col_widths[j] = max(col_widths[j], len(cell))
    col_widths = [max(w, 3) for w in col_widths]

    pipe_lines: list[str] = []
    sep_line = '|' + '|'.join('-' * (w + 2) for w in col_widths) + '|'

    for idx, row in enumerate(rows):
        padded = [
            ' ' + (row[j] if j < len(row) else '').ljust(col_widths[j]) + ' '
            for j in range(col_count)
        ]
        pipe_lines.append('|' + '|'.join(padded) + '|')
        # header separator
        if idx < len(separator_after) and separator_after[idx]:
            pipe_lines.append(sep_line)
        elif idx == 0 and not any(separator_after):
            # 若无 header 标记，在第一行后加分隔线
            pipe_lines.append(sep_line)

    return pipe_lines, has_spanning


def find_caption(lines: list[str], table_start: int) -> tuple[str, int]:
    """在表格前找 caption 行，返回 (caption_text, caption_line_index) 或 ('', -1)。"""
    for k in range(table_start - 1, max(table_start - 4, -1), -1):
        stripped = lines[k].strip()
        if not stripped:
            continue
        m = CAPTION_RE.match(stripped)
        if m:
            num = m.group(1)
            caption_text = m.group(2).strip().rstrip('.')
            return f'Table {num}. {caption_text}'.strip(), k
        break
    return '', -1


def fix_file(path: Path) -> int:
    """处理单个文件，返回转换的表格数。"""
    text = path.read_text(encoding='utf-8')

    fm_match = FRONTMATTER_RE.match(text)
    frontmatter = fm_match.group(0) if fm_match else ''
    body = text[fm_match.end():] if fm_match else text

    lines = body.splitlines(keepends=True)
    count = 0
    i = 0
    result: list[str] = []
    in_code = False

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        # 代码块跳过
        if stripped.startswith('```'):
            in_code = not in_code
            result.append(line)
            i += 1
            continue
        if in_code:
            result.append(line)
            i += 1
            continue

        # 检测 grid table 开始
        if GRID_TOP_RE.match(stripped):
            # 收集 grid table 行
            table_lines: list[str] = []
            j = i
            while j < len(lines) and (is_grid_line(lines[j].strip()) or
                                       lines[j].strip().startswith('|')):
                table_lines.append(lines[j].rstrip())
                j += 1

            pipe_lines, has_spanning = grid_to_pipe(table_lines)
            if has_spanning:
                print(f'[warn] {path.name}: 发现 spanning cell，需人工复查（行 {i+1}）',
                      file=sys.stderr)

            caption, cap_idx = find_caption(result, len(result))
            if cap_idx >= 0:
                result = result[:cap_idx]  # 移除 caption 行

            cap_attr = f' caption="{caption}"' if caption else ''
            result.append(f'::: table{cap_attr}\n')
            for pl in pipe_lines:
                result.append(pl + '\n')
            result.append(':::\n')
            i = j
            count += 1
            continue

        # 检测 pipe table 开始
        if is_pipe_line(stripped):
            table_lines = []
            j = i
            while j < len(lines) and (is_pipe_line(lines[j].strip()) or
                                       re.match(r'^\|?[-:| ]+\|', lines[j].strip())):
                table_lines.append(lines[j].rstrip())
                j += 1

            caption, cap_idx = find_caption(result, len(result))
            if cap_idx >= 0:
                result = result[:cap_idx]

            cap_attr = f' caption="{caption}"' if caption else ''
            result.append(f'::: table{cap_attr}\n')
            for tl in table_lines:
                result.append(tl + '\n')
            result.append(':::\n')
            i = j
            count += 1
            continue

        result.append(line)
        i += 1

    new_text = frontmatter + ''.join(result)
    if new_text != text:
        path.write_text(new_text, encoding='utf-8')

    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', nargs='?',
                        help='目标目录/文件（默认: $WIKI_ROOT/docs/wiki/pages/）')
    args = parser.parse_args()

    target = Path(args.target) if args.target else get_pages()
    files = sorted(target.rglob('*.md')) if target.is_dir() else [target]

    total = 0
    for f in files:
        n = fix_file(f)
        if n:
            print(f'[fix] {f.name}: {n} 个表格')
            total += n

    print(f'[ok] normalize_table_blocks 完成，共处理 {total} 个表格')


if __name__ == '__main__':
    main()
