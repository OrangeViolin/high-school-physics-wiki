---
name: REL1-event-relation-discover
group: REL
description: 事件关系发现——识别已提取事件之间的关联（因果/先后/并置/对比等9种关系类型）。
wu: 60
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# REL1: 事件关系发现

从古籍事件索引中发现事件之间的关系网，包括因果关系、时间先后、并置、对比等9种关系类型。综合使用自动规则匹配和LLM判断。

## 输入
- 事件索引（已完成事件提取和年代推断）

## 输出
- 事件关系列表（含关系类型和置信度）
- 关系网络数据

## 适用范围
- **scope: classical-chinese** — 古籍事件关系发现
