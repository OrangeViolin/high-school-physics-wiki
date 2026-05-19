---
id: SCN10-category-exhaustive-discover
group: SCN
wu: 80
diff_limit: queue.md ≤ 40行新增
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou 对话记录全量分析，2026-05（穷举酒令/偈语/节日/灯谜等零命中类目的发现经验）
tags: [discover, scan, coverage, batch]
born: 2026-05-17
---

# D10 category-exhaustive-discover — 分类穷举式词条发现

**定义**：以**页面类别**（而非 corpus 频率）为发现轴，系统穷举本 wiki 尚未覆盖的词条类目，再对每类目深度挖掘潜在词条，发现频率扫描（SCN1）无法捕获的文化价值词条。

## 与 SCN1/SCN8 的区别

| | SCN1-discover | SCN8-thematic-catalog | SCN10-category-exhaustive |
|---|---|---|---|
| 发现轴 | corpus 频率 top-N | 按主题维度搜索 | **按页面类别穷举** |
| 适用 | 常规发现 | discover 耗尽后 | 发现**零频率但有文化价值**的类目 |
| 典型遗漏 | 低频重要概念 | 跨章综合主题 | 整类被忽略（如"酒令"类型从未建页）|

## 适用时机

- wiki 建设中期，主要词条已有，但感觉"某类内容完全没有"
- 用户知道某一类型的词条（如"格言"、"名言"）在 wiki 中完全缺失
- 专项类目普查（如：某项目中"里程碑事件"类是否全面？"失败实验"类是否有词条？）

## 执行步骤

### 步骤一：穷举类别清单

与用户协作，先列出所有**可能的页面类别**，包括现有和缺失的：

```markdown
可能的类别（以学术/科技百科为例）：
现有：person, concept, event, system, theory, chapter, organization, overview, list
潜在缺失：
- landmark (里程碑事件：重要比赛、突破性成果等)
- failure (著名失败案例：行业冬天、技术衰落等)
- benchmark (基准测试、评估标准等)
- dataset (重要数据集)
- quote (名言金句：Turing test定义、"数据胜过算法"等)
- controversy (争议事件：AI伦理、偏见、Clippy等)
- prediction (预测与预言：Minsky的乐观预测等)
```

### 步骤二：对每类目深度挖掘

```bash
# 对每个潜在类别，用 corpus_search 验证是否有原文支撑
python3 wiki/scripts/butler/corpus_search.py "里程碑" --max 20
python3 wiki/scripts/butler/corpus_search.py "失败" --max 20
python3 wiki/scripts/butler/corpus_search.py "基准测试" --max 15

# 与已有词条对比，找出缺失的具体实例
```

### 步骤三：按类别优先级入队

```markdown
# 示例入队格式
- [ ] P1 create | ImageNet竞赛 | 类别：landmark | corpus×20次
- [ ] P2 create | AI冬天（1987-1993）| 类别：failure | corpus×12次
- [ ] P2 create | MNIST数据集 | 类别：dataset | corpus×8次
- [ ] P3 create | "数据胜过算法" | 类别：quote | corpus×4次
```

**类别入队策略**：
- 发现新类别时，先建 1-2 个最重要的词条（验证类别可行性）
- 类别页本身也可以建（type=list，列举该类别所有词条）
- 与用户确认新类别是否值得系统建设

## 注意事项

- **不是 SCN8**：SCN8 是主题分组搜索（关键词驱动），SCN10 是类别穷举（类型驱动），前者发现"哪些词条缺失"，后者发现"哪个类型完全没有"
- **类别发现比词条发现更重要**：一个新类别可能带来 10-50 个词条，远高于单次发现
- **优先类别>优先词条**：入队时先确保每个新类别有 2-3 个代表词条，再扩充
- **允许新 type**：发现的新类别若适合，可以在 CLAUDE.md 中新增 type（参考 MTD2 模式）

## WU 说明

80 WU（含类别清单制定 20 WU + 每类 corpus 搜索 30 WU + 入队 30 WU）。首次执行后，每次新增类别约 40 WU。
