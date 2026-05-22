---
id: NEW24-organization-page-build
group: NEW
wu: 60
diff_limit: 每轮≤3个机构页
sources: [shiji-kb]
scope: academic-text
applicable: true
tags: []
born: 2026-05-12
origin: ai-history wiki 按docs/组织词条建设工作流.md建设type=organization机构词条；三种叙事策略；含AFF4双向query注入；nationality/year/affiliation特有字段；2026-05 实践
---

# NEW24 organization-page-build — AI机构词条建设

**定义**：按三步工作流（全书普查→叙事策略选择→标准节撰写）建设 `type=organization` 的 AI 机构词条，包含机构特有的 frontmatter 字段和与 affiliation 体系联动的动态查询节。

## 建页门槛

```python
def should_build_org_page(slug: str) -> bool:
    """判断一个机构是否值得建独立词条"""
    hits = corpus_search(slug, max=20)

    # 至少3处实质提及（非过路提及）
    substantive = [h for h in hits if len(h['text']) > 50]
    return len(substantive) >= 3
```

## 三种叙事策略

```
策略A：时间线驱动
  适用：机构有明确创立→发展→转型/衰落的线性历程
  节结构：创立背景 → 发展历程（按年代）→ 影响与遗产
  
策略B：主题驱动
  适用：机构持续在某一核心领域深耕，不同时期主题一致
  节结构：创立背景 → 核心研究方向（按主题分节）→ 代表成果
  
策略C：双锚点驱动
  适用：机构有两个标志性时期（繁荣期+衰落期，或两次转型）
  节结构：创立背景 → 第一个锚点时期 → 第二个锚点时期 → 历史影响
```

## Frontmatter 特有字段

```yaml
---
id: 麻省理工学院
type: organization
label: 麻省理工学院
aliases: [MIT, Massachusetts Institute of Technology]
tags: [机构, 美国, 高校]
description: 美国顶尖理工科大学，AI研究重镇
year: 1861          # 创立年份
era: 1950s-present  # 在AI史中活跃的年代
field: 人工智能      # 主要研究领域
affiliation: null   # 上级机构（独立机构为null）
nationality: 美国    # 国家（供国家页 ::: query 使用）
---
```

## 标准节结构

```markdown
# {机构名}

{一句话描述}

## 创立背景

[机构创立的历史背景、创始人、初始定位]（PN引注）

## {核心主题节1}

[根据叙事策略展开；每段至少1个PN引注]

## 影响与遗产

[机构对AI研究的长期贡献和历史意义]（PN引注）

## 发表文献

::: query
type: reference
affiliation: {机构标准名}
display: table
fields: [label, year, description]
order: year desc
:::

## 曾有成员

::: query
type: person
affiliation: {机构标准名}
display: table
fields: [label, aliases, field, era]
:::

## 原文引用

> [重要原文段落，corpus_search 找到的最佳引用]（NNN-PPP）

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 参见

- [[相关机构]]
- [[代表人物]]
```

## 依赖关系

```
AFF1（人物 affiliation 回填完成）→ 曾有成员 query 有数据
AFF2（参考文献 affiliation 回填完成）→ 发表文献 query 有数据
AFF4（org-semantic-query-inject）= 此动作的一个子步骤
```

## WU 说明

60 WU（全书普查 10 WU + 策略选择 5 WU + 正文撰写 30 WU + 双向query注入 5 WU + 原文引用 10 WU）。