#!/usr/bin/env python3
"""
normalize_fig_blocks — 将 Pandoc {.fig-num} 图注转换为 :::image 语义块。

来源: RFC-aima-0004

输入格式（Pandoc epub→Markdown 输出）:
    ![alt text](images/xxx.jpg)

    Description

    Accessibility paragraph.

    [Figure N.M]{.fig-num}Caption text.

输出格式（:::image 语义块）:
    ::: image fig="N.M" caption="Caption text."
    ![alt text](images/xxx.jpg)
    :::

    Description

    Accessibility paragraph.

算法:
    1. 找到每个 [Figure N.M]{.fig-num}Caption 行
    2. 向上扫描 ≤20 行找最近的 ![...] 图片行
    3. 提取 fig 编号和 caption
    4. 将图片行包入 :::image 块，中间内容（Description + 无障碍段落）移至块后
    5. 删除原 {.fig-num} 行

用法:
    python3 wiki/scripts/normalize_fig_blocks.py docs/wiki/pages/
    python3 wiki/scripts/normalize_fig_blocks.py docs/wiki/pages/Chapter-1.md
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

FRONTMATTER_RE = re.compile(r'\A---\s*\n.*?\n---\s*\n', re.DOTALL)
FIG_NUM_RE = re.compile(r'^\[Figure\s+([\d.]+)\]\{\.fig-num\}(.*)')
IMAGE_RE = re.compile(r'^!\[')


def fix_file(path: Path) -> int:
    """处理单个文件，返回转换的图注数量。"""
    text = path.read_text(encoding='utf-8')

    fm_match = FRONTMATTER_RE.match(text)
    frontmatter = fm_match.group(0) if fm_match else ''
    body = text[fm_match.end():] if fm_match else text

    lines = body.splitlines(keepends=True)
    count = 0

    # 找出所有 {.fig-num} 行的位置
    fig_indices = []
    for i, line in enumerate(lines):
        m = FIG_NUM_RE.match(line.strip())
        if m:
            fig_indices.append((i, m.group(1), m.group(2).strip()))

    if not fig_indices:
        return 0

    # 从后向前处理（避免修改行号影响后续索引）
    for fig_idx, fig_num, caption in reversed(fig_indices):
        # 向上扫描找图片行（最多扫 20 行）
        img_idx = -1
        scan_start = max(0, fig_idx - 20)
        for j in range(fig_idx - 1, scan_start - 1, -1):
            if IMAGE_RE.match(lines[j].strip()):
                img_idx = j
                break

        if img_idx == -1:
            print(f'[warn] {path.name}: Figure {fig_num} 未找到图片行，跳过', file=sys.stderr)
            continue

        img_line = lines[img_idx]
        # 中间内容（img 行后、fig-num 行前）
        between = lines[img_idx + 1:fig_idx]

        # 构造 :::image 块
        caption_attr = caption.replace('"', '&quot;')
        image_block = [
            f'::: image fig="{fig_num}" caption="{caption_attr}"\n',
            img_line if img_line.endswith('\n') else img_line + '\n',
            ':::\n',
        ]

        # 替换：image_block + between（中间内容移到块后）+ 删除 fig-num 行
        new_segment = image_block + between
        lines[img_idx:fig_idx + 1] = new_segment
        count += 1

    new_body = ''.join(lines)
    new_text = frontmatter + new_body

    if new_text != text:
        path.write_text(new_text, encoding='utf-8')

    return count


def main() -> None:
    if len(sys.argv) < 2:
        print(f'用法: {sys.argv[0]} <pages_dir_or_file>', file=sys.stderr)
        sys.exit(1)

    target = Path(sys.argv[1])
    files = sorted(target.rglob('*.md')) if target.is_dir() else [target]

    total = 0
    for f in files:
        n = fix_file(f)
        if n:
            print(f'[fix] {f.name}: {n} 个图注')
            total += n

    print(f'[ok] normalize_fig_blocks 完成，共转换 {total} 个图注')


if __name__ == '__main__':
    main()
