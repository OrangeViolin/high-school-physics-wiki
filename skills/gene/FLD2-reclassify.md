---
id: FLD2-reclassify
group: FLD
wu: 5
diff_limit: 1行
sources: [shiji-kb]
applicable: true
priority: H-P2
scope: general
tags: []
born: 2026-05-10---

# FLD2 reclassify — 修正类型

**定义**：修正 frontmatter `type` 字段明显错误的页面（如概念被标为 person，事件被标为 concept）。

## 前置条件

- 页面存在
- type 字段与页面内容明显不符

## 合法 type 值（见 local/）

每个项目的 type 体系不同，修正前必须查阅 local/ 中本项目的类型定义。

## 执行步骤

1. 确认正确的 type（参考 CLAUDE.md 或 local/context）
2. 只修改 frontmatter 的 `type:` 字段
3. 重建注册表（type 字段影响路由和过滤）

## 后置检查

- type 值在合法类型列表内
- 注册表已更新
- pages.json 路由正确
