#!/usr/bin/env python3
"""智能缺口分析：将未引用段落匹配到最相关的已有页面。

原理：
1. 提取每个未引用段落的文本
2. 用 TF-IDF 和关键词匹配计算与已有页面的相似度
3. 按优先级排序的填补建议

输出: pn_gap_priority.csv — 按 priority_score 排序的填补建议

用法：
  python3 content_gap_analysis.py
  python3 content_gap_analysis.py --pages-dir wiki/public/pages --registry wiki/public/pages.json
  python3 content_gap_analysis.py --uncovered-csv /tmp/pn_report/pn_uncovered.csv --output /tmp/rescue
"""
import csv
import os
import re
import json
import argparse
from collections import defaultdict, Counter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.normpath(os.path.join(SCRIPT_DIR, '..'))
DEFAULT_PAGES_DIR = os.path.join(PROJECT_DIR, 'public', 'pages')
DEFAULT_REGISTRY = os.path.join(PROJECT_DIR, 'public', 'pages.json')
DEFAULT_DATA_DIR = os.path.join(PROJECT_DIR, 'public', 'data')
DEFAULT_UNCOVERED = os.path.join(DEFAULT_DATA_DIR, 'pn_uncovered.csv')
DEFAULT_OUTPUT = os.path.join(DEFAULT_DATA_DIR, 'pn_gap_priority.csv')


def extract_keywords(text, max_words=20):
    """提取有意义的关键词（中文 + 英文）。"""
    text = re.sub(r'[^\w一-鿿]', ' ', text)
    words = text.split()
    stopwords = set('的了是在有和不也这就那一个我对与中被可要把为出而').union(
        set('吧吗啊呢呀哦嗯哈呵哎喂哼啊哈'))
    keywords = [w for w in words if len(w) >= 2 and w not in stopwords]
    return Counter(keywords)


def compute_page_fingerprints(pages_dir, registry):
    """为每个非章节页构建关键词指纹（label + description + tags + aliases）。"""
    page_info = {}
    for pid, info in registry['pages'].items():
        page_info[pid] = {
            'label': info.get('label', pid),
            'type': info.get('type', ''),
            'tags': info.get('tags', []),
            'aliases': info.get('aliases', []),
            'description': info.get('description', ''),
        }

    fingerprints = {}
    for pid, info in page_info.items():
        if info['type'] in ('chapter', 'redirect', 'deleted', 'skill'):
            continue
        text_pool = (info['label'] + ' ' +
                    info['description'] + ' ' +
                    ' '.join(info['tags']) + ' ' +
                    ' '.join(info['aliases']))
        fingerprints[pid] = extract_keywords(text_pool)
    return fingerprints


def best_page_for_text(text, page_fps):
    """计算一段文本最匹配的页面，返回 (page_id, score)。"""
    text_kw = extract_keywords(text)
    if not text_kw:
        return None, 0

    best_pid = None
    best_score = 0

    for pid, fp_kw in page_fps.items():
        overlap = set(text_kw.keys()) & set(fp_kw.keys())
        if not overlap:
            continue
        score = sum(text_kw[w] * fp_kw[w] for w in overlap)
        score /= max(sum(text_kw.values()), 1)
        if score > best_score:
            best_score = score
            best_pid = pid

    return best_pid, best_score


def main():
    parser = argparse.ArgumentParser(description='内容缺口分析 — 未引用段落匹配已有页面')
    parser.add_argument('--pages-dir', default=DEFAULT_PAGES_DIR, help='页面目录')
    parser.add_argument('--registry', default=DEFAULT_REGISTRY, help='pages.json 路径')
    parser.add_argument('--uncovered-csv', default=DEFAULT_UNCOVERED, help='pn_uncovered.csv 路径')
    parser.add_argument('--output', default=DEFAULT_OUTPUT, help='输出 CSV 路径')
    args = parser.parse_args()

    pages_dir = args.pages_dir
    registry_path = args.registry
    uncovered_csv = args.uncovered_csv
    output_csv = args.output

    # Load registry
    with open(registry_path, 'r', encoding='utf-8') as f:
        registry = json.load(f)

    print("构建页面指纹...")
    page_fps = compute_page_fingerprints(pages_dir, registry)
    print(f"  内容页指纹: {len(page_fps)} 个")

    if not os.path.exists(uncovered_csv):
        print(f"ERROR: {uncovered_csv} 不存在。请先运行 pn_coverage_mapping.py 生成未引用段落表。")
        return

    with open(uncovered_csv, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        uncovered = list(reader)

    print(f"  未引用段落: {len(uncovered)} 个\n")
    print("匹配段落到最佳页面...")

    results = []
    for row in uncovered:
        pn = row['pn']
        text = row['paragraph_text']
        chapter_page = row.get('chapter_page', '')

        best_pid, score = best_page_for_text(text, page_fps)
        suggestion = 'add_to_existing' if best_pid and score > 0.05 else 'consider_new_page'
        score_display = round(score, 4) if best_pid else 0

        results.append({
            'pn': pn,
            'chapter_page': chapter_page,
            'text_preview': text[:100].replace('\n', ' '),
            'best_page': best_pid or 'N/A',
            'match_score': score_display,
            'suggestion': suggestion,
        })

    results.sort(key=lambda r: r['match_score'], reverse=True)

    os.makedirs(os.path.dirname(output_csv) or '.', exist_ok=True)
    with open(output_csv, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=[
            'pn', 'chapter_page', 'text_preview',
            'best_page', 'match_score', 'suggestion'])
        writer.writeheader()
        for r in results:
            writer.writerow(r)

    print(f"  → {output_csv} 已写入 ({len(results)} 行)\n")

    high_conf = [r for r in results if r['match_score'] > 0.1]
    medium_conf = [r for r in results if 0.05 < r['match_score'] <= 0.1]
    new_page = [r for r in results if r['suggestion'] == 'consider_new_page']

    print(f"=== 缺口优先级统计 ===")
    print(f"  高置信度匹配 (score>0.1):     {len(high_conf)} 段 — 可直接添加入匹配页面")
    print(f"  中置信度匹配 (0.05<score≤0.1): {len(medium_conf)} 段 — 需人工确认")
    print(f"  建议新建页面:                  {len(new_page)} 段 — 无高匹配页面")

    if high_conf:
        print(f"\n=== 高置信度缺口 TOP 20 ===\n")
        for r in high_conf[:20]:
            print(f"  {r['pn']} ({r['chapter_page']})")
            print(f"    匹配页: {r['best_page']} (score={r['match_score']})")
            print(f"    原文: {r['text_preview']}")
            print()


if __name__ == '__main__':
    main()
