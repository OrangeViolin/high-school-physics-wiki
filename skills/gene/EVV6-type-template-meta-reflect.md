---
id: EVV6-type-template-meta-reflect
group: EVV
wu: 70
diff_limit: 模板更新≤1个文件，memory 更新≤30行
sources: [corpus, wiki]
scope: general
applicable: true
tags: [template, pilot, type-system, evolution, meta-reflection]
---

# EVV6 type-template-meta-reflect — 类型模板元反思

**定义**：Phase 8 循环中一种类型三轮（r1/r2/r3）SCN27+EVV5 迭代结束后，同时读取 15 个 pilot 页面正文与三份 EVV5 日志，从实例与反思两侧交叉验证，判断模板是否已收敛稳定，输出该类型的最终定稿模板，并记录元反思结论供 butler 后续参考。

## 触发条件

当前类型的 r3 轮 EVV5 完成且人工审核通过后触发。

## 执行步骤

### Step 1 — 收集三轮 SCN27 日志，定位 15 个 pilot 页

读取三份 SCN27 日志，提取各轮 5 个 slug：

```
logs/gene-express/*-SCN27-*-{type}-r1.md
logs/gene-express/*-SCN27-*-{type}-r2.md
logs/gene-express/*-SCN27-*-{type}-r3.md
```

从"本轮建页计划"表提取 slug 列，共 15 个。

### Step 2 — 读取 15 个 pilot 页面正文

逐一读取每个 slug 对应的页面文件：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/corpus_search.py" . --slug {slug}
# 或直接读取 docs/wiki/pages/{bucket}/{slug}.md
```

对每个页面记录：
- frontmatter 字段完整性
- 各节标题与内容长度
- PN 引注数量与分布
- Wikilink 数量
- 与当前模板的偏差（多出的节、缺失的节、字段填写方式）

### Step 3 — 读取三份 EVV5 日志

读取当前类型的三轮反思日志：

```
logs/gene-express/*-EVV5-*-{type}-r1-*.md
logs/gene-express/*-EVV5-*-{type}-r2-*.md
logs/gene-express/*-EVV5-*-{type}-r3-*.md
```

同时读取：
- 当前模板：`local/template/{type}-schema.md`
- 累计反思记录：`local/memory/pilot-reflect-{type}.md`

### Step 4 — 双侧交叉分析

以页面实例（Step 2）和 EVV5 日志（Step 3）为两侧证据，识别：

**收敛信号**（模板趋于稳定）：
- 某节在 15 个页面中普遍存在，且 EVV5 三轮均标注"稳定"
- r2/r3 的 EVV5 模板变更数量 < r1（震荡减少）
- 页面实例与模板高度对齐，偏差逐轮减少

**分歧信号**（模板仍不稳定）：
- 某节在 EVV5 日志中被反复加入/删除
- 页面实例中该节内容质量参差不齐，说明模板指导不足
- r3 EVV5 仍有"待 EVV6 关注"的悬而未决问题

**遗漏信号**（三轮均未处理）：
- 15 个页面中反复出现但模板未规定的结构
- EVV5 三轮均未提及但页面实例中高频出现的字段/节

### Step 5 — 最终模板定稿

根据 Step 4 的交叉分析，对 `local/template/{type}-schema.md` 做最终调整：

- **收敛的节**：确认保留，移除模板内的"待验证"注释
- **分歧的节**：做最终裁决（保留/删除/标为可选），写明裁决理由，参考页面实例中的实际表现
- **遗漏的节**：从 15 个页面中提取最优写法作为示例补入模板
- 清理模板内所有临时注释，使模板达到"可直接用于 butler 批量建页"的状态

### Step 6 — 更新元反思记录

在 `local/memory/pilot-reflect-{type}.md` 末尾追加元反思总结：

```markdown
## EVV6 元反思总结（{date}）

- **模板状态**: 收敛 / 部分收敛 / 仍需关注
- **15 页综合评估**: {共同优势} / {共同弱点}
- **最终模板变更**: {变更数量}处，{简述}
- **遗留问题**: {若有，说明；无则写"无"}
- **butler 建页建议**: {基于三轮经验给出的注意事项}
```

### Step 7 — 写日志并等待审核

写入执行日志，**暂停，等待人工审核**。

审核通过后 → 进入下一个类型，从 SCN27 r1 开始。

## 输出清单

| 产出 | 位置 |
|------|------|
| 最终定稿模板 | `local/template/{type}-schema.md` |
| 元反思总结（追加） | `local/memory/pilot-reflect-{type}.md` |
| 执行日志 | `logs/gene-express/` |

## 执行日志

**文件路径**：`logs/gene-express/YYYY-MM-DD-EVV6-R{R}-{type}-{状态}.md`

辅助信息：`{状态}` 为 `converged`（收敛）、`partial`（部分收敛）、`needs-work`（仍需关注）之一。

例：`2026-05-22-EVV6-R13-concept-converged.md`
例：`2026-05-23-EVV6-R20-person-partial.md`

**日志模板**：

```markdown
# EVV6 R{R} — {type} 模板元反思：{状态}

- **日期**: YYYY-MM-DD
- **Wiki**: <wiki-name>
- **轮次**: R{R}
- **类型**: {type}
- **SCN27 日志**: R{r1_R}（r1）, R{r2_R}（r2）, R{r3_R}（r3）
- **EVV5 日志**: R{e1_R}（r1）, R{e2_R}（r2）, R{e3_R}（r3）
- **读取页面**: 15 个（r1: {slug1}…, r2: {slug6}…, r3: {slug11}…）

## 页面实例综合（Step 2）

| 页面 | 节结构偏差 | PN 引注 | Wikilink | 与模板对齐 |
|------|-----------|---------|---------|----------|
| {slug1} | {偏差描述} | N处 | N个 | ✓/✗ |
| ... | | | | |

**共同规律**：
- 高频存在但模板未规定的节：{列举}
- 普遍缺失的节：{列举}

## 跨轮 EVV5 分析（Step 4）

### 收敛项
- {节名}：15 页普遍存在，EVV5 三轮均稳定

### 分歧项
| 节名 | r1 EVV5 | r2 EVV5 | r3 EVV5 | 页面实例 | 最终决策 |
|------|---------|---------|---------|---------|---------|
| ## ... | 加入 | 删除 | 加入 | 12/15页有 | 保留（理由） |

### 遗漏项
- {页面实例高频出现但 EVV5 三轮均未提及的结构}

## 最终模板变更（Step 5）

| 变更 | 类型 | 依据 |
|------|------|------|
| 确认 ## {节名} | 收敛确认 | 三轮 EVV5 稳定 + 15 页高覆盖 |
| 最终加入 ## {节名} | 遗漏补入 | 15 页中 N 页有，EVV5 未处理 |
| 最终裁决删除 ## {节名} | 分歧裁决 | 页面实例覆盖率低，EVV5 r2 已证明不必要 |

## 模板状态评估

- **状态**: 收敛 / 部分收敛 / 仍需关注
- **可用于 butler**: 是 / 待进一步迭代

## Butler 建页建议

> 基于三轮 pilot 实践，给 butler 的建页注意事项（1-3条）。
```

## WU 说明

70 WU（读取 15 页 25 / 读取分析三份 EVV5 日志 15 / 交叉分析 15 / 模板定稿 10 / 记录元反思 5）。
