---
name: EVT1-event-extract
group: EVT
description: 事件识别与提取——从古籍文本中识别事件，按预定Schema提取事件类型/时间/地点/参与者等要素。
wu: 80
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# EVT1: 事件识别与提取

从古籍文本中识别事件边界，提取事件要素（类型、时间、地点、参与者、起因、结果），形成结构化的知识图谱事件节点。

## 输入
- 实体标注完成的古籍文本
- 事件Schema（类型体系）

## 输出
- 事件索引（events/ 目录）
- 事件要素提取表

## 适用范围
- **scope: classical-chinese** — 古籍事件提取
