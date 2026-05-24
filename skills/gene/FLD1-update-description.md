---
id: FLD1-update-description
group: FLD
wu: 5
diff_limit: 1行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P2
tags: [fix, frontmatter, content]
born: 2026-05-10---

# FLD1 update-description — 填写 description

**定义**：为 frontmatter `description` 字段为空或占位值（"待补充"/"TBD"等）的页面补充一句话描述。

## 前置条件

- 页面 frontmatter `description` 为空或为占位值
- 语料中有足够信息构造一句话描述

## description 规范

- ≤ 50 字
- 格式：`[角色/定位] + [核心贡献/特征] + （来源依据，含 PN）`
- 示例：`图灵的同事，参与曼彻斯特大学早期计算机研制（003-012）。`

## 执行步骤

1. 语料搜索确认描述内容
2. 只修改 frontmatter 的 `description:` 字段（1行 diff）
3. 通过编辑脚本写入

## 后置检查

- `description` 非空且非占位值
- 描述可在语料中找到依据
