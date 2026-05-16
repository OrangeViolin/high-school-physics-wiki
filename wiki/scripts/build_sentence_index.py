#!/usr/bin/env python3
"""
build_sentence_index.py — ai-history 句子索引构建脚本（预处理原子步骤）

对每个章节文件（site/wiki/pages/第N章.md）拆分出句子级单元：
  - 普通段落 [NNN-PPP]：按自然句子边界切分 → NNN-PPP-s1, s2, ...
  - ::: image pn=NNN-PPP：caption 行作为一个句子单元 → NNN-PPP-s1
  - ::: table pn=NNN-PPP：每个数据行（非表头/分隔线）→ NNN-PPP-r1, r2, ...

输出：wiki/data/sentence_index/NNN.jsonl
每行格式：{"sid": "001-001-s1", "pn": "001-001", "seq": 1, "type": "sent", "text": "...", "len": N}
表格行：{"sid": "014-013-r2", "pn": "014-013", "seq": 2, "type": "row", "text": "col1 | col2 | col3", "len": N}

用法：
  python3 wiki/scripts/build_sentence_index.py                      # 全量
  python3 wiki/scripts/build_sentence_index.py 003                   # 只处理第3章
  python3 wiki/scripts/build_sentence_index.py --pages-dir wiki/public/pages  # 自定义目录
"""

import re
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHAPTER_DIR = ROOT / "site/wiki/pages"     # ai-history 默认值
OUT_DIR = ROOT / "wiki/data/sentence_index"

# [NNN-PPP] 段落标记
PARA_RE = re.compile(r'^\[(\d{3}-\d{3})\](.*)', re.DOTALL)
# ::: image pn=NNN-PPP 或 ::: table pn=NNN-PPP
BLOCK_OPEN_RE = re.compile(r'^:::\s+(image|table)\s+pn=(\d{3}-\d{3})')
# 裸 :::（块结束）
BLOCK_CLOSE_RE = re.compile(r'^:::\s*$')
# 图片行 ![...](...)
IMAGE_LINE_RE = re.compile(r'^!\[.*?\]\(.*?\)')
# 表格分隔行 |---|---|
TABLE_SEP_RE = re.compile(r'^\|[\s\-:|]+\|')
# wikilink [[页面]] 或 [[页面|显示]]
WIKILINK_RE = re.compile(r'\[\[(?:[^\]|]+\|)?([^\]]+)\]\]')
# HTML 上标注释 <sup>①</sup>
SUP_RE = re.compile(r'<sup>[^<]*</sup>')
# Markdown 加粗/斜体
BOLD_RE = re.compile(r'\*{1,3}([^*]+)\*{1,3}')


def clean(text: str) -> str:
    """去除 wikilink 标记、HTML、加粗，保留显示文本。"""
    text = WIKILINK_RE.sub(r'\1', text)
    text = SUP_RE.sub('', text)
    text = BOLD_RE.sub(r'\1', text)
    text = re.sub(r'`[^`]*`', '', text)
    return text.strip()


def split_sentences(text: str) -> list[str]:
    """
    现代汉语（含英文混排）分句。
    主分界：。！？
    英文句号：仅在后接空格+大写字母时切分（排除小数点、缩写）。
    引号内不切分。短碎片（<3字）合并到前一句。
    """
    result: list[str] = []
    buf = ""
    depth = 0

    i = 0
    while i < len(text):
        ch = text[i]
        buf += ch

        if ch in ('"', '「', '『', '【', '〔', '（', '('):
            depth += 1
        elif ch in ('"', '」', '』', '】', '〕', '）', ')'):
            depth = max(0, depth - 1)

        if depth == 0:
            if ch in ('。', '！', '？'):
                s = buf.strip()
                if len(s) >= 3:
                    result.append(s)
                buf = ""
            elif ch == '.' and i + 2 < len(text):
                # 英文句号：后接空格+大写字母才切分
                nxt = text[i + 1:i + 3]
                if nxt[0] == ' ' and nxt[1].isupper():
                    s = buf.strip()
                    if len(s) >= 3:
                        result.append(s)
                    buf = ""
        i += 1

    tail = buf.strip()
    if tail:
        if result and len(tail) < 3:
            result[-1] += tail
        else:
            result.append(tail)

    return [s for s in result if s]


def parse_table_row(line: str) -> str | None:
    """从 Markdown 表格行提取文本，各列用 ' | ' 连接。"""
    if TABLE_SEP_RE.match(line):
        return None
    inner = line.strip().strip('|')
    cells = [clean(c.strip()) for c in inner.split('|')]
    cells = [c for c in cells if c]
    if not cells:
        return None
    return ' | '.join(cells)


def parse_chapter(md_path: Path) -> list[dict]:
    m = re.search(r'第(\d+)章', md_path.stem)
    if not m:
        return []
    ch_num = int(m.group(1))
    ch_prefix = f"{ch_num:03d}"

    lines = md_path.read_text(encoding='utf-8').splitlines()
    units: list[dict] = []

    current_pn: str | None = None   # 当前段落 PN
    block_pn: str | None = None     # 当前 :::块 的 PN
    block_type: str | None = None   # "image" | "table"
    block_depth = 0                 # ::: 嵌套深度
    table_row_num = 0
    in_image_content = False        # 已过图片行，下一行是 caption

    for line in lines:
        line = line.rstrip()

        # ── 块开启 ──────────────────────────────────────────
        m_open = BLOCK_OPEN_RE.match(line)
        if m_open:
            block_type = m_open.group(1)
            block_pn = m_open.group(2)
            block_depth = 1
            table_row_num = -1  # -1 表示下一行是表头(r0)，之后从 r1 开始
            in_image_content = block_type == 'image'
            continue

        # ── 块关闭（裸 ::: ）──────────────────────────────
        if BLOCK_CLOSE_RE.match(line):
            if block_depth > 0:
                block_depth -= 1
            if block_depth == 0:
                block_type = None
                block_pn = None
                in_image_content = False
            continue

        # ── 在 image 块内 ────────────────────────────────
        if block_type == 'image' and block_depth > 0:
            if IMAGE_LINE_RE.match(line):
                # 图片行本身跳过，下一行才是 caption
                in_image_content = True
                continue
            if in_image_content and line.strip():
                # caption 行作为一个句子单元
                caption = clean(line)
                if caption:
                    units.append({
                        "sid": f"{block_pn}-s1",
                        "pn": block_pn,
                        "seq": 1,
                        "type": "sent",
                        "text": caption,
                        "len": len(caption),
                    })
                in_image_content = False
            continue

        # ── 在 table 块内 ────────────────────────────────
        if block_type == 'table' and block_depth > 0:
            if not line.startswith('|'):
                continue
            if TABLE_SEP_RE.match(line):
                continue
            row_text = parse_table_row(line)
            if row_text:
                table_row_num += 1  # 第一行：-1+1=0（r0 表头），之后 1,2,3...
                units.append({
                    "sid": f"{block_pn}-r{table_row_num}",
                    "pn": block_pn,
                    "seq": table_row_num,
                    "type": "row",
                    "text": row_text,
                    "len": len(row_text),
                })
            continue

        # ── 普通段落标记 [NNN-PPP] ───────────────────────
        m_para = PARA_RE.match(line)
        if m_para:
            current_pn = m_para.group(1)
            rest = clean(m_para.group(2).strip())
            if rest:
                for i, s in enumerate(split_sentences(rest), 1):
                    units.append({
                        "sid": f"{current_pn}-s{i}",
                        "pn": current_pn,
                        "seq": i,
                        "type": "sent",
                        "text": s,
                        "len": len(s),
                    })
            continue

        # 其余行（标题、引用、空行、frontmatter）忽略

    return units


def main():
    import argparse
    parser = argparse.ArgumentParser(description="句子索引构建")
    parser.add_argument("specific", nargs="?", help="指定章号（如 003）")
    parser.add_argument("--pages-dir", help="章节文件目录（相对于 ROOT），默认 site/wiki/pages")
    parser.add_argument("--out-dir", help="输出目录（相对于 ROOT），默认 wiki/data/sentence_index")
    args = parser.parse_args()

    specific = args.specific
    pages_dir = (ROOT / args.pages_dir) if args.pages_dir else CHAPTER_DIR
    out_dir = (ROOT / args.out_dir) if args.out_dir else OUT_DIR

    out_dir.mkdir(parents=True, exist_ok=True)

    chapters = sorted(pages_dir.glob("第*章.md"))
    if not chapters:
        print(f"❌ 未找到章节文件（{pages_dir} 下无 第*章.md）")
        sys.exit(1)

    if specific:
        chapters = [p for p in chapters if specific in p.stem]
        if not chapters:
            print(f"❌ 未找到匹配 '{specific}' 的章节")
            sys.exit(1)

    total = 0
    for ch in chapters:
        units = parse_chapter(ch)
        m = re.search(r'第(\d+)章', ch.stem)
        if not m:
            continue
        n = int(m.group(1))
        out = out_dir / f"{n:03d}.jsonl"
        with open(out, 'w', encoding='utf-8') as f:
            for u in units:
                f.write(json.dumps(u, ensure_ascii=False) + '\n')
        print(f"  {ch.stem}: {len(units)} 条")
        total += len(units)

    print(f"\n✅ 共 {len(chapters)} 章，{total} 个句子单元")
    print(f"   输出：{out_dir}/")


if __name__ == '__main__':
    main()
