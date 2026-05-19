---
id: EVV1-page-schema-reflection
group: EVV
wu: 30
diff_limit: 只读反思，不修改页面文件
sources: [memex]
applicable: true
priority: H-P2
scope: general
tags: [evolve, schema, detect, audit]
born: 2026-05-18
---

# EVV1 page-schema-reflection — 页面 schema 反思

**定义**：对指定类型的一批页面进行结构性反思，分析 frontmatter 字段覆盖率、节结构分布和内容密度，输出 schema 问题报告与改进建议，**不修改任何页面文件**。

## 与 MTD3 的区别

| | MTD3（page-schema-template） | EVV1（page-schema-reflection） |
|--|-------------------------------|-------------------------------|
| 触发时机 | W9 深度反思轮（固定频率） | 任意时刻（主动或管家调度） |
| 输入 | 高质量词条 → 提炼模板 | 全类型词条样本 → 评估现状 |
| 产出 | 写入 local/template/ 模板文件 | 输出反思报告（不写文件） |
| 目的 | 建立可复用图式 | 诊断 schema 偏移与字段缺口 |

## 执行流程

```python
import json, pathlib, re
from collections import Counter, defaultdict

def reflect_page_schema(page_type: str, pages_json: dict,
                        pages_dir: str, sample_size: int = 20) -> dict:
    """
    对指定类型进行 schema 反思
    返回：结构化反思报告
    """
    # 1. 采样该类型页面（优先高质量词条）
    type_pages = [
        (slug, info) for slug, info in pages_json.items()
        if info.get('type') == page_type
    ]
    # 按 quality 排序（quality 字段或 knowledge_value 估算）
    type_pages.sort(
        key=lambda x: x[1].get('quality', 0) + x[1].get('knowledge_value', 0),
        reverse=True
    )
    sample = type_pages[:sample_size]

    # 2. 统计 frontmatter 字段覆盖率
    field_counter = Counter()
    for slug, info in sample:
        for field in info.keys():
            field_counter[field] += 1
    field_coverage = {
        field: count / len(sample)
        for field, count in field_counter.items()
    }

    # 3. 统计节结构分布
    section_counter = Counter()
    for slug, _ in sample:
        page_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if page_path.exists():
            content = page_path.read_text()
            h2s = re.findall(r'^## (.+)$', content, re.MULTILINE)
            for h2 in h2s:
                section_counter[h2] += 1

    # 4. 识别高频节（>50% 页面出现）和低频节（<20%）
    high_freq = {s: c for s, c in section_counter.items()
                 if c / len(sample) >= 0.5}
    orphan_sections = {s: c for s, c in section_counter.items()
                       if c / len(sample) < 0.2}

    # 5. 识别 frontmatter 缺口（覆盖率 < 60% 的必要字段）
    REQUIRED_FIELDS = {'id', 'type', 'label', 'description', 'tags'}
    field_gaps = {
        f: field_coverage.get(f, 0)
        for f in REQUIRED_FIELDS
        if field_coverage.get(f, 0) < 0.6
    }

    return {
        'type': page_type,
        'sample_size': len(sample),
        'field_coverage': field_coverage,
        'field_gaps': field_gaps,
        'high_freq_sections': high_freq,
        'orphan_sections': orphan_sections,
        'section_count_distribution': dict(section_counter),
    }
```

## 输出报告格式

```
## EVV1 反思报告 — <type> 类型（<日期>）

### Frontmatter 字段缺口
| 字段 | 覆盖率 | 建议 |
|------|--------|------|
| tags | 42% | 必填，需补全 |
| aliases | 35% | 建议补全 |

### 高频节结构（>50% 页面出现，候选纳入骨架）
- ## 背景（72%）
- ## 主要贡献（65%）
- ## 影响（58%）

### 孤立节（<20% 页面出现，考虑合并或删除）
- ## 轶事（15%）
- ## 个人生活（10%）

### 改进建议
1. 将"背景"/"主要贡献"/"影响"纳入标准骨架
2. tags 字段覆盖率仅 42%，触发 EVV2 更新骨架时重点补全
3. 考虑将 "轶事" 合并入 "生平" 节
```

## 后续动作

- 报告发现高频节结构 → 触发 **EVV2**（更新骨架模板）
- 报告发现字段缺口严重（<40%）→ 触发 **EVV3**（字段演化）
- 报告发现内容密度不均 → 触发 **RFT3**（段落切分）

## 执行日志

每次执行完毕后，在 `logs/gene-express/` 写入一个日志文件。

**文件名格式**：`YYYY-MM-DD-EVV1-<具体说明>.md`
例：`2026-05-18-EVV1-person-schema-gaps.md`

**日志模板**：

```markdown
# EVV1 page-schema-reflection 执行记录

**日期**: YYYY-MM-DD
**Wiki**: <wiki-name>
**类型**: <page_type>
**样本量**: N 页

## 主要发现

### Frontmatter 字段缺口
| 字段 | 覆盖率 | 建议 |
|------|--------|------|
| ...  | ...%   | ...  |

### 高频节（≥50%）
- ## 节名（XX%）

### 孤立节（<20%）
- ## 节名（XX%）

## 后续触发

- [ ] EVV2（若高频节与骨架不符）
- [ ] EVV3（若字段缺口 <40%）
```

## WU 说明

30 WU（采样分析 10 WU + 字段覆盖率统计 8 WU + 节结构分布 8 WU + 报告撰写 4 WU）。不修改文件，纯分析输出。
