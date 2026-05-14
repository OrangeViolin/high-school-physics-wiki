#!/usr/bin/env python3
"""页面 7 维叙事质量评估工具。

基于精品页质量标准，对每个页面从以下 7 个维度进行自动评分：
1. 完整性 (Completeness)     — 引文覆盖度
2. 原文引用 (Citation)        — PN/blockquote 引用量
3. 多角度 (Multi-perspective) — 跨章节/部分分布
4. 叙事结构 (Narrative)       — 章节层次与篇幅
5. 互联性 (Connectivity)      — wikilink 密度
6. 分析深度 (Analysis)        — 分析性章节识别
7. 数据支撑 (Data)            — 量化数据与统计

输出:
  1. quality_assessment.csv     — 每页 7 维评分 + 总分
  2. quality_priority_list.csv  — 需优先升级的页面清单

用法:
  python3 quality_assessment_7d.py
  python3 quality_assessment_7d.py --pages-dir wiki/public/pages --registry wiki/public/pages.json
  python3 quality_assessment_7d.py --output-dir /tmp/qc
"""
import os
import re
import json
import csv
import argparse
from collections import Counter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, '..'))
DEFAULT_PAGES_DIR = os.path.join(PROJECT_DIR, 'public', 'pages')
DEFAULT_REGISTRY = os.path.join(PROJECT_DIR, 'public', 'pages.json')
DEFAULT_OUTPUT_DIR = os.path.join(PROJECT_DIR, 'public', 'data')

SKIP_TYPES = {'chapter', 'redirect', 'deleted', 'skill', 'list'}

# 分析性章节关键词（可通过 --analysis-keywords 自定义）
DEFAULT_ANALYSIS_KEYWORDS = [
    '意义', '影响', '评价', '分析', '解读', '主题', '哲学', '思考',
    '解读', '启示', '历史', '对比', '演化', '结局', '命运', '贡献',
    '特征', '本质', '原理', '机制', '关系', '区别', '争议', '局限',
    '对应', '隐喻', '象征', '代表',
]


def extract_pn_citations(text):
    """提取所有 PN 引用（B-CC-PPP 格式）。"""
    return re.findall(r'（(\d+)-(\d{2,4})-(\d{3})）', text)


def count_blockquotes(text):
    """统计 blockquote 行数（> 开头的行）。"""
    return len(re.findall(r'^\s*>', text, re.MULTILINE))


def extract_h2_sections(text):
    """提取所有 h2 标题。"""
    return re.findall(r'^##\s+(.+)$', text, re.MULTILINE)


def count_wikilinks(text):
    """统计 wikilink 数量。"""
    return len(re.findall(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', text))


def extract_frontmatter(text):
    """提取 frontmatter 字段。"""
    fm = {}
    m = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
    if m:
        for line in m.group(1).split('\n'):
            kv = re.match(r'(\w+):\s*(.*)', line)
            if kv:
                fm[kv.group(1)] = kv.group(2).strip()
    return fm


def prose_length(text):
    """计算纯文本长度（不含 frontmatter / wikilink 标记）。"""
    text = re.sub(r'^---.*?---\s*', '', text, flags=re.DOTALL)
    text = re.sub(r'\[\[([^|\]]+)\|?[^\]]*\]\]', r'\1', text)
    text = re.sub(r'^\s*>\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'^#+\s*', '', text, flags=re.MULTILINE)
    text = re.sub(r'\s+', '', text)
    return len(text)


def assess_page(pid, info, pages_dir, analysis_keywords):
    """对单个页面进行 7 维评估，返回评分 dict。"""
    fpath = os.path.join(pages_dir, f"{pid}.md")
    if not os.path.exists(fpath):
        return None

    with open(fpath, 'r', encoding='utf-8') as f:
        raw = f.read()

    fm = extract_frontmatter(raw)
    pn_cites = extract_pn_citations(raw)
    unique_pns = set(f"{b}-{c}-{p}" for b, c, p in pn_cites)
    pn_count = len(unique_pns)

    # 跨章节分布
    total_chapters = len(set(f"{b}-{c}" for b, c, p in pn_cites))

    sections = extract_h2_sections(raw)
    blockquotes = count_blockquotes(raw)
    wikilinks = count_wikilinks(raw)
    prose = prose_length(raw)

    # 维度 1: 完整性 (Completeness)
    completeness = 0
    if pn_count >= 10: completeness = 10
    elif pn_count >= 5: completeness = 7
    elif pn_count >= 3: completeness = 5
    elif pn_count >= 1: completeness = 3
    if total_chapters >= 3: completeness = min(completeness + 2, 10)
    elif total_chapters >= 2: completeness = min(completeness + 1, 10)

    # 维度 2: 原文引用 (Citation)
    citation = 0
    if pn_count >= 20: citation = 10
    elif pn_count >= 10: citation = 8
    elif pn_count >= 5: citation = 6
    elif pn_count >= 3: citation = 4
    elif pn_count >= 1: citation = 2
    if blockquotes >= 5: citation = min(citation + 2, 10)
    elif blockquotes >= 3: citation = min(citation + 1, 10)

    # 维度 3: 多角度 (Multi-perspective)
    multi = 0
    if total_chapters >= 5: multi = 10
    elif total_chapters >= 3: multi = 7
    elif total_chapters >= 2: multi = 5
    elif total_chapters >= 1: multi = 2

    # 维度 4: 叙事结构 (Narrative Structure)
    narr = 0
    h2_count = len(sections)
    if h2_count >= 6: narr = 10
    elif h2_count >= 4: narr = 8
    elif h2_count >= 3: narr = 6
    elif h2_count >= 2: narr = 4
    elif h2_count >= 1: narr = 2
    if prose >= 2000: narr = min(narr + 2, 10)
    elif prose >= 1000: narr = min(narr + 1, 10)

    # 维度 5: 互联性 (Connectivity)
    conn = 0
    if wikilinks >= 20: conn = 10
    elif wikilinks >= 10: conn = 8
    elif wikilinks >= 5: conn = 6
    elif wikilinks >= 3: conn = 4
    elif wikilinks >= 1: conn = 2

    # 维度 6: 分析深度 (Analysis Depth)
    analysis = 0
    analysis_sections = [s for s in sections if any(kw in s for kw in analysis_keywords)]
    if len(analysis_sections) >= 2: analysis = 10
    elif len(analysis_sections) >= 1: analysis = 7
    elif prose >= 1500 and h2_count >= 3: analysis = 5
    elif prose >= 800: analysis = 3

    # 维度 7: 数据支撑 (Data)
    data_score = 0
    if total_chapters >= 2: data_score += 3
    if prose >= 1500: data_score += 2
    if pn_count >= 10: data_score += 2
    if blockquotes >= 3: data_score += 2
    if any('相关' in s for s in sections): data_score += 1
    data_score = min(data_score, 10)

    total = completeness + citation + multi + narr + conn + analysis + data_score

    if total >= 60: quality_level = 'premium'
    elif total >= 45: quality_level = 'featured'
    elif total >= 30: quality_level = 'standard'
    elif total >= 15: quality_level = 'basic'
    else: quality_level = 'stub'

    return {
        'page_id': pid,
        'label': info.get('label', pid),
        'type': fm.get('type', info.get('type', '')),
        'pn_count': pn_count,
        'chapters_covered': total_chapters,
        'h2_count': h2_count,
        'blockquotes': blockquotes,
        'wikilinks': wikilinks,
        'prose_len': prose,
        'completeness': completeness,
        'citation': citation,
        'multi_perspective': multi,
        'narrative': narr,
        'connectivity': conn,
        'analysis': analysis,
        'data_score': data_score,
        'total_score': total,
        'quality_level': quality_level,
    }


def main():
    parser = argparse.ArgumentParser(description='7 维叙事质量评估')
    parser.add_argument('--pages-dir', default=DEFAULT_PAGES_DIR, help='页面目录')
    parser.add_argument('--registry', default=DEFAULT_REGISTRY, help='pages.json 路径')
    parser.add_argument('--output-dir', default=DEFAULT_OUTPUT_DIR, help='输出目录')
    parser.add_argument('--skip-types', nargs='*', default=list(SKIP_TYPES), help='跳过的页面类型')
    parser.add_argument('--analysis-keywords', nargs='*', default=DEFAULT_ANALYSIS_KEYWORDS,
                       help='分析性章节关键词')
    args = parser.parse_args()

    pages_dir = args.pages_dir
    registry_path = args.registry
    output_dir = args.output_dir
    os.makedirs(output_dir, exist_ok=True)

    with open(registry_path, 'r', encoding='utf-8') as f:
        registry = json.load(f)

    skip_types = set(args.skip_types)
    analysis_kw = args.analysis_keywords or DEFAULT_ANALYSIS_KEYWORDS

    print("评估页面叙事质量...\n")

    results = []
    for pid, info in registry['pages'].items():
        if info.get('type') in skip_types:
            continue
        r = assess_page(pid, info, pages_dir, analysis_kw)
        if r:
            results.append(r)

    print(f"评估页面数: {len(results)}\n")

    results.sort(key=lambda r: r['total_score'], reverse=True)

    # 质量等级分布
    levels = Counter(r['quality_level'] for r in results)
    print("=== 质量等级分布 ===")
    for level in ['premium', 'featured', 'standard', 'basic', 'stub']:
        count = levels.get(level, 0)
        pct = count / len(results) * 100
        print(f"  {level}: {count} ({pct:.1f}%)")

    # Premium 页面
    premium = [r for r in results if r['quality_level'] == 'premium']
    print(f"\n=== 已达 premium 精品质量的页面 ({len(premium)}) ===")
    for r in premium[:10]:
        print(f"  {r['page_id']} ({r['type']}): 总分 {r['total_score']}, PN={r['pn_count']}, h2={r['h2_count']}")

    # 升级候选
    upgrade_candidates = [r for r in results if r['quality_level'] == 'featured']
    upgrade_candidates.sort(key=lambda r: r['total_score'], reverse=True)
    print(f"\n=== 优先升级至 premium 精品的页面 ({len(upgrade_candidates)}) ===")
    for r in upgrade_candidates[:20]:
        gaps = []
        dims = {'completeness': '完整性', 'citation': '引用', 'multi_perspective': '多角度',
               'narrative': '叙事', 'connectivity': '互联', 'analysis': '分析'}
        for key, name in dims.items():
            if r[key] < 6:
                gaps.append(name)
        print(f"  {r['page_id']} ({r['type']}): 总分 {r['total_score']}, 缺口: {', '.join(gaps)}")

    # 短板页面
    weak_pages = [r for r in results if r['quality_level'] in ('basic', 'stub')]
    weak_pages.sort(key=lambda r: r['total_score'])
    print(f"\n=== 亟需改进的页面 ({len(weak_pages)} 页, 前 20) ===")
    for r in weak_pages[:20]:
        print(f"  {r['page_id']} ({r['type']}): 总分 {r['total_score']}, PN={r['pn_count']}, 字数={r['prose_len']}")

    # 写入 CSV
    csv_path = os.path.join(output_dir, 'quality_assessment.csv')
    fields = ['page_id', 'label', 'type', 'pn_count', 'chapters_covered',
              'h2_count', 'blockquotes', 'wikilinks', 'prose_len',
              'completeness', 'citation', 'multi_perspective', 'narrative',
              'connectivity', 'analysis', 'data_score', 'total_score', 'quality_level']
    with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for r in results:
            writer.writerow({k: r[k] for k in fields})
    print(f"\n  → quality_assessment.csv 已写入 ({len(results)} 行)")

    # 优先升级清单
    priority_path = os.path.join(output_dir, 'quality_priority_list.csv')
    with open(priority_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['page_id', 'type', 'total_score', 'gap_dimensions',
                        'pn_count', 'h2_count', 'prose_len', 'priority'])
        for r in upgrade_candidates:
            gaps = []
            for key, name in [('completeness', '完整性'), ('citation', '引用'),
                            ('multi_perspective', '多角度'), ('narrative', '叙事'),
                            ('connectivity', '互联'), ('analysis', '分析')]:
                if r[key] < 6:
                    gaps.append(name)
            priority = 'HIGH' if r['total_score'] >= 50 else 'MEDIUM' if r['total_score'] >= 40 else 'LOW'
            writer.writerow([r['page_id'], r['type'], r['total_score'],
                           '; '.join(gaps), r['pn_count'], r['h2_count'],
                           r['prose_len'], priority])
    print(f"  → quality_priority_list.csv 已写入 ({len(upgrade_candidates)} 行)")


if __name__ == '__main__':
    main()
