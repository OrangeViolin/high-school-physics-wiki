---
name: EVT3-event-date-review
group: EVT
description: 事件年代审查——Agent驱动的年代正确性审查，发现事件年代推断中的错误并修正。
wu: 40
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# EVT3: 事件年代审查

对已提取事件进行年代正确性审查。使用 Agent 多轮反思工作流，逐批次审查事件年代推断结果，发现并修正错误。

## 输入
- 事件索引（含年代推断）
- 年代审查规则

## 输出
- 年代错误修正列表
- 审查通过的事件索引

## 适用范围
- **scope: classical-chinese** — 古籍事件年代审查
