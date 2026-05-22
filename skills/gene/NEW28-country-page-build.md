---
id: NEW28-country-page-build
group: NEW
wu: 15
diff_limit: 每轮≤5个国家页
sources: [shiji-kb]
scope: general
applicable: true
tags: []
born: 2026-05-12
origin: ai-history wiki type=国家的国别索引页，含人物+机构双:::query块；已建美国/英国/中国/苏联等10个国家页；依赖nationality字段完整性；2026-05 实践
---

# NEW28 country-page-build — 国家索引页建设

**定义**：为 AI 史上有重要贡献的国家建立 `type=国家` 索引页，通过两个 `::: query` 块分别聚合该国学者（依赖 person 词条的 `nationality` 字段）和该国机构（依赖 organization 词条的 `nationality` 字段）。

## 触发条件

```python
def should_build_country_page(country: str, pages_json: dict) -> bool:
    """判断是否建立国家页"""
    # 该国学者 ≥ 5 人
    persons = [slug for slug, info in pages_json.items()
               if info.get('type') == 'person' 
               and info.get('nationality') == country]
    
    # 且该国有机构页
    orgs = [slug for slug, info in pages_json.items()
            if info.get('type') == 'organization'
            and info.get('nationality') == country]
    
    return len(persons) >= 5 and len(orgs) >= 1
```

## Frontmatter 规范

```yaml
---
id: 美国
type: 国家
label: 美国
aliases: [美利坚合众国, United States, USA, US]
tags: [国家, 索引]
description: 美国是人工智能研究的最主要发源地之一，聚集了全球最顶尖的AI学者和机构。
nationality: 美国
---
```

## 页面结构

```markdown
# 美国

美国是人工智能研究的最主要发源地之一。[1-2句简短导语]

## 主要学者

::: query
type: person
nationality: 美国
display: table
fields: [label, aliases, field, era]
order: era asc
:::

## 主要机构

::: query
type: organization
nationality: 美国
display: table
fields: [label, aliases, field, year]
:::

## 参见

- [[英国]]（早期AI研究重镇，图灵的故乡）
- [[苏联]]（冷战期间的AI竞争对手）
```

## 前置条件

```
AFF1（人物 nationality 字段已完整）→ 主要学者 query 有数据
organization 页面 nationality 字段已回填 → 主要机构 query 有数据

nationality 字段批量回填（属于 AFF 系列操作，类似 AFF1 的机构国别推断）：
  对每个 type=person 页，根据 description/aliases/正文推断 nationality（美国/英国/等）
  对每个 type=organization 页，根据机构名/所在城市推断 nationality
```

## 与 NEW11（人物群体总结页）的区别

| | NEW11 person-group-overview | NEW28 country-page-build |
|--|----------------------------|--------------------------|
| 维度 | 按 type/tags 分组 | 按国家/地区分组 |
| 内容 | 散文综述（人物群体特征） | 纯动态 query 索引 |
| 是否含机构 | 否 | 是（双维度） |
| 写作量 | 中（需撰写综述文字） | 低（仅导语+query） |

## WU 说明

15 WU（导语撰写 5 WU + query注入 5 WU + nationality字段回填确认 5 WU）。
