#!/usr/bin/env python3
"""
discover_wanted.py — 扫描 broken wikilinks，发现被引用但无对应页面的词条。

数据依赖:
  reads: pages/*.md — 扫描所有 [[wikilink]] 引用
  writes: stdout，不修改文件

用法:
    python3 discover_wanted.py --top 60
    python3 discover_wanted.py --json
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
from page_utils import get_wiki_root, get_pages

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

WIKILINK_RE = re.compile(r'\[\[([^\[\]|]+?)(?:\|[^\[\]]+?)?\]\]')
FRONTMATTER_RE = re.compile(r'\A---\s*\n.*?\n---\s*\n', re.DOTALL)

STOPWORDS = {
    # 中文虚词——代词
    '我', '你', '您', '他', '她', '它', '们',
    # 助词/语气词
    '的', '了', '着', '过', '吧', '呢', '啊', '嘛',
    # 判断/存在
    '是', '有', '无', '非',
    # 副词
    '不', '也', '都', '而', '就', '又', '再', '更', '便', '却', '只', '亦',
    # 连词
    '与', '及', '和', '或', '且', '但', '虽', '然', '若', '故', '因', '即',
    # 介词
    '在', '对', '从', '为', '以', '于', '由', '向', '将', '被', '并', '乃',
    # 方位/方向
    '上', '下', '中', '前', '后', '内', '外', '间', '来', '去',
    # 指示词
    '这', '那', '此', '该',
    # 文言虚词
    '其', '之', '乎', '者', '焉', '哉', '凡', '如',
    # 程度/范围
    '大', '小', '多', '少', '等', '各', '某',
    # 动词（过于通用）
    '说', '看', '见', '听', '知', '自',
    # 时间/数量单位（单字不成词条）
    '年', '月', '日', '时', '人', '事', '物',
    # English function words
    'the', 'a', 'an', 'and', 'or', 'but', 'of', 'in', 'on', 'at', 'to',
    'for', 'with', 'by', 'from', 'is', 'are', 'was', 'were', 'be', 'been',
    'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
    'should', 'may', 'might', 'this', 'that', 'these', 'those', 'it', 'its',
    'he', 'she', 'they', 'we', 'i', 'as', 'if', 'not', 'also', 'then',
    'see', 'cf', 'via', 'per', 'vs', 'et', 'al',
}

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


def scan_broken_links(pages_root: Path, existing: set[str], top: int) -> list[tuple[str, int]]:
    """扫描所有页面的 broken wikilink，按引用次数排序。"""
    wanted: Counter = Counter()
    for f in pages_root.rglob('*.md'):
        text = f.read_text(encoding='utf-8')
        body = FRONTMATTER_RE.sub('', text)
        for m in WIKILINK_RE.finditer(body):
            target = m.group(1).strip()
            if target.lower() not in existing and target.lower() not in STOPWORDS:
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
    ap.add_argument('--json', action='store_true', help='以 JSON 格式输出')
    args = ap.parse_args()

    pages_root = Path(args.pages)
    existing = load_pages(pages_root)

    broken = _validate_candidates(scan_broken_links(pages_root, existing, args.top))
    results = [{'slug': slug, 'count': count, 'source': 'broken-link'} for slug, count in broken]

    if args.json:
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
