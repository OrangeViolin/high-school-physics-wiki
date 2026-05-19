---
id: SCN6-source-quality-gate
group: SCN
wu: 5
diff_limit: 仅写 skip 黑名单，不写 wiki 页面
sources: [shiji-kb]
applicable: true
origin: shiji-kb 对话记录分析，2026-05
scope: general
tags: [detect, gate, quality]
born: 2026-05-12
---

# D6 source-quality-gate — 入队前数据源质量门

**定义**：在将外部数据源（语料频率统计、KG 实体索引、Wikipedia 等）的候选词条加入 queue.md 之前，执行合法性检验，过滤虚假或低质候选，避免建页后发现错误再回滚。

## 适用场景

- 从 `discover_wanted.py` 或频率统计批量生成候选时
- 从 KG entity_index / alias 表批量生成候选时
- 从外部 API 批量拉取候选时

## 红旗信号（触发跳过）

以下情况命中任意一项 → **不入队**，记入 skip 黑名单并记录 rationale：

| 信号 | 说明 |
|------|------|
| 候选名过短（≤ 1 字）| 单字词极易消歧义失败，如"李"、"王" |
| 候选名是通用词 | "算法"、"模型"、"计算机"等在 corpus 内无独特含义 |
| 候选在 corpus 命中 0 次 | 无语料依据，来源不可靠 |
| canonical 由不同词段拼合 | 如 KG 里 `刘舜` 实为虞舜，姓+名混淆 |
| 候选在某章节独占率异常高（>80%）| 可能是数据抽取时的实体边界错误 |
| 候选已在 skip 黑名单 | 直接跳过，不重复记录 |

## 执行步骤

1. 对每个候选词条执行上述红旗检验
2. **通过**：按正常优先级规则入队（P1/P2/P3）
3. **未通过**：
   - 记录到 `wiki/logs/butler/skip_blacklist.jsonl`（每行一条）
   - 本次不入队，不建页
   - 若是 KG 数据质量问题，在 rationale 中注明，可反馈给 KG 层修复

## skip_blacklist.jsonl 格式

```json
{"ts":"2026-05-12T10:00Z","slug":"刘舜","signal":"canonical_confusion",
 "rationale":"shiji KG 中实为虞舜，姓名混淆","action":"skip","source":"entity_index"}
```

## 后置检查

- 入队词条均无红旗信号
- skip_blacklist.jsonl 有新增记录（若本次有跳过）
- 不写入任何 wiki 页面

## 与 SCN1 的关系

SCN1-discover 负责**生成**候选列表；SCN6 是在 SCN1 输出与 queue.md 写入之间的**过滤层**，可在 SCN1 结束后立即串联执行。
