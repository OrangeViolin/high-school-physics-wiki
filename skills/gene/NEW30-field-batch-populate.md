---
id: NEW30-field-batch-populate
group: NEW
wu: 30
diff_limit: 每轮≤50 页修改
sources: [three-body]
applicable: true
priority: A-P1
scope: general
tags: []
born: 2026-05-12
---

# A16 field-batch-populate — 实体字段批量参数化回填

**定义**：参数化批量回填实体字段——选择目标字段 + 实体类型 + 数据来源策略，为所有符合条件页面回填元数据。

## 参数

- `target_field`：目标字段名，如 `part_of`、`era`、`nationality`、`birthday`、`生平大事` 等
- `entity_type`：实体类型，限定回填范围
- `source_strategy`：数据来源策略（原文推断、外部数据库、规则模板）

## 前置条件

- 目标字段已在页面 schema 中定义
- 大量符合条件的页面该字段缺值
- 已明确为该字段选定数据来源策略

## 执行步骤

1. 确定参数（字段/实体类型/来源策略）
2. 列出所有缺值页面，构造批量列表
3. 对每页推断/提取目标字段值
4. 批量回填 frontmatter
5. 创建聚合列表页（可选）

## 后置检查

- 目标字段在符合条件的页面中填值率 ≥ 90%
- 回填值与原文无矛盾（抽查 10% 页面）
- 聚合列表页（若创建）链接有效且分类正确
