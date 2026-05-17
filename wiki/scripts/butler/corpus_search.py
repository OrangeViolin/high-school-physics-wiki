#!/usr/bin/env python3
"""
corpus_search.py — 在章节页面中搜索关键词，返回含该词的段落及 PN。

数据依赖:
  reads: wiki/public/pages/ 下的章节页面文件 (*.md)
  reads: 页面中的 [NNN-PPP] PN 标记（由 PRE7 建立）
  writes: stdout（搜索结果），不修改文件

用法:
    python3 corpus_search.py "图灵" --max 10
    python3 corpus_search.py "达特茅斯" --max 5 --json
输出格式（每条结果）:
    [PN=005-023] 含关键词的段落文本（前100字）
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, iter_pages
import yaml

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

# 段落开始的 PN 标记： [001-001] 或 [P01-001]
PN_RE = re.compile(r'^\[(\d{3}|P\d{2})-(\d{3})\]\s*(.*)')

# 图片块标记： ::: image pn=001-004
IMAGE_PN_RE = re.compile(r'^:::\s+image\s+pn=(\d{3}|P\d{2})-(\d{3})')


def load_chapter_pages() -> list[dict]:
    """加载所有章节页面，返回 [{pn, text}] 列表。

    PN 从页面中的 [NNN-PPP] 标记提取，不做任何计算。
    续行（无 PN 标记的后续内容行）自动合并到所属段落。
    """
    entries: list[dict] = []
    for f in iter_pages(PAGES_DIR):
        content = f.read_text(encoding="utf-8")
        # 跳过 frontmatter，同时过滤 type: chapter
        body = content
        if body.startswith("---"):
            end = body.find("---", 3)
            if end != -1:
                meta = yaml.safe_load(body[3:end]) or {}
                if meta.get("type") != "chapter":
                    continue
                body = body[end + 3 :]
            else:
                continue

        lines = body.split("\n")
        current_pn = None
        para_parts: list[str] = []

        def flush():
            if current_pn and para_parts:
                text = " ".join(para_parts).strip()
                text = re.sub(r'\s+', ' ', text)
                if text:
                    entries.append({"pn": current_pn, "text": text})

        for line in lines:
            m = PN_RE.match(line)
            if m:
                flush()
                nnn, ppp, text = m.group(1), m.group(2), m.group(3)
                current_pn = f"{nnn}-{ppp}"
                if text:
                    text = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', r'\1', text)
                para_parts = [text] if text else []
                continue

            img_m = IMAGE_PN_RE.match(line)
            if img_m:
                flush()
                current_pn = f"{img_m.group(1)}-{img_m.group(2)}"
                para_parts = []
                continue

            stripped = line.strip()
            if not stripped:
                continue

            # 跳过图片标记行、:: 结束标记
            if stripped.startswith("![") or stripped == ":::":
                continue

            # 跳过标题行（### 1. 背景）
            if stripped.startswith("###"):
                continue

            # 所有其他内容（续行、脚注、图片说明等）归属当前 PN
            if current_pn:
                t = stripped.lstrip(">").strip()
                if t:
                    # 剥离 wikilink [[xxx|显示名]] → 显示名，[[xxx]] → xxx
                    t = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', r'\1', t)
                    para_parts.append(t)

        flush()

    return entries


def search(keyword: str, max_results: int = 10) -> list[dict]:
    """搜索关键词，返回 [{pn, text}]。"""
    entries = load_chapter_pages()
    results = []
    seen: set[int] = set()

    for idx, entry in enumerate(entries):
        if keyword not in entry["text"]:
            continue
        if idx in seen:
            continue
        seen.add(idx)

        # 构建匹配关键词附近的摘要
        text = entry["text"]
        pos = text.find(keyword)
        start = max(0, pos - 30)
        end = min(len(text), pos + len(keyword) + 30)
        if start > 0:
            snippet = "…" + text[start:end]
        else:
            snippet = text[start:end]
        if end < len(text):
            snippet += "…"

        results.append({"pn": entry["pn"], "text": snippet})
        if len(results) >= max_results:
            break

    return results


def main():
    ap = argparse.ArgumentParser(description="检索《人工智能简史》章节内容（带 PN）")
    ap.add_argument("keyword", help="搜索关键词")
    ap.add_argument("--max", type=int, default=10, help="最多返回条数（默认10）")
    ap.add_argument("--json", action="store_true", help="JSON 格式输出")
    args = ap.parse_args()

    results = search(args.keyword, args.max)

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
        return

    if not results:
        print(f"[未找到] '{args.keyword}' 在章节页面中无匹配。", file=sys.stderr)
        return

    for r in results:
        print(f"[PN={r['pn']}] {r['text']}")

    print(f"\n共找到 {len(results)} 条，关键词：{args.keyword}", file=sys.stderr)


if __name__ == "__main__":
    main()
