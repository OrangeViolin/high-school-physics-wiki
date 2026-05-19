---
id: MEA1-coverage-statistics
group: MEA
wu: 15
diff_limit: 每次计算当前快照
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb SKILL_08b1 标注完成情况统计——130 章四维统计（字级/实体级/章节级/专题级）方法论；2026-05 移植
tags: [discover, scan, coverage, quality]
born: 2026-05-17
---

# MEA1 coverage-statistics — Wiki 内容覆盖度统计

**定义**：对 wiki 全库进行内容覆盖度量化统计，产出页面分布、质量分布、实体密度、链接密度等多维指标，跟踪 wiki 成熟度随时间的变化。

## 统计维度

```python
COVERAGE_DIMENSIONS = {
    'pages': '页面统计——各类型数量、总页面数、存根比',
    'quality': '质量分布——各质量等级页面数量',
    'content': '内容深度——引文/链接/字段填充率',
    'entity': '实体密度——页面间 wikilink 密度',
}
```

## 统计指标

### 1. 页面级统计

```python
def count_pages_by_type(pages_json: dict) -> dict:
    """按 type 统计页面数量"""
    type_counts = defaultdict(int)
    redirects = 0
    for slug, info in pages_json.items():
        if info.get('redirect'):
            redirects += 1
            continue
        t = info.get('type', 'unknown')
        type_counts[t] += 1
    type_counts['_redirect'] = redirects
    type_counts['_total'] = len(pages_json)
    return dict(type_counts)
```

### 2. 质量分布统计

```python
def quality_distribution(pages_json: dict) -> dict:
    """统计各质量等级的页面数量"""
    QUALITY_LABELS = {
        'premium': '旗舰',
        'featured': '精选',
        'standard': '标准',
        'basic': '基础',
        'stub': '存根',
        None: '未标注',
    }
    dist = defaultdict(int)
    for info in pages_json.values():
        if info.get('redirect'):
            continue
        q = info.get('quality')
        dist[QUALITY_LABELS.get(q, '未知')] += 1
    return dict(dist)
```

### 3. 字段填充率

```python
def field_fill_rate(pages_json: dict, fields: list[str]) -> dict:
    """计算关键 frontmatter 字段的填充率"""
    total = sum(1 for info in pages_json.values() if not info.get('redirect'))
    result = {}
    for field in fields:
        filled = sum(1 for info in pages_json.values()
                     if not info.get('redirect') and info.get(field))
        result[field] = {
            'filled': filled,
            'total': total,
            'rate': round(filled / total * 100, 1) if total else 0,
        }
    return result
```

### 4. 内容密度指标

```python
def content_depth_metrics(pages_dir: str, pages_json: dict) -> dict:
    """计算引文/链接/章节等深度指标"""
    total_md_size = 0
    total_char_count = 0
    total_links = 0
    total_citations = 0
    page_count = 0

    for slug in pages_json:
        page_path = Path(f'{pages_dir}/{slug}.md')
        if not page_path.exists():
            continue
        text = page_path.read_text(encoding='utf-8')
        total_char_count += len(text)
        page_count += 1

        # 统计 wikilink [[...]]
        total_links += len(re.findall(r'\[\[([^\]]+)\]\]', text))
        # 统计引用 (→Section or PN标记)
        citations = re.findall(r'（\d{3}-\d{3}）', text)
        # 统计 blockquote (> ...)
        blockquotes = len(re.findall(r'^> ', text, re.MULTILINE))
        total_citations += len(citations)

    avg = lambda v: round(v / page_count, 1) if page_count else 0
    return {
        'total_pages_analyzed': page_count,
        'total_characters': total_char_count,
        'avg_characters_per_page': avg(total_char_count),
        'total_wikilinks': total_links,
        'avg_wikilinks_per_page': avg(total_links),
        'total_citations': total_citations,
        'avg_citations_per_page': avg(total_citations),
        'avg_blockquotes_per_page': avg(blockquotes),
    }
```

## 趋势追踪

```python
def save_coverage_snapshot(
    stats: dict,
    history_file: str = 'docs/coverage-history.json'
):
    """追加覆盖度快照到历史文件，用于趋势追踪"""
    history = []
    if Path(history_file).exists():
        history = json.loads(Path(history_file).read_text())

    snapshot = {
        'date': datetime.date.today().isoformat(),
        **stats,
    }
    history.append(snapshot)
    Path(history_file).write_text(
        json.dumps(history, ensure_ascii=False, indent=2)
    )
```

## 典型输出

```
MEA1 覆盖度报告：YYYY-MM-DD
────────────────────────────────
页面统计:
  总页面: 150（含 12 redirect）
  按类型: concept=58, person=42, event=18, chapter=12, ...
  存根比: 18.0%（27/150）

质量分布:
  premium=2, featured=15, standard=48, basic=60, stub=25

字段填充率:
  description: 85.3%
  aliases: 42.7%
  tags: 31.3%
  image: 12.0%

内容深度:
  平均字数/页: 820
  平均 wikilink/页: 7.3
  平均引文/页: 2.1

与上次比较 (2026-05-01):
  +12 页面 (+8.7%)
  description 填充率 +5.2%
  wikilink 密度 +0.8/页
────────────────────────────────
```

## 脚本

```bash
# 全量覆盖度统计
python wiki/scripts/coverage_stats.py

# 输出 JSON 格式（便于程序消费）
python wiki/scripts/coverage_stats.py --format json

# 基于已有 pages.json（无需实时扫描）
python wiki/scripts/coverage_stats.py --registry docs/wiki/pages.json --pages-dir docs/wiki/pages
```

## WU 说明

15 WU（全库扫描 5 WU + 指标计算 5 WU + 报告生成 3 WU + 趋势快照 2 WU）。
