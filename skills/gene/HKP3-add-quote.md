---
id: HKP3-add-quote
group: HKP
wu: 20
diff_limit: 10行
sources: [shiji-kb]
applicable: true
priority: H-P2
scope: general
tags: []
born: 2026-05-10
---

# HKP3 add-quote — 补引文（内务版）

**定义**：H 任务调度版的引文补充——针对已有正文但无 blockquote 的 standard+ 页面，补充原文引文块。

## 与 B1 的区别

- B1 add-quote：W2 主动内容任务
- HKP3 add-quote：H 任务队列驱动，针对系统性缺失（语料有原文但页面无引文）

## 前置条件

- 页面 quality ≥ basic（stub 页用 HKP2 处理）
- 页面无 blockquote（或 blockquote < 2 条）
- 语料有可引用的代表性段落

## 执行步骤

同 B1 add-quote。

## 后置检查

- 页面有 `> ` 行且最后一行为 PN 引注
