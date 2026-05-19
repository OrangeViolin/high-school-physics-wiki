#!/usr/bin/env python3
"""
build_kb.py — 从语义标记推理知识库

从 pages/*.md 提取 [[rel::target]] 语义标记，
加载关系本体 (semantic-relations.json)，多轮推理至不动点，
输出 inferred.json（增量推理字段）。

依赖：先运行 build_registry.py 生成 pages.json + alias_index

用法：
    python3 wiki/scripts/build_kb.py [--relations wiki/data/semantic-relations.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from page_utils import get_wiki_root, get_pages, get_registry, get_wiki_data, strip_frontmatter

WIKI_ROOT = get_wiki_root()

# 匹配 [[rel::target]] 和 [[rel::target|display]]
SEMANTIC_RE = re.compile(
    r"\[\[([^\[\]|:]+?)::([^\[\]|]+?)(?:\|([^\[\]]+?))?\]\]"
)


def load_json(path: Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def resolve(target_raw: str, alias_index: dict, pages: dict) -> str | None:
    """将目标名称解析为 page id，优先级：精确 pid → alias_index"""
    t = target_raw.strip()
    if t in pages:
        return t
    return alias_index.get(t)


def main():
    ap = argparse.ArgumentParser(description="构建 inferred.json 知识库")
    ap.add_argument("--relations",
                    default=str(WIKI_ROOT / "wiki/data/semantic-relations.json"),
                    help="关系本体文件")
    args = ap.parse_args()

    pages_root = get_pages(WIKI_ROOT)
    relations_path = Path(args.relations)
    registry_path = get_registry(WIKI_ROOT)
    out_path = get_wiki_data(WIKI_ROOT) / 'inferred.json'

    if not pages_root.is_dir():
        print(f"[error] pages dir not found: {pages_root}", file=sys.stderr)
        sys.exit(1)
    if not relations_path.is_file():
        print(f"[error] relations file not found: {relations_path}", file=sys.stderr)
        sys.exit(1)
    if not registry_path.is_file():
        print(f"[error] pages.json not found: {registry_path}\n"
              f"Run build_registry.py first.", file=sys.stderr)
        sys.exit(1)

    # ── 加载数据 ──
    relations = load_json(relations_path)
    registry = load_json(registry_path)
    alias_index = registry.get("alias_index", {})
    pages_registry = registry.get("pages", {})

    # ── 第一遍：提取 base facts ──
    facts: set[tuple[str, str, str]] = set()  # (source_pid, predicate, target_pid)

    for md_file in sorted(pages_root.rglob("*.md")):
        rel_path = md_file.relative_to(pages_root)
        src_pid = str(rel_path.with_suffix(""))
        text = md_file.read_text(encoding="utf-8")
        body = strip_frontmatter(text)

        for match in SEMANTIC_RE.finditer(body):
            rel_type = match.group(1).strip()
            target_raw = match.group(2).strip()

            if rel_type not in relations:
                continue

            target_pid = resolve(target_raw, alias_index, pages_registry)
            if not target_pid:
                print(f"[warn] {src_pid}: cannot resolve target "
                      f"'{target_raw}' in [[{rel_type}::{target_raw}]]",
                      file=sys.stderr)
                continue

            facts.add((src_pid, rel_type, target_pid))

    print(f"[kb] {len(facts)} base facts extracted", file=sys.stderr)

    # ── 多轮推理至不动点 ──
    round_num = 0
    while True:
        round_num += 1
        changed = False
        new_facts: set[tuple[str, str, str]] = set()

        for s, p, o in facts:
            entry = relations.get(p)
            if not entry:
                continue

            # 规则 1：父类继承（parent 上提）
            parent = entry.get("parent")
            if parent and parent in relations:
                if (s, parent, o) not in facts:
                    new_facts.add((s, parent, o))
                    changed = True

            # 规则 2：逆关系（inverse）
            inverse = entry.get("inverse")
            if inverse and inverse in relations:
                if (o, inverse, s) not in facts:
                    new_facts.add((o, inverse, s))
                    changed = True

        if not changed:
            break

        facts.update(new_facts)
        print(f"[kb]  round {round_num}: +{len(new_facts)} inferred facts",
              file=sys.stderr)

    print(f"[kb] fixpoint reached after {round_num} round(s), "
          f"{len(facts)} total facts", file=sys.stderr)

    # ── 聚合 facts → kb.pages 结构 ──
    kb_pages: dict[str, dict[str, list[str]]] = defaultdict(
        lambda: defaultdict(list)
    )

    for s, p, o in sorted(facts):
        o_label = pages_registry.get(o, {}).get("label", o)
        if o_label not in kb_pages[s][p]:
            kb_pages[s][p].append(o_label)

    # 转回普通 dict
    kb_pages_out = {}
    for pid in sorted(kb_pages):
        kb_pages_out[pid] = dict(kb_pages[pid])

    # ── 输出 inferred.json ──
    kb = {
        "version": 1,
        "generated": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "schema": relations,
        "pages": kb_pages_out,
    }

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(kb, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"[ok] inferred.json → {out_path} "
          f"({len(kb_pages_out)} pages, {len(facts)} facts)")


if __name__ == "__main__":
    main()
