---
id: NEW16-office-page-build
group: NEW
wu: 150
diff_limit: 每轮≤10个官职词条
sources: [shiji-kb]
scope: classical-chinese
applicable: true
tags: []
born: 2026-05-12
origin: tongjian wiki 从294卷原文中提取"以X为Y/拜X为Y"等任命句式，批量生成官职词条页（华州刺史/范阳节度使等），含历任者表格；build_office_pages.py；2026-05 实践
---

# NEW16 office-page-build — 官职历任者词条构建

**定义**：从语料原文中通过正则提取任命关系（"以X为官职Y"等句式），批量生成以特定官职为主体、包含 `## 历任列表` 表格的词条页，并配套设计针对文言人名误提取的过滤机制。

## 为什么需要此动作

历史 wiki 中"某官职的历任者"是高频检索需求，但手工整理极耗时。通鉴294卷中大量出现"拜X为华州刺史""以X领范阳节度使"等句式，可用正则批量提取。核心挑战：古汉语任命句式中官职与人名紧邻，易出现误提取（"将军诸葛恪"→误识为人名"将军诸葛恪"）。

## Frontmatter 设计

```yaml
---
id: 华州刺史
type: concept         # 或 type: official（若已扩展类型体系）
label: 华州刺史
tags: [官职, 刺史, 唐朝, 州郡长官]
description: 唐代华州地方行政长官，主管民政军政
dynasty: 唐
---
```

## 任命句式正则（核心提取规则）

```python
import re

# 五种常见任命模式
PATTERNS = [
    r'以([^\s，。]{1,6})为(?:X官职)',          # 以X为Y
    r'拜([^\s，。]{1,6})(?:为|以)?(?:X官职)',   # 拜X为Y
    r'除([^\s，。]{1,6})(?:X官职)',              # 除X（拜官）
    r'([^\s，。]{1,6})(?:出)?为(?:X官职)',       # X为Y
    r'(?:X官职)([^\s，。]{1,6})(?:领|刺)',       # 官职X领/刺
]

# 人名过滤规则（六类误提取模式）
_BAD_START = {'将', '太', '行', '充', '权', '知', '判', '摄', '检校'}
_BAD_END = {'等', '者', '之', '也', '矣', '焉', '哉', '耳'}
_POSITION_TERMS = {'节度', '刺史', '太守', '都督', '校尉', '都尉'}
_COUNTY_PREFIXES = {'东', '西', '南', '北', '中', '上', '下', '前', '后', '新', '大', '小'}
_MAX_LEN = 4  # 人名最长4字

def is_valid_name(name: str) -> bool:
    if len(name) > _MAX_LEN:
        return False
    if name[0] in _BAD_START or name[-1] in _BAD_END:
        return False
    for term in _POSITION_TERMS:
        if term in name:
            return False
    return True
```

## 词条页结构

```markdown
# [官职名]

[2-3句：官职定义、隶属体系、主要职责、品级]

## 历任列表

| 任职者 | 朝代 | 在任时期（约） | 来源 PN |
|--------|------|--------------|---------|
| [[人名A]] | 唐 | 贞观年间 | （卷-段）|
| [[人名B]] | 唐 | 开元年间 | （卷-段）|

## 官职沿革

[该官职在历史上的设立、改制、废除过程，含朝代分段]

## 相关词条

- [[上级机构/官职]]
- [[同级/下属官职]]
```

## 历任表格防重复追加

```python
def merge_office_entries(existing_content: str, new_entries: list) -> str:
    """已有历任节时，合并而不是重复追加"""
    if '## 历任列表' in existing_content:
        # 提取已有行，按任职者去重
        existing_names = set(re.findall(r'\[\[([^\]]+)\]\]', existing_content))
        new_entries = [e for e in new_entries if e['name'] not in existing_names]
    return existing_content + format_new_entries(new_entries)
```

## 与 HKP52 的关系

- **NEW16**：创建官职词条页（建设阶段）
- **HKP52**：周期审计官职页历任表中的人名误提取（维护阶段）

## 适用范围扩展

此模式不限于古代官职，也适用于：
- 企业 CEO/总裁历任列表（ai-history 适用：如"贝尔实验室主任"历任者）
- 学会主席/委员会主席历任列表
- 期刊主编历任列表

## WU 说明

150 WU（含语料提取 40 WU + 人名过滤 30 WU + 页面撰写 60 WU + 防重复校验 20 WU）。
