---
name: STC3-discourse-relation
group: STC
description: 篇章语义关系分析——识别句子/段落/区块之间的语义关系（因果、并列、递进、转折、对举、总结），建立篇章逻辑结构。
wu: 80
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# STC3: 篇章语义关系分析

从结构化文本中识别句子间、段落间、章节间的语义关系，包括因果、并列、递进、转折、对举、总结等类型。将语义关系映射为排版样式。

## 输入
- 结构化古籍文本（含PN编号）
- 语义关系类型体系

## 输出
- 语义关系标注（句间/段间/章间三层）
- 排版映射建议

## 适用范围
- **scope: classical-chinese** — 古籍篇章语义分析
