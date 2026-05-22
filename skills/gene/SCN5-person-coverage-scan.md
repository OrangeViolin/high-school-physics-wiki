---
id: SCN5-person-coverage-scan
group: SCN
wu: 30
diff_limit: none
sources: all
applicable: true
scope: general
sources: [shiji-kb]
tags: [discover, scan, coverage, pn]
born: 2026-05-10
---

# SCN5 person-coverage-scan — 人物未收录内容普查

**定义**：词条建设完成后的强制步骤。以 PN 为单位，从句子库中检索涉及该人物的所有句子，与词条页面已收录 PN 对比，列出未收录 PN 组，评估价值，提出组织方向。

## 前置条件

- 句子库已构建（PRE1-build-sentence-index 已执行）
- 词条页面已完成初稿

## 执行步骤

### Step A — 提取已收录 PN

从词条页面的所有 blockquote 末尾提取 `（NNN-PPP）` 格式的 PN，构成**已收录集合**。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


### Step B — 检索句子库

在句子库中检索涉及该人物的所有句子单元。检索方式：

- 对每个章节的 `NNN.jsonl`，grep 人物姓名（含常用别名/英文名）
- 命中的句子按 `pn` 字段分组

### Step C — 对比差集

将 Step B 的命中 PN 集合 与 Step A 的已收录集合取差集，得到**未收录 PN 列表**。

### Step D — 句子级展示

对每个未收录 PN，列出该 PN 下的**所有句子单元**（不仅仅是命中句子），给出完整上下文。

格式：

```
NNN-PPP（章节标题）
  s1: 句子文本
  s2: 句子文本
  r1: 表格行文本
  ...
```

### Step E — 价值评估与组织方向

对每个未收录 PN 组，判断：

1. **价值等级**：核心（直接涉及该人物的贡献/思想）/ 支撑（提供背景）/ 过路（仅路过提及）
2. **建议**：收录（归入哪一节）/ 放弃（理由）/ 待议（供用户决策）

## 铁律

- **不可省略**：初始普查（选择引文）≠ 本步骤（审查遗漏）
- **颗粒度为句子**：不以段落为单位，以 PN 组为单位（同一 PN 的所有句子一起展示）
- **必须在词条完成后执行**，不可提前到建设过程中替代

## 本项目实现

见 `local/SCN5-person-coverage-scan.md`。