#!/usr/bin/env python3
"""
discover_wanted.py — 发现被引用但无对应页面的词条（broken wikilinks）。

数据依赖:
  reads: wiki/public/pages/*.md — 扫描 [[wikilink]] 引用
  reads: wiki/public/pages.json — 页面注册表
  reads: 章节页面高频词（Phase 2 语料驱动）
  writes: stdout（broken link 列表），不修改文件

两阶段策略：
  Phase 1: 扫描所有 [[wikilink]] 找无对应页的 broken links（引用驱动）
  Phase 2: 若 Phase 1 结果不足，扫描章节页面高频词（语料驱动）

用法:
    python3 discover_wanted.py --top 60
    python3 discover_wanted.py [--top N]
    python3 discover_wanted.py --json
    python3 discover_wanted.py --corpus-only
输出:
    引用次数  词条名
    8        深蓝
    6        明斯基
    ...
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

WIKILINK_RE = re.compile(r'\[\[([^\[\]|]+?)(?:\|[^\[\]]+?)?\]\]')
FRONTMATTER_RE = re.compile(r'\A---\s*\n.*?\n---\s*\n', re.DOTALL)

# 人名/词条候选高频词的过滤：忽略通用词
STOPWORDS = {
    '他', '她', '它', '的', '了', '是', '在', '有', '不', '也', '都', '而',
    '这', '那', '就', '被', '与', '对', '从', '为', '以', '上', '下', '中',
    '大', '小', '来', '去', '说', '道', '看', '见', '听', '知', '如',
    '其', '之', '或', '等', '自', '已', '又', '再', '更', '便', '却', '只',
    '人工智能', '人工智能学', '机器学习', '深度学习',  # 已有页面的常见词
    '人工智能简史', '石头记',
}


def _flatten_label(label):
    """YAML 将未引号的 [[name]] 解析为嵌套列表 [['name']]，递归展平为字符串。"""
    if isinstance(label, str):
        return label
    if isinstance(label, list):
        for item in label:
            result = _flatten_label(item)
            if result:
                return result
    return ''


def load_page_ids(pages_root: Path) -> set[str]:
    ids: set[str] = set()
    for f in pages_root.rglob('*.md'):
        pid = str(f.relative_to(pages_root).with_suffix(''))
        # 规范化：去除因 butler 历史 bug 产生的 [[ ]] 文件名包裹
        clean_pid = pid.replace('[[', '').replace(']]', '')
        ids.add(clean_pid)
        text = f.read_text(encoding='utf-8')
        m = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
        if m and yaml:
            try:
                front = yaml.safe_load(m.group(1)) or {}
                label = front.get('label', '')
                if label:
                    ids.add(_flatten_label(label))
                for alias in (front.get('aliases') or []):
                    if isinstance(alias, str):
                        ids.add(alias)
            except Exception:
                pass
    return ids


def scan_broken_links(pages_root: Path, top: int) -> list[tuple[str, int]]:
    """扫描所有页面的 broken wikilink，按引用次数排序。"""
    existing = load_page_ids(pages_root)
    wanted: Counter = Counter()
    for f in pages_root.rglob('*.md'):
        text = f.read_text(encoding='utf-8')
        body = FRONTMATTER_RE.sub('', text)
        for m in WIKILINK_RE.finditer(body):
            target = m.group(1).strip()
            if target not in existing and target not in STOPWORDS:
                wanted[target] += 1
    return wanted.most_common(top)


def scan_chapter_entities(pages_root: Path, top: int, min_freq: int = 3) -> list[tuple[str, int]]:
    """从章节页面提取高频人名/地名候选（章节页面中不含 wikilink，直接扫描文本）。"""
    existing = load_page_ids(pages_root)
    freq: Counter = Counter()

    # 扫描章节页面（第NNN回.md）
    for f in sorted(pages_root.glob('第*.md')):
        text = f.read_text(encoding='utf-8')
        body = FRONTMATTER_RE.sub('', text)
        # 简单的2-4字词提取（中文名字长度）
        for word in re.findall(r'[一-鿿]{2,4}', body):
            if word not in existing and word not in STOPWORDS:
                freq[word] += 1

    return [(w, c) for w, c in freq.most_common(top * 5) if c >= min_freq][:top]


def main():
    ap = argparse.ArgumentParser(description='发现人工智能简史待创建词条')
    ap.add_argument('--pages', default=str(PAGES_DIR))
    ap.add_argument('--top', type=int, default=30)
    ap.add_argument('--min-freq', type=int, default=3)
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--corpus-only', action='store_true', help='只做章节频率扫描')
    args = ap.parse_args()

    pages_root = Path(args.pages)

    results = []

    if not args.corpus_only:
        broken = scan_broken_links(pages_root, args.top)
        for slug, count in broken:
            results.append({'slug': slug, 'count': count, 'source': 'broken-link'})

    if len(results) < args.top:
        need = args.top - len(results)
        existing_slugs = {r['slug'] for r in results}
        corpus_cands = scan_chapter_entities(pages_root, need * 2, args.min_freq)
        for slug, count in corpus_cands:
            if slug not in existing_slugs:
                results.append({'slug': slug, 'count': count, 'source': 'corpus-freq'})
                if len(results) >= args.top:
                    break

    if args.json:
        print(json.dumps(results[:args.top], ensure_ascii=False, indent=2))
    else:
        print(f"{'引用次数':<6}  词条名")
        for r in results[:args.top]:
            print(f"  {r['count']:<6d}  {r['slug']}")
        print(f'\n[共 {len(results)} 个待建词条]', file=sys.stderr)


if __name__ == '__main__':
    main()
