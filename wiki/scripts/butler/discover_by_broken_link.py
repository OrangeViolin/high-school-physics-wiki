#!/usr/bin/env python3
"""
discover_by_broken_link.py — 扫描 broken wikilinks，发现被引用但无对应页面的词条。
原名为 discover_wanted.py，2026-05-30 重命名以准确反映功能。
停用词 2026-05-30 从代码内联迁移至 data/scan_blacklist.txt。

数据依赖:
  reads: pages/*.md — 扫描所有 [[wikilink]] 引用
  reads: data/scan_blacklist.txt — 扫描黑名单 + 通用停用词，# 开头的行为注释，命中即跳过
  writes: stdout，不修改文件

用法:
    python3 discover_by_broken_link.py --top 60
    python3 discover_by_broken_link.py --json
输出:
    引用次数  词条名
    8         deep-blue
    6         minsky
    ...

注：type:chapter 页面的 LLM 词条发现由 SCN28 gene 在执行时直接完成，不经本脚本。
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
    print('[warn] pyyaml 未安装，label/alias 将无法加载，结果可能不准确', file=sys.stderr)

try:
    import jieba
    _JIEBA_AVAILABLE = True
except ImportError:
    jieba = None
    _JIEBA_AVAILABLE = False

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_data_dir

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)
BLACKLIST_PATH = get_data_dir(WIKI_ROOT) / 'scan_blacklist.txt'

WIKILINK_RE = re.compile(r'\[\[([^\[\]|]+?)(?:\|[^\[\]]+?)?\]\]')
FRONTMATTER_RE = re.compile(r'\A---\s*\n.*?\n---\s*\n', re.DOTALL)

# 停用词已迁移至 data/scan_blacklist.txt，与 SCN6 维护的实体黑名单合并加载。
# 详见 load_blacklist()。
_ZH_ONLY_RE = re.compile(r'^[一-鿿]+$')


def _cjk_len(s: str) -> int:
    """计算字符串的终端显示宽度（CJK 字符占两列）。"""
    return sum(2 if '一' <= c <= '鿿' or '　' <= c <= '〿' else 1 for c in s)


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


def load_pages(pages_root: Path) -> set[str]:
    """
    扫描页面目录，返回所有已知 id / label / alias 的集合（用于 broken-link 检测）。
    """
    existing: set[str] = set()

    for f in pages_root.rglob('*.md'):
        pid = str(f.relative_to(pages_root).with_suffix(''))
        clean_pid = pid.replace('[[', '').replace(']]', '')
        existing.add(clean_pid)
        existing.add(clean_pid.lower())
        existing.add(f.stem)
        existing.add(f.stem.lower())

        text = f.read_text(encoding='utf-8')
        m = re.match(r'\A---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
        if m and yaml:
            try:
                front = yaml.safe_load(m.group(1)) or {}
                label = front.get('label', '')
                if label:
                    flat = _flatten_label(label)
                    existing.add(flat)
                    existing.add(flat.lower())
                for alias in (front.get('aliases') or []):
                    if isinstance(alias, str):
                        existing.add(alias)
                        existing.add(alias.lower())
            except Exception:
                pass

    return existing


def load_blacklist(path: Path) -> set[str]:
    """
    读取扫描黑名单 + 停用词（纯文本文件，每行一个 slug，# 开头的行为注释）。
    文件不存在时返回空集合。匹配时 case-insensitive。
    """
    blacklist: set[str] = set()
    if not path.exists():
        return blacklist
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        blacklist.add(line)
        blacklist.add(line.lower())
    return blacklist


def scan_broken_links(pages_root: Path, existing: set[str], top: int,
                      blacklist: set[str] | None = None) -> list[tuple[str, int]]:
    """扫描所有页面的 broken wikilink，按引用次数排序。"""
    blacklist = blacklist or set()
    wanted: Counter = Counter()
    for f in pages_root.rglob('*.md'):
        text = f.read_text(encoding='utf-8')
        body = FRONTMATTER_RE.sub('', text)
        for m in WIKILINK_RE.finditer(body):
            target = m.group(1).strip()
            tlow = target.lower()
            if tlow in existing or tlow in blacklist:
                continue
            wanted[target] += 1
    return wanted.most_common(top)


def _validate_candidates(candidates: list[tuple[str, int]]) -> list[tuple[str, int]]:
    """
    对候选词做完整性校验：jieba 将中文候选切成 3+ 片时丢弃（截断拼接的概率高）。
    """
    if not _JIEBA_AVAILABLE:
        return candidates

    valid = []
    for word, count in candidates:
        if not _ZH_ONLY_RE.match(word):
            valid.append((word, count))
            continue
        tokens = [t for t in jieba.cut(word) if t.strip()]
        if len(tokens) <= 2 or len(word) >= 6:
            valid.append((word, count))
    return valid


def main():
    ap = argparse.ArgumentParser(description='扫描 broken wikilinks，发现待建词条')
    ap.add_argument('--pages', default=str(PAGES_DIR), help='页面目录路径')
    ap.add_argument('--top', type=int, default=30, help='返回结果数量上限')
    ap.add_argument('--json', action='store_true', help='以 JSON 格式输出到 stdout')
    ap.add_argument('--output-json', type=str, default=None,
                    help='以 JSON 格式写入指定文件路径')
    ap.add_argument('--blacklist', default=str(BLACKLIST_PATH),
                    help='黑名单路径（纯文本，# 注释，每行一个 slug）')
    args = ap.parse_args()

    pages_root = Path(args.pages)
    existing = load_pages(pages_root)
    blacklist = load_blacklist(Path(args.blacklist))

    broken = _validate_candidates(
        scan_broken_links(pages_root, existing, args.top, blacklist=blacklist)
    )
    results = [{'slug': slug, 'count': count, 'source': 'broken-link'} for slug, count in broken]

    if args.output_json:
        Path(args.output_json).write_text(
            json.dumps(results, ensure_ascii=False, indent=2), encoding='utf-8'
        )

    if args.json or args.output_json:
        if not args.output_json:
            print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        header = '引用次数'
        pad = _cjk_len(header)
        print(f"{header}  词条名")
        for r in results:
            count_str = str(r['count'])
            spacing = ' ' * (pad - len(count_str))
            print(f"  {count_str}{spacing}  {r['slug']}")
        print(f'\n[共 {len(results)} 个待建词条]', file=sys.stderr)


if __name__ == '__main__':
    main()
