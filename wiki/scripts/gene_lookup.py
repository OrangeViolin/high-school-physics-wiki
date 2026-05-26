#!/usr/bin/env python3
"""gene_lookup.py — 基于 _KEYWORDS.md 的 gene 查找工具。

用法:
    python3 wiki/scripts/gene_lookup.py <query>
    python3 wiki/scripts/gene_lookup.py <query> --group CHK
    python3 wiki/scripts/gene_lookup.py <query> --top 5

按 keywords → triggers → aliases 三级优先级匹配，返回最佳匹配 gene。
"""
from __future__ import annotations
import argparse, re, sys, yaml
from pathlib import Path
from collections import Counter


def load_index(path: str | Path = "skills/gene/_KEYWORDS.md") -> list[dict]:
    p = Path(path)
    if not p.exists():
        print(f"✗ 索引文件不存在: {p}", file=sys.stderr)
        sys.exit(1)
    with open(p, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data if isinstance(data, list) else []


def tokenize(text: str) -> set[str]:
    """将查询文本分词，提取英文词（>=3字母）和中文双字以上词组。"""
    tokens = set()
    for m in re.finditer(r'[a-zA-Z]{3,}', text):
        tokens.add(m.group().lower())
    chars = re.findall(r'[一-鿿]', text)
    for i in range(len(chars)):
        if i + 2 <= len(chars):
            tokens.add(chars[i] + chars[i + 1])
        if i + 3 <= len(chars):
            tokens.add(chars[i] + chars[i + 1] + chars[i + 2])
    return tokens


def score_entry(entry: dict, query_tokens: set[str]) -> int:
    """对单个 gene 计算匹配分数。keywords 命中 = 3，aliases 命中 = 2，triggers 命中 = 2。"""
    score = 0
    for kw in entry.get("keywords", []):
        kw_tokens = tokenize(str(kw))
        match_count = len(kw_tokens & query_tokens)
        score += match_count * 3

    for alias in entry.get("aliases", []):
        alias_tokens = tokenize(str(alias))
        match_count = len(alias_tokens & query_tokens)
        score += match_count * 2

    for trigger in entry.get("triggers", []):
        trigger_tokens = tokenize(str(trigger))
        match_count = len(trigger_tokens & query_tokens)
        score += match_count * 2

    # 额外加分：id 或 group 直接匹配
    gid = str(entry.get("id", "")).lower()
    group = str(entry.get("group", "")).lower()
    for qt in query_tokens:
        if qt in gid:
            score += 1
        if qt == group:
            score += 3

    return score


def main() -> None:
    ap = argparse.ArgumentParser(description="Gene 查找工具")
    ap.add_argument("query", help="搜索查询")
    ap.add_argument("--index", default="skills/gene/_KEYWORDS.md",
                    help="_KEYWORDS.md 路径")
    ap.add_argument("--group", default="", help="按 group 过滤")
    ap.add_argument("--top", type=int, default=10, help="返回前 N 个结果（默认 10）")
    ap.add_argument("--show-all", action="store_true", help="显示完整条目信息")
    args = ap.parse_args()

    index = load_index(args.index)
    if not index:
        print("✗ 索引为空", file=sys.stderr)
        sys.exit(1)

    query_tokens = tokenize(args.query)
    if not query_tokens:
        print("⚠ 查询未包含有效关键词（需要英文>=3字母或中文双字以上）", file=sys.stderr)
        sys.exit(1)

    scored = []
    for entry in index:
        if args.group and entry.get("group", "").lower() != args.group.lower():
            continue
        s = score_entry(entry, query_tokens)
        if s > 0:
            scored.append((s, entry))

    scored.sort(key=lambda x: (-x[0], x[1].get("id", "")))

    if not scored:
        print("  (无匹配)")
        return

    print(f"找到 {len(scored)} 个匹配（显示前 {args.top}）:\n")
    for score, entry in scored[:args.top]:
        gid = entry["id"]
        group = entry.get("group", "")
        wu = entry.get("wu", "?")
        brief = entry.get("brief", "")
        print(f"  [{score:3d}] {gid} ({group}, wu={wu})")
        if args.show_all and brief:
            print(f"        {brief}")
    print()


if __name__ == "__main__":
    main()
