---
id: SCN17-broken-link-domain-filter
group: SCN
wu: 15
diff_limit: queue.md 10行
sources: [shiji-kb]
scope: general
applicable: true
priority: D-P1
tags: [detect, audit, wikilink]
born: 2026-05-14
---

# D17 broken-link-domain-filter — 断链领域分类过滤

**定义**：在断链（broken wikilink）发现阶段，判断每个断链术语是否属于本 wiki 领域——通用概念（如"算法""模型"）跳过，领域特有术语（如"TensorFlow""反向传播"）入队列。入库前做语义过滤而非机械统计。

## 前置条件

- 断链发现工具已运行完毕，输出原始断链列表
- 已有明确的领域边界定义

## 执行步骤

1. 运行断链发现工具
2. 对每个断链术语做领域相关性判断
3. 领域相关 --> 入 queue；通用概念 --> 标记为"不建页"
4. 输出领域分类报告

## 后置检查

- 领域误判率 ≤ 5%（抽查 20 条断链）
- 入 queue 条目均有明确建页理由
- "不建页"条目存档备查，避免重复扫描
