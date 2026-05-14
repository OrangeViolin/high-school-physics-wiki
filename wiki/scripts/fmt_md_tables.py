#!/usr/bin/env python3
"""
fmt_md_tables.py — Markdown 表格格式化（CJK 宽字符感知对齐）

从 shiji-kb fmt_md_tables.py 移植，零依赖。

用法：
  python3 wiki/scripts/fmt_md_tables.py file.md          # 原地格式化
  python3 wiki/scripts/fmt_md_tables.py file.md --dry-run # 只预览不写入
  python3 wiki/scripts/fmt_md_tables.py wiki/public/pages/*.md  # 批量
"""

import argparse
import sys
import unicodedata
from pathlib import Path


def char_width(c: str) -> int:
    ea = unicodedata.east_asian_width(c)
    return 2 if ea in ("W", "F") else 1


def str_width(s: str) -> int:
    return sum(char_width(c) for c in s)


def pad(s: str, width: int) -> str:
    return s + " " * (width - str_width(s))


def fmt_table(lines: list[str]) -> list[str]:
    rows = []
    for line in lines:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        rows.append(cells)
    if not rows:
        return lines
    ncols = max(len(r) for r in rows)
    col_widths = [0] * ncols
    for r in rows:
        for i, c in enumerate(r):
            if i < ncols:
                col_widths[i] = max(col_widths[i], str_width(c))
    result = []
    for r in rows:
        if r and all(set(c.strip()) <= {"-", ":"} for c in r if c.strip()):
            # 分隔行（---, :-- 等）
            sep_cells = []
            for i, c in enumerate(r):
                w = col_widths[i] if i < len(col_widths) else 3
                align = ":" if c.strip().startswith(":") else " "
                align_end = ":" if c.strip().endswith(":") else " "
                body = "-" * (w - 2) if w > 2 else "-"
                sep_cells.append(f"{align}{body}{align_end}")
            result.append("| " + " | ".join(sep_cells) + " |")
        else:
            cells = [pad(r[i] if i < len(r) else "", col_widths[i]) for i in range(ncols)]
            result.append("| " + " | ".join(cells) + " |")
    return result


def process_file(path: Path, dry_run: bool = False) -> bool:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)

    out = []
    table_buf = []
    in_table = False
    changed = False

    for line in lines:
        stripped = line.strip()
        is_table = stripped.startswith("|") and stripped.endswith("|")

        if is_table:
            table_buf.append(stripped)
            in_table = True
        else:
            if in_table and table_buf:
                formatted = fmt_table(table_buf)
                if formatted != table_buf:
                    changed = True
                for fl in formatted:
                    out.append(fl + "\n")
                table_buf = []
                in_table = False
            out.append(line)

    if table_buf:
        formatted = fmt_table(table_buf)
        if formatted != table_buf:
            changed = True
        for fl in formatted:
            out.append(fl + "\n")

    if dry_run:
        sys.stdout.writelines(out)
    elif changed:
        path.write_text("".join(out), encoding="utf-8")
        print(f"[格式化] {path}")
    else:
        print(f"[无变化] {path}")

    return changed


def main():
    parser = argparse.ArgumentParser(description="Markdown 表格格式化")
    parser.add_argument("files", nargs="+", help="要格式化的 Markdown 文件")
    parser.add_argument("--dry-run", action="store_true", help="只输出不写入")
    args = parser.parse_args()

    count = 0
    for f in args.files:
        p = Path(f)
        if not p.exists():
            print(f"[跳过] 文件不存在: {p}", file=sys.stderr)
            continue
        if process_file(p, dry_run=args.dry_run):
            count += 1

    if not args.dry_run:
        print(f"完成: {count}/{len(args.files)} 个文件已格式化")


if __name__ == "__main__":
    main()
