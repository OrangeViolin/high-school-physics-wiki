#!/usr/bin/env python3
"""PN→页面 全覆盖映射表生成脚本。

输出（到 output-dir）：
1. pn_coverage.csv      — 每个段落的引用状态（所有 PN）
2. pn_uncovered.csv     — 未被任何页面引用的段落
3. page_pn_stats.csv    — 每个页面的引用统计

用法：
  python3 pn_coverage_mapping.py
  python3 pn_coverage_mapping.py --pages-dir wiki/public/pages --registry wiki/public/pages.json
  python3 pn_coverage_mapping.py --output-dir /tmp/pn-report

⚠️ 弃用说明：本脚本使用遗留三段 PN 格式 (VOL-PAGE-PARA)，与 data-pn.md
定义的 NNN-PPP(-SSS)? 标准格式不兼容。未迁移至 pn_patterns.py 共享正则。
如需继续使用，请迁移至 pn_patterns.PN_ANCHOR_RE / PN_CITE_RE。
"""
import os
import re
import csv
import json
import argparse
from collections import defaultdict
from pathlib import Path
from page_utils import get_wiki_root, get_pages, get_registry, get_wiki_data, strip_wikilinks

# ── Default paths (override via CLI) ───────────────────────────────────────────
WIKI_ROOT = get_wiki_root()
DEFAULT_PAGES_DIR = str(get_pages(WIKI_ROOT))
DEFAULT_REGISTRY = str(get_registry(WIKI_ROOT))
DEFAULT_OUTPUT_DIR = str(get_wiki_data(WIKI_ROOT))

# Regex: PN anchor [B-CC-PPP] in chapter pages
PN_ANCHOR_RE = re.compile(r'\[(\d+)-(\d{2,4})-(\d{3})\]')
# Regex: PN citation （B-CC-PPP）in content pages
PN_CITE_RE = re.compile(r'（(\d+)-(\d{2,4})-(\d{3})）')


def parse_frontmatter(text):
    """Parse YAML frontmatter between --- markers."""
    if not text.startswith('---'):
        return {}
    end = text.find('---', 3)
    if end == -1:
        return {}
    fm = {}
    for line in text[3:end].strip().split('\n'):
        m = re.match(r'(\w+):\s*(.*)', line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val.startswith('[') and val.endswith(']'):
                try:
                    val = eval(val)
                except Exception:
                    pass
            fm[key] = val
    return fm


def extract_pn_anchors(text):
    """Extract all PN anchors and their paragraph text from a chapter page."""
    results = []
    lines = text.split('\n')
    fm_count = 0
    current_pn = None
    current_text = []

    for line in lines:
        if line.strip() == '---':
            fm_count += 1
            continue
        if fm_count < 2:
            continue

        m = PN_ANCHOR_RE.match(line.strip())
        if m:
            if current_pn:
                results.append((current_pn, ' '.join(current_text).strip()))
            current_pn = f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
            rest = PN_ANCHOR_RE.sub('', line.strip(), count=1).strip()
            rest = strip_wikilinks(rest, prefer="page")
            current_text = [rest]
        elif current_pn and line.strip():
            text_clean = strip_wikilinks(line.strip(), prefer="page")
            current_text.append(text_clean)

    if current_pn:
        results.append((current_pn, ' '.join(current_text).strip()))

    return results


def extract_citations(text):
    """Extract all PN citations from a page."""
    return [f"{m.group(1)}-{m.group(2)}-{m.group(3)}" for m in PN_CITE_RE.finditer(text)]


def main():
    parser = argparse.ArgumentParser(description='PN 全覆盖映射表生成')
    parser.add_argument('--pages-dir', default=DEFAULT_PAGES_DIR, help='页面目录')
    parser.add_argument('--registry', default=DEFAULT_REGISTRY, help='pages.json 路径')
    parser.add_argument('--output-dir', default=DEFAULT_OUTPUT_DIR, help='输出目录')
    args = parser.parse_args()

    pages_dir = args.pages_dir
    registry_path = args.registry
    output_dir = args.output_dir
    os.makedirs(output_dir, exist_ok=True)

    # Load registry
    with open(registry_path, 'r', encoding='utf-8') as f:
        registry = json.load(f)

    # Step 1: Scan all pages
    print("扫描页面...")
    all_files = [f for f in os.listdir(pages_dir) if f.endswith('.md')]
    print(f"  共 {len(all_files)} 个 .md 文件")

    # Step 2: Categorize pages (chapter vs content)
    chapter_pages = {}
    content_pages = {}

    for fname in all_files:
        fpath = os.path.join(pages_dir, fname)
        with open(fpath, 'r', encoding='utf-8') as f:
            text = f.read()
        fm = parse_frontmatter(text)
        page_id = fm.get('id', fname[:-3])
        page_type = fm.get('type', '')

        if page_type == 'chapter':
            anchors = extract_pn_anchors(text)
            chapter_pages[page_id] = {
                'label': fm.get('label', page_id),
                'type': page_type,
                'anchors': anchors,
            }
        elif page_type not in ('redirect', 'deleted', 'skill'):
            citations = extract_citations(text)
            content_pages[page_id] = {
                'label': fm.get('label', page_id),
                'type': page_type,
                'citations': citations,
            }

    print(f"  章节页: {len(chapter_pages)}")
    print(f"  内容页: {len(content_pages)}")

    # Step 3: Build PN→page mapping
    pn_to_pages = defaultdict(list)
    page_to_pns = defaultdict(list)

    for page_id, info in content_pages.items():
        for pn in info['citations']:
            pn_to_pages[pn].append(page_id)
            page_to_pns[page_id].append(pn)

    # Step 4: Build complete PN list from chapter pages
    all_pns = {}
    pn_to_chapter = {}
    chapter_to_pns = defaultdict(list)

    for page_id, info in chapter_pages.items():
        for pn, text in info['anchors']:
            all_pns[pn] = text
            pn_to_chapter[pn] = page_id
            chapter_to_pns[page_id].append(pn)

    print(f"\n  总段落数 (PN): {len(all_pns)}")
    print(f"  已引用 PNs: {len(pn_to_pages)}")
    print(f"  未引用 PNs: {len(all_pns) - len(pn_to_pages)}")

    # Step 5: Write pn_coverage.csv
    csv_path = os.path.join(output_dir, 'pn_coverage.csv')
    with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['pn', 'chapter_page', 'paragraph_text',
                        'cited_pages_count', 'cited_pages', 'coverage_status'])

        for pn in sorted(all_pns.keys(), key=lambda x: tuple(int(y) for y in x.split('-'))):
            text = all_pns[pn]
            chapter_page = pn_to_chapter.get(pn, '')
            citing_pages = pn_to_pages.get(pn, [])
            cited_count = len(citing_pages)
            cited_pages_str = '; '.join(citing_pages)
            status = 'covered' if cited_count > 0 else 'uncovered'
            text_short = text[:200].replace('\n', ' ').replace('\r', '')
            writer.writerow([pn, chapter_page, text_short,
                           cited_count, cited_pages_str, status])

    print(f"\n  → pn_coverage.csv 已写入 ({csv_path})")

    # Step 6: Write pn_uncovered.csv
    uncovered_path = os.path.join(output_dir, 'pn_uncovered.csv')
    uncovered_count = 0
    with open(uncovered_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['pn', 'chapter_page', 'paragraph_text'])

        for pn in sorted(all_pns.keys(), key=lambda x: tuple(int(y) for y in x.split('-'))):
            if pn not in pn_to_pages:
                text = all_pns[pn]
                chapter_page = pn_to_chapter.get(pn, '')
                text_short = text[:200].replace('\n', ' ').replace('\r', '')
                writer.writerow([pn, chapter_page, text_short])
                uncovered_count += 1

    print(f"  → pn_uncovered.csv 已写入 ({uncovered_count} 行, {uncovered_path})")

    # Step 7: Write page_pn_stats.csv
    stats_path = os.path.join(output_dir, 'page_pn_stats.csv')
    with open(stats_path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['page_id', 'label', 'type', 'pn_count', 'unique_pn_count',
                        'pn_density_per_100chars'])

        for page_id in sorted(content_pages.keys()):
            info = content_pages[page_id]
            pns = page_to_pns.get(page_id, [])
            unique_pns = set(pns)

            fpath = os.path.join(pages_dir, f"{page_id}.md")
            page_text = ''
            if os.path.exists(fpath):
                with open(fpath, 'r', encoding='utf-8') as f:
                    raw = f.read()
                fm_end = raw.find('---', 3)
                if fm_end != -1:
                    page_text = raw[fm_end+3:]

            density = round(len(unique_pns) / max(len(page_text), 1) * 100, 2) if page_text else 0
            writer.writerow([page_id, info['label'], info['type'],
                           len(pns), len(unique_pns), density])

    print(f"  → page_pn_stats.csv 已写入 ({stats_path})")

    # Step 8: Summary
    print("\n" + "=" * 60)
    print("覆盖统计摘要")
    print("=" * 60)
    print(f"总段落数:           {len(all_pns)}")
    covered_count = len(pn_to_pages)
    print(f"已引用段落数:       {covered_count} ({covered_count/max(len(all_pns),1)*100:.1f}%)")
    uncov = len(all_pns) - covered_count
    print(f"未引用段落数:       {uncov} ({uncov/max(len(all_pns),1)*100:.1f}%)")
    print(f"内容页总数:         {len(content_pages)}")
    print(f"有引用内容的页数:   {sum(1 for p in page_to_pns.values() if p)}")
    print(f"无引用内容的页数:   {sum(1 for p in page_to_pns.values() if not p)}")

    coverage_rates = []
    for pns in page_to_pns.values():
        if pns:
            coverage_rates.append(len(set(pns)))
    if coverage_rates:
        print(f"\n页面引用 PN 数分布:")
        print(f"  平均:   {sum(coverage_rates)/len(coverage_rates):.1f}")
        print(f"  中位数: {sorted(coverage_rates)[len(coverage_rates)//2]}")
        print(f"  最大:   {max(coverage_rates)}")
        print(f"  PN≥50: {sum(1 for c in coverage_rates if c >= 50)}")


if __name__ == '__main__':
    main()
