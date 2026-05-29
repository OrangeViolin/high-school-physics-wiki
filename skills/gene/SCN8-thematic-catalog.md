---
id: SCN8-thematic-catalog
group: SCN
wu: 80
diff_limit: queue.md ≤ 30行新增
sources: [three-body]
applicable: true
origin: three-body 对话记录分析，2026-05（broken link 耗尽后的主题分组扫描经验）
scope: general
tags: [discover, scan]
born: 2026-05-12
---

# D8 thematic-catalog — 主题分组语义扫描

**定义**：当 `discover_by_broken_link.py` 产出耗尽（broken link 全部处理完毕、corpus 频率低于门槛）时，按**主题维度**分组扫描语料，对照已有词条查缺，批量发现新候选写入队列。

## 与 SCN1-discover 的区别

| | SCN1-discover | SCN8-thematic-catalog |
|---|---|---|
| 触发时机 | 常规（每 11 轮）| **应急**（discover 产出耗尽时）|
| 扫描粒度 | 全库频率排行（top-N）| 按**主题分组**精细扫描 |
| 去重方式 | 自动过滤已有页面 | 先导出全部已有词条/别名，再对照扫描 |
| 一次产出 | 5-15 条候选 | **10-30 条候选**（批量补货）|

## 触发条件

- `discover_by_broken_link.py --top 100` 输出的新候选 < 3 条（连续两次）
- queue.md 的 P1/P2 条目已耗尽（< 5 条）
- 用户明确要求做"全面主题扫描"

## 执行步骤

### 步骤一：导出已有词条防重复

```bash
# 导出所有已有词条名和别名
python3 -c "
import json
data = json.load(open('docs/wiki/pages.json'))
known = set()
for k, v in data['pages'].items():
    known.add(k)
    known.update(v.get('aliases', []))
print('\n'.join(sorted(known)))
" > /tmp/known_terms.txt
echo "已有词条/别名: $(wc -l < /tmp/known_terms.txt) 个"
```

### 步骤二：按主题分组并发扫描

将语料按以下 8-10 个主题维度分别搜索（每个维度搜索 5-10 个关键词）：

| 主题维度 | 搜索关键词示例 |
|---------|------------|
| 人物（未建页配角）| 机构名人、舰船名人、历史人物 |
| 科技机制 | 技术名称、武器、设备 |
| 宇宙/物理概念 | 理论、法则、现象 |
| 纪元历史 | 时期名称、历史事件 |
| 地点/设施 | 基地名、城市、太空设施 |
| 组织/文明 | 阵营、机构、文明名称 |
| 社会习俗/制度 | 制度名、文化现象 |
| 事件/场景 | 作战名、计划名、关键时刻 |

```bash
# 每个主题用 corpus_search 搜索多个关键词
python3 wiki/scripts/butler/corpus_search.py "关键词1" --max 30 --no-context
python3 wiki/scripts/butler/corpus_search.py "关键词2" --max 30 --no-context

# 筛选：命中 ≥ 5 次且不在 known_terms.txt 中的
```

### 步骤三：优先级分配与入队

```markdown
- [ ] P1 create | 新词条A | 语料×15次，主题：科技机制
- [ ] P2 create | 新词条B | 语料×7次，主题：组织
- [ ] P3 create | 新词条C | 语料×3次，主题：地点
```

**入队阈值**（可根据项目实际调整）：

| 命中次数 | 优先级 |
|---------|--------|
| ≥ 15 次 | P1 |
| 5-14 次 | P2 |
| 2-4 次  | P3 |
| < 2 次  | 不入队 |

## 注意事项

- **这是应急手段，不是常规手段**：discover_by_broken_link.py 仍是主要发现工具，SCN8 仅在其耗尽时启动
- **必须先导出已有词条**：不导出直接扫描会产生大量重复候选，浪费处理时间
- **主题分组是为了覆盖完整**：单次 discover_corpus 容易遗漏低频但重要的小众主题词条（如特定纪元的地点名）
- **SCN6 质量门依然适用**：扫描结果中的单字词、通用词需经过 SCN6 过滤

## 后置检查

- queue.md 新增 ≥ 10 条有效候选
- 无已有页面被重复入队（对照 known_terms.txt 验证）
- P1/P2 总数恢复到 ≥ 15 条（保证后续若干轮次有足够候选）
