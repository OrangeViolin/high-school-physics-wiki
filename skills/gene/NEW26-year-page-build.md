---
id: NEW26-year-page-build
group: NEW
wu: 25
diff_limit: 每轮≤10个年份页
sources: [shiji-kb]
scope: general
applicable: true
tags: []
origin: ai-history wiki type=year的年度进展页，含出生/逝世/事件/出版物四类:::query动态块+书中提及手写节；已建179个年份页；与tongjian的年份页（干支纪年，NEW18）完全不同；2026-05 实践
---

# NEW26 year-page-build — AI史年份词条建设

**定义**：为AI历史上的重要年份建立 `type=year` 词条，通过四类 `::: query` 动态块自动聚合该年出生的人物、逝世的人物、发生的事件、出版的参考文献，并补充书中对该年的手写注释。

## 与 NEW18（tongjian年份页）的区别

| 维度 | NEW18（tongjian）| NEW26（ai-history）|
|------|-----------------|-------------------|
| 纪年体系 | 干支/年号/西元三重 | 纯公历（YYYY）|
| 内容驱动 | corpus卷文提取 | ::: query 动态聚合 |
| 特殊计算 | 干支算法 compute_year_info() | 无 |
| 适用项目 | ❌ tongjian专有 | ✅ ai-history专有 |

## Frontmatter 规范

```yaml
---
id: year-1956
type: year
label: 1956年
tags: [年度进展, 索引]
description: 1956年，达特茅斯会议召开，人工智能领域正式确立。
---
```

## 四类动态查询块

```markdown
## 出生

::: query
type: person
born: 2026-05-12
display: table
fields: [label, aliases, nationality, field]
:::

## 逝世

::: query
type: person
died: 1956
display: table
fields: [label, aliases, nationality, field]
:::

## 重要事件

::: query
type: event
year: 1956
display: list
:::

## 重要出版物

::: query
type: reference
year: 1956
display: table
fields: [label, year, description]
:::
```

## 书中提及节（手写，可选）

```markdown
## 书中提及

[对该年在书中重要内容的手写摘要，附 PN 引注]（NNN-PPP）

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


- 达特茅斯会议召开，约翰·麦卡锡等人首次提出"人工智能"一词（001-042）
- [[约翰·麦卡锡]]、[[马文·明斯基]]、[[克劳德·香农]]等10人参会（001-043）
```

## 质量升级路径

```
stub（只有四类query块，无手写内容）
  ↓ 补书中提及节
standard（有书中提及，PN引注正确）
  ↓ 补重要事件段落描述
featured（对该年有深度叙述，blockquote≥2）
```

## 批量建页工具

```python
def build_year_pages_batch(year_range: range, pages_dir: str, 
                             pages_json: dict) -> int:
    """为指定年份范围批量建立 stub 年份页"""
    count = 0
    for year in year_range:
        slug = f'year-{year}'
        if slug in pages_json:
            continue  # 跳过已有
        
        content = generate_year_stub(year)
        add_page(slug, content, summary=f'新增：{year}年度进展页')
        count += 1
    
    return count

def generate_year_stub(year: int) -> str:
    return f"""---
id: year-{year}
type: year
label: {year}年
tags: [年度进展, 索引]
description: {year}年AI历史年度进展。
---

# {year}年

## 出生

::: query
type: person
born: 2026-05-12
display: table
fields: [label, aliases, nationality, field]
:::

## 逝世

::: query
type: person
died: {year}
display: table
fields: [label, aliases, nationality, field]
:::

## 重要事件

::: query
type: event
year: {year}
display: list
:::

## 重要出版物

::: query
type: reference
year: {year}
display: table
fields: [label, year, description]
:::
"""
```

## WU 说明

25 WU（普通年份页含四类query块+书中提及）/ 5 WU（纯stub无手写内容）/ 60 WU（重要历史年份如1956/1969/1986，需深度叙述）。