---
id: EVV3-schema-field-evolve
group: EVV
wu: 40
diff_limit: 每次只演化一个 page_type 的字段集
sources: [memex]
applicable: true
priority: H-P3
scope: general
tags: [evolve, schema, detect, audit, frontmatter]
born: 2026-05-18
---

# EVV3 schema-field-evolve — Schema 字段演化

**定义**：审计 frontmatter 字段在实际使用中的演化模式，识别新兴字段（实践中自发出现但未纳入官方 schema）、废弃字段（官方要求但已普遍缺失）和命名漂移（同一语义的多个字段名），提出字段集修订方案并更新 `CLAUDE.md` 和 `local/template/`。

## 演化场景

```
新兴字段：pages_json 中某字段出现率 ≥30% 但未在 CLAUDE.md 中记录
废弃字段：CLAUDE.md 要求但实际覆盖率 < 30%，且难以补全
命名漂移：同语义字段用了多个名字（如 cat/category/subtype）
字段冲突：两个字段意义重叠超过 70%，应合并
```

## 执行流程

```python
import json, re
from collections import Counter, defaultdict

def audit_schema_fields(pages_json: dict,
                        current_schema: list[str],
                        target_type: str | None = None) -> dict:
    """
    审计 frontmatter 字段演化情况
    current_schema: 从 CLAUDE.md 中解析出的官方字段列表
    返回：字段演化报告
    """
    pages = {
        slug: info for slug, info in pages_json.items()
        if target_type is None or info.get('type') == target_type
    }
    n = len(pages)
    if n == 0:
        return {}

    # 1. 统计所有实际出现的字段
    field_freq = Counter()
    for info in pages.values():
        for field in info.keys():
            field_freq[field] += 1
    field_coverage = {f: c / n for f, c in field_freq.items()}

    # 2. 识别新兴字段（未在官方 schema 中但频率 ≥ 30%）
    emerging = {
        f: cov for f, cov in field_coverage.items()
        if f not in current_schema and cov >= 0.3
    }

    # 3. 识别废弃候选字段（官方要求但覆盖率 < 30%）
    deprecated = {
        f: field_coverage.get(f, 0)
        for f in current_schema
        if field_coverage.get(f, 0) < 0.3
    }

    # 4. 检测命名漂移（相似语义字段）
    SEMANTIC_GROUPS = {
        'category': ['cat', 'category', 'subtype', 'subcategory'],
        'birth_year': ['birth_year', 'born', 'birth', 'birth_date'],
        'death_year': ['death_year', 'died', 'death', 'death_date'],
        'affiliation': ['affiliation', 'org', 'institution', 'employer'],
    }
    drift_groups = {
        group: {
            f: field_coverage.get(f, 0)
            for f in candidates
            if field_coverage.get(f, 0) > 0
        }
        for group, candidates in SEMANTIC_GROUPS.items()
    }
    # 只保留有漂移的组（≥2 个字段存在）
    drift_groups = {g: d for g, d in drift_groups.items() if len(d) >= 2}

    return {
        'target_type': target_type or 'all',
        'total_pages': n,
        'emerging_fields': emerging,
        'deprecated_fields': deprecated,
        'naming_drift': drift_groups,
        'full_coverage': dict(sorted(
            field_coverage.items(), key=lambda x: -x[1]
        )),
    }
```

## 修订方案格式

```
## EVV3 Schema 字段演化方案 — <type> 类型（<日期>）

### 新增到官方 schema（新兴字段，覆盖率已达标）
| 字段 | 实际覆盖率 | 建议动作 |
|------|-----------|---------|
| nationality | 48% | 纳入 schema，可选字段 |
| era | 35% | 纳入 schema，可选字段 |

### 标记为废弃（官方要求但无法维持）
| 字段 | 实际覆盖率 | 建议动作 |
|------|-----------|---------|
| aliases | 18% | 降为 optional，不再要求 |

### 命名统一（存在漂移）
| 语义 | 当前使用 | 建议统一为 |
|------|---------|-----------|
| 分类 | cat(62%), subtype(15%) | 保留 cat，迁移 subtype |

### 待执行步骤
1. 更新 CLAUDE.md frontmatter 字段表
2. 更新 local/template/<type>-schema.md
3. 运行 FLD 系列对 subtype → cat 做批量重命名
```

## 与其他基因的协同

```
EVV1（反思）→ 发现字段缺口 → 触发 EVV3
EVV3（演化方案）→ 字段重命名 → 触发 FLD/BLK 批量执行
EVV3（新增字段确认）→ 更新骨架 → 触发 EVV2
```

## 铁律

- ✅ 演化方案必须先输出报告，经人工确认后才修改文件
- ✅ 字段重命名前必须通过 `scan_missing_type.py` 验证现状
- ❌ 不在演化分析中顺带修改页面内容（schema 演化与内容修正分离）
- ❌ 不删除字段——只标记为废弃（保持向后兼容直到 BLK 清理）

## 执行日志

每次执行完毕后，在 `logs/gene-express/` 写入一个日志文件。

**文件名格式**：`YYYY-MM-DD-EVV3-<具体说明>.md`
例：`2026-05-18-EVV3-person-nationality-field-added.md`

**日志模板**：

```markdown
# EVV3 schema-field-evolve 执行记录

**日期**: YYYY-MM-DD
**Wiki**: <wiki-name>
**类型**: <page_type>

## 演化方案摘要

| 类别 | 字段 | 覆盖率 | 决策 |
|------|------|--------|------|
| 新兴字段 | ... | ...% | 纳入 schema |
| 废弃字段 | ... | ...% | 标记废弃 |
| 命名漂移 | ... | — | 统一为 ... |

## 已更新文件

- [ ] CLAUDE.md frontmatter 字段表
- [ ] local/template/<type>-schema.md

## 后续触发

- [ ] FLD/BLK（执行批量字段重命名）
- [ ] EVV2（骨架同步字段变化）
```

## WU 说明

40 WU（字段频率审计 10 WU + 漂移检测 10 WU + 方案撰写 12 WU + 文件更新 CLAUDE.md+template 8 WU）。
