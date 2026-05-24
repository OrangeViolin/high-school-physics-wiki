---
id: FLD3-add-tags
group: FLD
wu: 5
diff_limit: 1行
sources: [shiji-kb]
applicable: true
priority: H-P2
scope: general
tags: []
born: 2026-05-10---

# FLD3 add-tags — 补标签

**定义**：为 tags 字段为空或标签不足的页面补充合适的分类标签。

## 前置条件

- 页面存在
- tags 为空或仅有 1 个标签

## 执行步骤

1. 根据页面 type 和内容，从已有标签体系（见 local/）中选 2–4 个标签
2. 只修改 frontmatter `tags:` 字段（追加，不删除已有值）
3. 重建注册表

## 标签选取原则

- 不造新标签（选已在 pages.json 中出现过的标签）
- 优先选精确标签（"神经网络"优于"技术"）
- person 页：加时代标签（"1950s"）、领域标签（"神经网络"）、机构标签（"MIT"）

## 后置检查

- tags 非空，有 ≥ 2 个标签
- 标签在已有体系内（不新造）
