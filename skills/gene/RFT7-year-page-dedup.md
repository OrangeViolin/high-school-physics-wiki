---
id: RFT7-year-page-dedup
group: RFT
wu: 30
diff_limit: 每轮全库扫描一次
sources: [shiji-kb]
scope: general
applicable: true
origin: "ai-history wiki year页面存在三层冗余：born/died/event三个::: query块重复展示同一人物事件，清理为单一聚合视图；2026-05 实践"
tags: [evolve, fix, entity, batch]
born: 2026-05-12---

# RFT7 year-page-dedup — 年份页三层冗余清理

**定义**：审查并清理 `type=year` 页面中三类重复展示问题：`born`/`died`/`event` 三个 `::: query` 块各自独立触发导致同一人物事件被重复展示，合并为聚合单一视图。

## 冗余类型

```python
# 年份页典型冗余示例（1956年）
"""
::: query
type=person AND born=1956
:::

::: query  
type=event AND year=1956
:::

::: query
type=reference AND year=1956
:::
"""
# 问题：某人物词条同时有 born=1956 和参与了 year=1956 的事件，
# 将在同一年份页中出现2次

# 三层冗余场景：
# 1. born 块 + event 块 同时包含同一 slug（该人物有出生年条目也有该年事件）
# 2. event 块 + reference 块 同时包含某论文发表（event 描述含论文标题，reference 也按年份出现）
# 3. 同一事件被记录为 event 词条 AND concept 词条的 era=1956年代
```

## 查重分析

```python
def analyze_year_page_duplicates(
    year: int,
    pages_json: dict
) -> dict:
    """
    分析某年份页面的潜在重复条目
    """
    results = {
        'born_slugs': set(),
        'died_slugs': set(),
        'event_slugs': set(),
        'reference_slugs': set(),
        'duplicates': []
    }
    
    for slug, info in pages_json.items():
        if info.get('born') == year:
            results['born_slugs'].add(slug)
        if info.get('died') == year:
            results['died_slugs'].add(slug)
        if info.get('year') == year:
            if info.get('type') == 'event':
                results['event_slugs'].add(slug)
            elif info.get('type') == 'reference':
                results['reference_slugs'].add(slug)
    
    # 检测重复：在事件中出现的人物，也在 born/died 中
    event_persons = set()
    for event_slug in results['event_slugs']:
        event_info = pages_json.get(event_slug, {})
        # 事件词条的人物关联
        event_persons.update(extract_linked_persons(event_slug, pages_json))
    
    born_event_overlap = results['born_slugs'] & event_persons
    if born_event_overlap:
        results['duplicates'].append({
            'type': 'born_event_overlap',
            'slugs': list(born_event_overlap)
        })
    
    return results
```

## 年份页聚合视图重构

```python
YEAR_PAGE_UNIFIED_TEMPLATE = """## {year}年概览

::: query
(type=event OR type=reference) AND year={year} ORDER BY type ASC
:::

## 出生

::: query
type=person AND born={year}
:::

## 逝世

::: query
type=person AND died={year}
:::
"""

def rebuild_year_page(year: int, pages_dir: str) -> str:
    """重建年份页为去重的聚合视图"""
    slug = str(year)
    existing_content = read_page(slug, pages_dir)
    
    # 提取 frontmatter（保留）
    fm_match = re.match(r'^---\n(.*?)\n---(.*)$', existing_content, re.DOTALL)
    frontmatter = fm_match.group(1) if fm_match else ''
    
    new_body = YEAR_PAGE_UNIFIED_TEMPLATE.format(year=year)
    return f'---\n{frontmatter}\n---\n{new_body}'
```

## WU 说明

30 WU（179个年份页扫描 10 WU + 重复分析 10 WU + 聚合视图重构 10 WU）。
