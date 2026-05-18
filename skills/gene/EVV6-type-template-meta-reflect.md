---
id: EVV6-type-template-meta-reflect
group: EVV
wu: 40
diff_limit: 模板更新≤1个文件，memory 更新≤30行
sources: []
scope: general
applicable: true
tags: [template, pilot, type-system, evolution, meta-reflection]
---

# EVV6 type-template-meta-reflect — 类型模板元反思

**定义**：Phase 8 循环中一种类型三轮（r1/r2/r3）SCN27+EVV5 迭代结束后，横向审查三份 EVV5 日志，判断模板是否已收敛稳定、是否存在跨轮矛盾或遗漏，输出该类型的最终模板定稿，并记录元反思结论供 butler 后续参考。

## 触发条件

当前类型的 r3 轮 EVV5 完成且人工审核通过后触发。

## 执行步骤

### Step 1 — 读取三份 EVV5 日志

读取当前类型的三轮反思日志：
```
logs/gene-express/*-EVV5-*-{type}-r1-*.md
logs/gene-express/*-EVV5-*-{type}-r2-*.md
logs/gene-express/*-EVV5-*-{type}-r3-*.md
```

同时读取：
- 当前模板：`local/template/{type}-schema.md`
- 累计反思记录：`local/memory/pilot-reflect-{type}.md`

### Step 2 — 跨轮模式分析

横向对比三轮，识别：

**收敛信号**（模板趋于稳定）：
- 某节在三轮中均被保留且内容一致
- r2/r3 的模板变更数量 < r1（震荡减少）
- SCN14 均分逐轮提升

**分歧信号**（模板仍不稳定）：
- 某节在不同轮次被加入后又被删除
- 三轮均出现相同失分项但模板未修复
- r3 仍有"待 EVV6 关注"的悬而未决问题

**遗漏信号**（三轮均未处理）：
- 建页时反复出现但未纳入模板的结构
- SCN14 某维度三轮持续低分但无对应模板改动

### Step 3 — 最终模板定稿

根据 Step 2 的分析，对 `local/template/{type}-schema.md` 做最终调整：

- **收敛的节**：确认保留，移除模板内的"待验证"注释
- **分歧的节**：做最终裁决（保留/删除/标为可选），写明裁决理由
- **遗漏的节**：补入模板
- 清理模板内所有临时注释，使模板达到"可直接用于 butler 批量建页"的状态

### Step 4 — 更新元反思记录

在 `local/memory/pilot-reflect-{type}.md` 末尾追加元反思总结：

```markdown
## EVV6 元反思总结（{date}）

- **模板状态**: 收敛 / 部分收敛 / 仍需关注
- **三轮 SCN14 均分趋势**: R{r1}={N} → R{r2}={N} → R{r3}={N}
- **最终模板变更**: {变更数量}处，{简述}
- **遗留问题**: {若有，说明；无则写"无"}
- **butler 建页建议**: {基于三轮经验给出的注意事项}
```

### Step 5 — 写日志并等待审核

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
- **三轮日志**: R{r1_R}, R{r2_R}, R{r3_R}

## 跨轮模式分析

### 收敛项
- {节名}：三轮均稳定保留

### 分歧项
| 节名 | r1 | r2 | r3 | 最终决策 |
|------|----|----|-----|---------|
| ## ... | 加入 | 删除 | 加入 | 保留（理由） |

### 遗漏项
- {三轮均未处理但应纳入的结构}

## 最终模板变更

| 变更 | 类型 | 理由 |
|------|------|------|
| 确认 ## {节名} | 收敛确认 | 三轮稳定 |
| 最终加入 ## {节名} | 遗漏补入 | 三轮证据充分 |
| 最终裁决删除 ## {节名} | 分歧裁决 | r1/r3 加入但 r2 实践证明不必要 |

## 模板状态评估

- **状态**: 收敛 / 部分收敛 / 仍需关注
- **SCN14 趋势**: {N} → {N} → {N}
- **可用于 butler**: 是 / 待进一步迭代

## Butler 建页建议

> 基于三轮 pilot 实践，给 butler 的建页注意事项（1-3条）。
```

## WU 说明

40 WU（读取分析三份日志 15 / 模板定稿 15 / 记录元反思 10）。
