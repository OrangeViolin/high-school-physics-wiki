---
id: PRE3-entity-count-aggregate
group: PRE
wu: 30
diff_limit: 输出文件≤1个
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb docs/skills/SKILL_03l_实体出现次数统计.md，2026-05（三层聚合策略解决canonical合并/粒度不一致/快照不同步问题）
tags: []
born: 2026-05-17
---

# PRE3 entity-count-aggregate — 实体出现次数三层聚合统计

**定义**：从实体索引（entity_index.json 或等效数据源）中统计每个实体的**准确出现次数**，通过三层聚合策略解决多 canonical 并存、数据粒度不一致、快照不同步三类系统性误差，输出用于 wiki 优先级排序的实体频率表。

## 三类必须解决的误差

### 误差 1：多 canonical 并存

同一实体有多个规范名（alias 各自计数），实际频率被拆分低估：

```
刘邦：1823次  +  汉高祖：891次  +  高祖：456次  →  实际合并 3170 次
项羽：2041次  +  西楚霸王：156次               →  实际合并 2197 次
```

### 误差 2：数据粒度不一致

不同数据源的引用粒度不同，若混用会虚高计数：

```
entity_aliases.json 的 refs：段落级 ["101章", "13"]
entity_index.json 的 refs：子句级  ["101章", "13.3"]
混用后同一段落计多次 → 袁盎从真实81次虚高到118次
```

### 误差 3：快照不同步

同一类型数据可能有多个版本文件：

```
kg/entity_index.json           （根目录，旧快照）
kg/entities/data/entity_index.json  （标准，随标注更新）
```

**原则**：只使用最新版本，明确在代码注释中标注来源路径。

## 三层聚合策略

### 第一层：Canonical 合并表

维护一个手工 canonical 合并映射，将别名规范化为唯一标准名：

```javascript
const CANONICAL_MERGE = {
  // 人物别名合并
  '汉高祖': '刘邦',  '高祖': '刘邦',  '沛公': '刘邦',
  '西楚霸王': '项羽',
  '秦始皇帝': '秦始皇',
  '孝文帝': '汉文帝',  '刘恒': '汉文帝',
  // AI 历史项目示例
  'GPT-3': 'GPT-3（模型）',  'GPT3': 'GPT-3（模型）',
};

function canonicalize(name) {
  return CANONICAL_MERGE[name] || name;
}
```

**维护规则**：
- 条目超过 100 个时迁移到独立 JSON 文件
- 新增时同步更新 aliases 字段

### 第二层：每个 surface 只取一个数据来源

```
surface 情况                         → 取 refs 来源
-----------------------------------------
aliases 表里只指向单一 canonical      → entity_index[surface].refs（子句级，最准）
aliases 表无此 surface，surface==canonical → entity_index[surface].refs
aliases 指向多个 canonical（有歧义）   → 只取该 surface 对应的单一 canonical 的 refs
```

### 第三层：(章节, 段落 id) 去重

```javascript
function dedupeRefs(refs) {
  const seen = new Set();
  return refs.filter((r) => {
    const k = r[0] + '|' + r[1];  // "101章|13"
    if (seen.has(k)) return false;
    seen.add(k);
    return true;
  });
}
```

## 执行步骤

### 步骤一：确认数据源

```bash
# 确认使用最新 entity_index 路径
python3 -c "
import json, pathlib
# 注意：始终用 kg/entities/data/entity_index.json，不用根目录版
idx = json.load(open('kg/entities/data/entity_index.json'))
total = sum(len(v) for v in idx.values())
print(f'实体类型数: {len(idx)}, 总条目: {total}')
"
```

### 步骤二：运行三层聚合

```python
import json
from collections import defaultdict

# 加载数据
idx = json.load(open('kg/entities/data/entity_index.json'))
aliases_data = json.load(open('kg/entities/data/entity_aliases.json'))

CANONICAL_MERGE = {
    # ... 维护中的合并表
}

def get_canonical_count(entity_type, raw_name):
    canonical = CANONICAL_MERGE.get(raw_name, raw_name)
    if raw_name not in idx.get(entity_type, {}):
        return canonical, 0, []
    refs = idx[entity_type][raw_name].get('refs', [])
    refs = dedupeRefs(refs)
    return canonical, len(refs), refs

# 聚合所有人物
counts = defaultdict(lambda: {'count': 0, 'refs': set()})
for name, data in idx.get('person', {}).items():
    canonical = CANONICAL_MERGE.get(name, name)
    refs = dedupeRefs(data.get('refs', []))
    counts[canonical]['count'] += len(refs)
    counts[canonical]['refs'].update(tuple(r) for r in refs)

# 排序输出
sorted_counts = sorted(counts.items(), key=lambda x: x[1]['count'], reverse=True)
```

### 步骤三：验证抽查

```bash
# 抽查3-5个知名实体，验证数字合理性
python3 -c "
import json
d = json.load(open('wiki/data/semantic.json'))
for name in ['刘邦', '项羽', '孔子']:
    e = d['entities'][name]
    print(f'{name}: refs={e[\"total_refs\"]} 章={e[\"total_chapters\"]}')
"
```

## 排查清单（数字异常时）

| 现象 | 原因 | 解决 |
|------|------|------|
| 某人数字突然很高 | canonical 被拆分 | 检查合并表 |
| 某人数字为 0 | canonical 写错 | 检查 CANONICAL_MERGE |
| 同一章节出现两次 | dedup 漏了 | 检查 refs 元素格式是否 [str,str] |
| 某人数字异常虚高 | 混用了不同粒度数据源 | 统一用 entity_index 子句级 |

## 适用范围

- **直接适用**：有 entity_index.json 结构化数据的项目
- **参考适用**：ai-history 可用 backlinks.json 替代（链接频率 ≈ 出现次数的近似）
- **不适用**：没有结构化实体数据、仅依赖全文搜索的项目

## WU 说明

30 WU（含数据源确认 5 WU + 脚本调试 15 WU + 验证抽查 10 WU）。
