#!/usr/bin/env python3
"""
extract_candidates.py — 从语料中提取候选实体

支持三种提取方法：
  A: AI 提取（精度高）— 生成结构化的候选实体列表，含上下文验证
  B: 高频词提取（快速）— 按词频统计筛选候选
  C: entity_index（已有标注时）— 从实体索引汇总

数据依赖:
  reads: --source 目录下的语料文件（.txt / .md）
  writes: --output 指定的 JSON 文件

用法:
    # 方法 A：AI 提取
    python3 wiki/scripts/extract_candidates.py --source corpus/chapters/ --output candidates.json

    # 方法 B：高频词提取
    python3 wiki/scripts/extract_candidates.py --source corpus/full_text.txt --method freq --output candidates.json

    # 方法 C：从 entity_index 汇总
    python3 wiki/scripts/extract_candidates.py --method index --entity-index kg/entities/data/entity_index.json --output candidates.json
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parents[1]

# ── 停用词表 ──────────────────────────────────────────────
STOPWORDS = {
    "我们", "他们", "它们", "你们", "她们", "自己", "别人",
    "可以", "能够", "应该", "必须", "需要", "可能", "已经",
    "这个", "那个", "这些", "那些", "这里", "那里", "什么",
    "如何", "为什么", "怎么", "怎样", "哪个", "哪些",
    "一个", "一种", "一些", "许多", "很多", "大量", "部分",
    "没有", "不是", "就是", "只是", "但是", "可是", "然而",
    "如果", "因为", "所以", "虽然", "而且", "并且", "或者",
    "时候", "地方", "方式", "情况", "过程", "结果",
    "开始", "之后", "之前", "之中", "之间", "之后",
    "进行", "通过", "使用", "利用", "采用", "进入",
    "发现", "提出", "建立", "形成", "成为", "作为",
    "发展", "变化", "产生", "出现", "存在",
    "所谓", "可谓", "可谓", "可谓", "可谓",
}

# ── 常见停用后缀模式 ──────────────────────────────────────
GENERIC_PATTERNS = [
    r'^[的了是在有这不那很和与及]',  # 单字虚词开头
    r'^[一二三四五六七八九十百千万亿]',  # 数字开头
    r'^[东西南北前后左右内外中旁上下里外前后]',  # 方位单字开头
]


def is_stopword(word: str) -> bool:
    if word in STOPWORDS:
        return True
    for pat in GENERIC_PATTERNS:
        if re.match(pat, word):
            return True
    return False


# ── 方法 A：AI 提取（框架） ────────────────────────────────
def extract_by_ai(source_dir: Path, output_path: Path):
    """AI 提取模式：生成供 Claude 处理的脚本框架。

    此模式需要配合 LLM 调用完成实体提取。此处生成一个中间表示，
    包含每个章节的统计摘要，供后续 AI 处理步骤使用。
    """
    chapters = {}
    files = sorted(source_dir.glob("*.txt")) + sorted(source_dir.glob("*.md"))

    if not files:
        print(f"错误: {source_dir} 中没有 .txt 或 .md 文件", file=sys.stderr)
        sys.exit(1)

    for f in files:
        text = f.read_text(encoding="utf-8")
        paras = [p.strip() for p in text.split("\n\n") if p.strip()]
        chapters[f.name] = {
            "chars": len(text),
            "paragraphs": len(paras),
            "preview": paras[:5] if len(paras) > 5 else paras,
        }

    result = {
        "method": "AI",
        "source": str(source_dir),
        "chapters": len(chapters),
        "chapter_summaries": chapters,
        "note": "此输出为 AI 提取的中间摘要。后续步骤需逐章调用 LLM 提取实体并合并。",
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"AI 提取中间摘要已写入 {output_path}")
    print(f"  共 {len(chapters)} 章，请在此基础上逐章调用 LLM 提取实体。")


# ── 方法 B：高频词提取 ────────────────────────────────────
def extract_by_frequency(source_path: Path, output_path: Path,
                         min_freq: int = 3, top_n: int = 2000):
    """基于词频统计的候选提取。"""
    text = source_path.read_text(encoding="utf-8")

    # 提取 2-6 字中文词
    words = re.findall(r'[一-鿿]{2,6}', text)
    freq = Counter(words)

    # 过滤停用词
    candidates = [(w, c) for w, c in freq.most_common(top_n * 2)
                  if c >= min_freq and not is_stopword(w)]

    # 截取 top N
    candidates = candidates[:top_n]

    result = {
        "method": "frequency",
        "source": str(source_path),
        "total_candidates": len(candidates),
        "min_freq": min_freq,
        "candidates": [{"name": w, "count": c} for w, c in candidates],
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"高频候选提取完成，写入 {output_path}")
    print(f"  共 {len(candidates)} 个候选（最小频次: {min_freq}）")


# ── 方法 C：从 entity_index 汇总 ──────────────────────────
def extract_from_index(index_path: Path, output_path: Path):
    """从 entity_index JSON 汇总所有实体。"""
    idx = json.loads(index_path.read_text(encoding="utf-8"))

    all_entities = set()
    type_counts: dict[str, int] = {}

    for type_name, entities in idx.items():
        if isinstance(entities, dict):
            all_entities.update(entities.keys())
            type_counts[type_name] = len(entities)
        elif isinstance(entities, list):
            all_entities.update(entities)
            type_counts[type_name] = len(entities)

    result = {
        "method": "entity_index",
        "source": str(index_path),
        "total_entities": len(all_entities),
        "type_counts": type_counts,
        "entities": sorted(all_entities),
    }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"entity_index 汇总完成，写入 {output_path}")
    print(f"  共 {len(all_entities)} 个实体，{len(type_counts)} 个类型")


def main():
    ap = argparse.ArgumentParser(description="从语料中提取候选实体")
    ap.add_argument("--source", type=str, help="语料目录（方法 A/B）或文件路径（方法 B）")
    ap.add_argument("--output", type=str, default="candidates.json", help="输出 JSON 路径")
    ap.add_argument("--method", type=str, choices=["AI", "freq", "index"],
                    default="AI", help="提取方法（默认 AI）")
    ap.add_argument("--min-freq", type=int, default=3, help="最小频次（方法 B，默认 3）")
    ap.add_argument("--top-n", type=int, default=2000, help="最大候选数（方法 B，默认 2000）")
    ap.add_argument("--entity-index", type=str, help="entity_index 路径（方法 C）")
    args = ap.parse_args()

    if args.method == "AI":
        if not args.source:
            print("错误: AI 模式需要 --source 指定语料目录", file=sys.stderr)
            sys.exit(1)
        source_dir = Path(args.source)
        if not source_dir.is_dir():
            print(f"错误: {source_dir} 不是有效的目录", file=sys.stderr)
            sys.exit(1)
        extract_by_ai(source_dir, Path(args.output))

    elif args.method == "freq":
        if not args.source:
            print("错误: freq 模式需要 --source 指定语料文件", file=sys.stderr)
            sys.exit(1)
        source_path = Path(args.source)
        if not source_path.is_file():
            print(f"错误: {source_path} 不是有效的文件", file=sys.stderr)
            sys.exit(1)
        extract_by_frequency(source_path, Path(args.output),
                             min_freq=args.min_freq, top_n=args.top_n)

    elif args.method == "index":
        if not args.entity_index:
            print("错误: index 模式需要 --entity-index", file=sys.stderr)
            sys.exit(1)
        extract_from_index(Path(args.entity_index), Path(args.output))


if __name__ == "__main__":
    main()
