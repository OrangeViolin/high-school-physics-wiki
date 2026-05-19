---
id: EVV4-taxonomy-decompose
group: EVV
wu: 60
diff_limit: 每轮≤1个主分类审计，输出 CSV 方案不改页面
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 对concept/人物/事件等大类词条执行分类体系审计，识别内部异质子群，规划分类分解方案并输出CSV；驱动 HKP53 迁移和 NEW 系列新类型建立；2026-05 实践。原前缀 RFT6，2026-05 迁入 EVV（纯规划层，符合进化反思定义）。
tags: [evolve, detect, audit, entity]
born: 2026-05-18
---

# EVV4 taxonomy-decompose — 类型分类体系审计与分解规划

**定义**：对某一 wiki 类型（通常是词条最多的 `concept` 或 `person`）执行内部分类体系审计，通过聚类/关键词分析识别应拆分为独立子类型的内部群体，输出分解方案 CSV，驱动后续的类型迁移（RFT5）和新类型定义。**不修改任何页面文件**。

## 与 RFT5 的协同关系

```
EVV4（规划）→ 输出分解方案 CSV → RFT5（执行迁移）
     ↓
   同时驱动：定义新 type 的 required_sections
            建立对应的 ::: query 过滤条件
            更新 CLAUDE.md 的类型表
```

EVV4 是战略层（发现哪些子类型需要独立），RFT5 是执行层（把词条搬过去）。

## 审计流程

```python
import json, pathlib, csv
from collections import defaultdict, Counter

def audit_type_taxonomy(page_type: str, pages_json: dict,
                        pages_dir: str) -> dict:
    """
    对指定类型的词条执行分类体系审计
    返回：按子群分组的词条列表和分解建议
    """
    # 收集该类型的所有词条
    type_pages = {
        slug: info for slug, info in pages_json.items()
        if info.get('type') == page_type
    }
    
    # 提取所有 tags 的频率分布
    tag_counter = Counter()
    for info in type_pages.values():
        for tag in info.get('tags', []):
            tag_counter[tag] += 1
    
    # 基于 tags 聚类
    clusters = defaultdict(list)
    unclassified = []
    
    for slug, info in type_pages.items():
        tags = set(info.get('tags', []))
        description = info.get('description', '')
        
        cluster = classify_into_subgroup(slug, description, tags)
        if cluster:
            clusters[cluster].append(slug)
        else:
            unclassified.append(slug)
    
    return {
        'total': len(type_pages),
        'clusters': dict(clusters),
        'unclassified': unclassified,
        'tag_distribution': tag_counter.most_common(20),
    }

def classify_into_subgroup(slug: str, description: str, tags: set) -> str | None:
    """将词条归入子群（基于语义规则）"""
    SUBGROUP_RULES = {
        'theory': lambda d, t: any(kw in d for kw in ['理论', '假说', '定理', '学说']),
        'algorithm': lambda d, t: any(kw in d for kw in ['算法', '方法', '优化']),
        'system': lambda d, t: any(kw in d for kw in ['系统', '程序', '软件']),
        'dataset': lambda d, t: '数据集' in d or 'dataset' in t,
        'benchmark': lambda d, t: '基准' in d or 'benchmark' in t,
        'architecture': lambda d, t: any(kw in d for kw in ['架构', '网络结构', '模型']),
    }
    
    for subgroup, rule in SUBGROUP_RULES.items():
        if rule(description, tags):
            return subgroup
    return None
```

## 输出格式（CSV）

```python
def export_decompose_plan(audit_result: dict, page_type: str,
                          output_path: str):
    """导出分解方案到 CSV"""
    rows = []
    for cluster, slugs in audit_result['clusters'].items():
        for slug in slugs:
            rows.append({
                'slug': slug,
                'current_type': page_type,
                'suggested_type': cluster,
                'confidence': 'high' if len(slugs) >= 5 else 'medium',
                'action': 'migrate' if len(slugs) >= 3 else 'review',
            })
    
    for slug in audit_result['unclassified']:
        rows.append({
            'slug': slug,
            'current_type': page_type,
            'suggested_type': 'keep',
            'confidence': 'n/a',
            'action': 'keep',
        })
    
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(
            f,
            fieldnames=['slug', 'current_type', 'suggested_type', 'confidence', 'action']
        )
        writer.writeheader()
        writer.writerows(rows)
```

## 分解决策标准

```
子群规模 >= 10：强烈建议建立独立类型
子群规模 5-9：建议建立独立类型
子群规模 3-4：可以建立，但也可以用 tags 过滤代替
子群规模 < 3：不建议独立类型，用 tags 处理
```

## 典型分解案例

以科技/学术百科为例：

```
concept（总数~300）分解为：
├── theory（~40）：核心理论类
├── system（~50）：软件/硬件系统
├── algorithm（~30）：算法类
├── benchmark（~20）：基准测试
├── dataset（~15）：数据集类
└── concept（~145）：保留无法细分的概念
```

## 执行日志

每次执行完毕后，在 `logs/gene-express/` 写入一个日志文件。

**文件名格式**：`YYYY-MM-DD-EVV4-<具体说明>.md`
例：`2026-05-18-EVV4-concept-split-into-theory-system.md`

**日志模板**：

```markdown
# EVV4 taxonomy-decompose 执行记录

**日期**: YYYY-MM-DD
**Wiki**: <wiki-name>
**审计类型**: <page_type>
**词条总数**: N

## 分解方案摘要

| 子类型 | 词条数 | 置信度 | 建议动作 |
|--------|--------|--------|---------|
| ...    | N      | high   | migrate |
| ...    | N      | medium | review  |
| （保留）| N     | —      | keep    |

## CSV 输出路径

`local/taxonomy/<type>-decompose-YYYY-MM-DD.csv`

## 后续触发

- [ ] RFT5（执行类型迁移）
- [ ] 定义新 type 的 required_sections
```

## WU 说明

60 WU（词条聚类分析 20 WU + 分解方案制定 20 WU + CSV 导出 5 WU + 与 RFT5 协调 15 WU）。
