---
id: LNK3-add-alias
group: LNK
wu: 5
diff_limit: 1行
sources: [shiji-kb]
applicable: true
scope: general
tags: []
born: 2026-05-17
---

# C3 add-alias — 加别名

**定义**：为已有页面的 frontmatter 补充别名（aliases 字段）。本技能同时适用于 W2（内容任务）和 W10（内务任务）上下文。

## 前置条件

- 页面存在
- 语料中该词条有其他常见称呼（英文名/缩写/异译/旧称）
- 别名是 broken link 的 TARGET（或语料中确认与该页是同一概念）

## 上下文适配

### W2 内容任务上下文

主动添加已知别名：

1. 搜索语料中该词条的其他出现形式
2. 在 frontmatter `aliases:` 字段追加（不删除已有值）
3. 更新注册表

### W10 内务任务上下文

通过 broken link 发现缺失的别名，按需修复：

1. 在语料中确认 broken link TARGET 与已有页同指
2. 在已有页 frontmatter 的 `aliases:` 追加 TARGET
3. 更新注册表

## 后置检查

- frontmatter `aliases:` 非空且包含新别名
- 注册表已更新（alias_index 可查到）
- broken link 消失（或 TARGET 现在能解析到正确页面）
