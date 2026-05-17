#!/usr/bin/env python3
"""
年份页面语义查询注入脚本。
自动从 pages.json 中查询某年的出生、逝世、事件、出版物等结构化数据，
并更新 year-YYYY.md 页面。

用法:
  python3 wiki/scripts/butler/year_enricher.py 1942          # 只处理 1942
  python3 wiki/scripts/butler/year_enricher.py --all         # 处理所有已有 year-* 页面
  python3 wiki/scripts/butler/year_enricher.py --missing     # 处理缺少 semantic 数据的年份
  python3 wiki/scripts/butler/year_enricher.py --scan        # 扫描哪些年有数据但无年份页
"""

import json
import os
import sys
import re
import datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from page_utils import get_wiki_root, get_pages, get_registry

WIKI_ROOT = get_wiki_root()
SITE_DIR = str(get_pages(WIKI_ROOT))
REGISTRY = str(get_registry(WIKI_ROOT))

def load_registry():
    with open(REGISTRY) as f:
        return json.load(f)

def get_year_from_slug(slug):
    m = re.match(r'year-(\d{4})', slug)
    return int(m.group(1)) if m else None

def build_alias_index(pages):
    """构建别名→规范slug映射，用于去重"""
    alias_map = {}
    for slug, info in pages.items():
        for alias in info.get('aliases', []):
            if isinstance(alias, str):
                alias_map[alias.lower()] = slug
            elif isinstance(alias, dict):
                for k in alias:
                    alias_map[k.lower()] = slug
    return alias_map

def dedup_slugs(slugs, pages, alias_map):
    """如果同一实体有多个slug（中英文），只保留中文slug"""
    # Build a graph of equivalent slugs via shared aliases
    slug_aliases = {}
    for slug in slugs:
        info = pages.get(slug, {})
        aliases = set()
        for a in info.get('aliases', []):
            if isinstance(a, str):
                aliases.add(a.lower())
            elif isinstance(a, dict):
                for k in a:
                    aliases.add(k.lower())
        aliases.add(info.get('label', slug).lower())
        slug_aliases[slug] = aliases

    # Group slugs that share any alias or label
    groups = []
    used = set()
    for slug in slugs:
        if slug in used:
            continue
        group = [slug]
        used.add(slug)
        for other in slugs:
            if other in used:
                continue
            if slug_aliases[slug] & slug_aliases[other]:
                group.append(other)
                used.add(other)
        groups.append(group)

    # For each group, pick the best slug: prefer Chinese-id slug
    result = []
    for group in groups:
        # Pick the one whose id == label (Chinese native slug) if available
        chosen = None
        for slug in group:
            info = pages.get(slug, {})
            if slug == info.get('label', ''):
                chosen = slug
                break
        if not chosen:
            # Pick the one with shorter id (likely Chinese)
            chosen = min(group, key=lambda s: len(s))
        result.append(chosen)

    return sorted(result)

def collect_year_data(pages, year, alias_map):
    """从 pages.json 收集某年的结构化数据"""
    births = []
    deaths = []
    events = []
    publications = []

    for slug, info in pages.items():
        ptype = info.get('type')
        # person: born/died
        if ptype == 'person':
            if info.get('born') == year:
                births.append(slug)
            if info.get('died') == year:
                deaths.append(slug)
        # event
        elif ptype == 'event':
            if info.get('year') == year:
                events.append(slug)
        # reference with publication year
        elif ptype == 'reference':
            ref_year = info.get('year')
            if ref_year and str(ref_year) == str(year):
                publications.append(slug)

    return {
        'births': dedup_slugs(sorted(set(births)), pages, alias_map),
        'deaths': dedup_slugs(sorted(set(deaths)), pages, alias_map),
        'events': dedup_slugs(sorted(set(events)), pages, alias_map),
        'publications': dedup_slugs(sorted(set(publications)), pages, alias_map),
    }

def read_existing_content(fpath):
    """读取已经存在的年份页面，返回 frontmatter 和 body，body 不含 frontmatter 和末尾的语义查询节"""
    if not os.path.exists(fpath):
        return None, None
    with open(fpath) as f:
        text = f.read()
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', text, re.DOTALL)
    if not m:
        return None, text
    front_yaml = m.group(1)
    body = m.group(2)
    # Remove existing semantic query section if any
    body = re.sub(r'\n## 语义查询\n.*?(?=\n## |\Z)', '', body, flags=re.DOTALL)
    return front_yaml, body.strip()

def build_frontmatter(year, data, pages):
    """构建 frontmatter"""
    tags = ["年度进展", "索引"]
    # Add first notable birth/event as tag
    for slug in data['births'][:1]:
        info = pages.get(slug, {})
        label = info.get('label', slug)
        if label and len(label) <= 10:
            tags.append(label)

    has_content = bool(data['births'] or data['deaths'] or data['events'] or data['publications'])
    return f"""---
id: year-{year}
type: year
label: "{year}年"
description: "{year}年人工智能领域年度进展，涵盖出生、逝世、事件、出版物等"
tags: [{', '.join(tags)}]
quality: {"standard" if has_content else "basic"}
---"""

def build_year_page_md(year, data, pages):
    """为全新年份页生成完整内容（含手工节，不含语义查询节）"""
    lines = [f"# {year}年 年度进展", ""]
    # Births
    if data['births']:
        lines.append("## 出生"); lines.append("")
        for slug in data['births']:
            info = pages.get(slug, {}); label = info.get('label', slug); desc = info.get('description', '')
            lines.append(f"- [[{slug}|{label}]] — {desc}" if desc else f"- [[{slug}|{label}]]")
        lines.append("")
    # Deaths
    if data['deaths']:
        lines.append("## 逝世"); lines.append("")
        for slug in data['deaths']:
            info = pages.get(slug, {}); label = info.get('label', slug); desc = info.get('description', '')
            lines.append(f"- [[{slug}|{label}]] — {desc}" if desc else f"- [[{slug}|{label}]]")
        lines.append("")
    # Events
    if data['events']:
        lines.append("## 重要事件"); lines.append("")
        for slug in data['events']:
            info = pages.get(slug, {}); label = info.get('label', slug); desc = info.get('description', '')
            lines.append(f"- [[{slug}|{label}]] — {desc}" if desc else f"- [[{slug}|{label}]]")
        lines.append("")
    # Publications
    if data['publications']:
        lines.append("## 重要出版物"); lines.append("")
        for slug in data['publications']:
            info = pages.get(slug, {}); label = info.get('label', slug); desc = info.get('description', '')
            lines.append(f"- [[{slug}|{label}]] — {desc}" if desc else f"- [[{slug}|{label}]]")
        lines.append("")
    # See also
    lines.append("## 参见"); lines.append("")
    for dy in [year-1, year+1]:
        if os.path.exists(f"{SITE_DIR}/year-{dy}.md"):
            lines.append(f"- [[year-{dy}|{dy}年]]")
    lines.append("")
    return '\n'.join(lines)

def build_semantic_section(year, data, pages):
    """构建语义查询附加节"""
    lines = ["## 语义查询", ""]
    lines.append("> 以下数据由系统自动从 Wiki 结构化数据中查询生成。")
    lines.append("")

    for category, icon, field in [
        ('出生', '👶', 'births'),
        ('逝世', '🕯', 'deaths'),
        ('重要事件', '📌', 'events'),
        ('重要出版物', '📖', 'publications'),
    ]:
        items = data.get(field, [])
        if items:
            lines.append(f"### {icon} {category}")
            lines.append("")
            for slug in items:
                info = pages.get(slug, {})
                label = info.get('label', slug)
                desc = info.get('description', '')
                if desc:
                    lines.append(f"- [[{slug}|{label}]] — {desc}")
                else:
                    lines.append(f"- [[{slug}|{label}]]")
            lines.append("")

    if lines[-1] == "":
        lines.pop()

    return '\n'.join(lines)

def update_year_page(year, data, pages):
    """更新年份页面，采用附加模式：保留已有内容，追加语义查询节"""
    fpath = f"{SITE_DIR}/year-{year}.md"
    frontmatter = build_frontmatter(year, data, pages)
    semantic_section = build_semantic_section(year, data, pages)

    # Check if existing content has more than just semantic section
    existing_front, existing_body = read_existing_content(fpath)

    if existing_front and existing_body:
        # Append semantic section to manually-crafted content
        # Remove old semantic query section if it exists
        body_clean = re.sub(r'\n## 语义查询\n.*', '', existing_body, flags=re.DOTALL).strip()
        new_content = f"---\n{existing_front.lstrip('---\n')}\n---\n\n{body_clean}\n\n{semantic_section}\n"
    else:
        # New page: generate full content (semantic section already integrated in sections)
        new_content = frontmatter + '\n' + build_year_page_md(year, data, pages) + '\n'

    if os.path.exists(fpath):
        with open(fpath) as f:
            old_content = f.read()
        if old_content == new_content:
            print(f"  ⏭️  year-{year}: 无变化")
            return False
        old_size = os.path.getsize(fpath)
        with open(fpath, 'w') as f:
            f.write(new_content)
        print(f"  ✅ year-{year}: {old_size}→{len(new_content)}B (+{len(new_content)-old_size})")
        return True
    else:
        with open(fpath, 'w') as f:
            f.write(new_content)
        print(f"  🆕 year-{year}: 新建 {len(new_content)}B")
        return True

def scan_missing_years(data):
    """扫描哪些年份有数据但没有年份页面"""
    pages = data.get('pages', {})
    years_with_data = set()
    for slug, info in pages.items():
        ptype = info.get('type')
        if ptype == 'person':
            for field in ['born', 'died']:
                y = info.get(field)
                if y and isinstance(y, int) and 1800 < y < 2030:
                    years_with_data.add(y)
        elif ptype == 'event':
            y = info.get('year')
            if y and isinstance(y, int) and 1800 < y < 2030:
                years_with_data.add(y)
        elif ptype == 'reference':
            y = info.get('year')
            if y and isinstance(y, (int, str)) and str(y).isdigit() and 1800 < int(y) < 2030:
                years_with_data.add(int(y))

    existing_years = set()
    for f in os.listdir(SITE_DIR):
        m = re.match(r'year-(\d{4})\.md', f)
        if m:
            existing_years.add(int(m.group(1)))

    missing = sorted(years_with_data - existing_years)
    return missing, sorted(years_with_data), sorted(existing_years)

def main():
    registry = load_registry()
    pages = registry.get('pages', {})
    alias_map = build_alias_index(pages)

    args = sys.argv[1:]

    if '--scan' in args:
        missing, all_years, existing = scan_missing_years(registry)
        print(f"有数据的年份: {len(all_years)}")
        print(f"已有年份页: {len(existing)}")
        print(f"缺少年份页: {len(missing)}")
        for y in missing:
            data = collect_year_data(pages, y, alias_map)
            has = sum(len(v) for v in data.values())
            print(f"  year-{y}: {has} 条数据")
        return

    if '--missing' in args:
        missing, _, _ = scan_missing_years(registry)
        years = missing
    elif '--all' in args:
        years = sorted(set(
            int(re.match(r'year-(\d{4})', f).group(1))
            for f in os.listdir(SITE_DIR)
            if re.match(r'year-(\d{4})\.md', f)
        ))
    else:
        years = [int(a) for a in args if a.isdigit()]

    if not years:
        print("用法: python3 year_enricher.py <YEAR|--all|--missing|--scan>")
        return

    changed = 0
    for year in years:
        data = collect_year_data(pages, year, alias_map)
        if update_year_page(year, data, pages):
            changed += 1

    print(f"\n共修改 {changed}/{len(years)} 个年份页面")

if __name__ == '__main__':
    main()
