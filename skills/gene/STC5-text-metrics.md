---
name: STC5-text-metrics
group: STC
description: 文本统计——计算古籍文本的字数、句长、词频、实体密度、篇章对比等统计指标，用于质量监测和进度追踪。
wu: 15
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# STC5: 文本统计指标

从标注文本中计算各项统计指标：总字数、句子长度分布、实体密度、词频、五体对比等。用于质量监测和进度追踪。

## 输入
- 标注文本（chapter_md/*.tagged.md）

## 输出
- 统计报告（字数/句长/词频/实体密度/篇章对比）

## 适用范围
- **scope: classical-chinese** — 古籍文本统计
