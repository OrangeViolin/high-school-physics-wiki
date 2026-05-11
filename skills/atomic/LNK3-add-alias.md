---
id: LNK3-add-alias
group: C
wu: 5
diff_limit: 1行
sources: [ai-history, honglou, tongjian, three-body, shiji-kb]
applicable: true
---

# C3 add-alias — 加别名

**定义**：为已有页面的 frontmatter 补充别名（aliases 字段）。

## 前置条件

- 页面存在
- 语料中该词条有其他常见称呼（英文名/缩写/异译/旧称）
- 别名是 broken link 的 TARGET（或语料中确认与该页是同一概念）

## 执行步骤

1. 搜索语料中该词条的其他出现形式
2. 在 frontmatter `aliases:` 字段追加（不删除已有值）
3. 更新注册表

## 后置检查

- frontmatter `aliases:` 非空且包含新别名
- 注册表已更新（alias_index 可查到）
