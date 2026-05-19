---
id: HKP2-enrich-stub
group: HKP
wu: 40
diff_limit: 20行
sources: [shiji-kb]
applicable: true
priority: H-P2
scope: general
tags: []
born: 2026-05-17
---

# HKP2 enrich-stub — 存根补内容（内务版）

**定义**：H 任务调度版的存根扩充——从队列中取 stub 页，有语料可补时丰富内容。

## 与 A2 的区别

- A2 enrich-page：主动内容扩充，目标质量 ≤ standard
- HKP2 enrich-stub：被动内务补充，专门针对 stub 页，优先处理语料命中多的 stub

## 前置条件

- 页面 quality=stub
- 正文 < 100 字（若已超出 100 字则考虑 A3 enrich-quality）
- 语料命中 ≥ 2 条

## 执行步骤

同 A2 enrich-page，但来源是 housekeeping_queue.md 的 H-P2 队列。

## 后置检查

- 质量从 stub 升为 basic 或 standard
- append-only
