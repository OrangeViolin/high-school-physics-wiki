---
id: HKP4-add-alias
group: H
wu: 5
diff_limit: 1行
sources: [three-body, shiji-kb]
applicable: true
priority: H-P2
---

# HKP4 add-alias — 补别名（内务版）

**定义**：H 任务调度版的别名补充——当 broken link TARGET 确认为已有页面的别名时，为该页面加 alias 而不是新建页面。

## 与 C3 的区别

- C3 add-alias：主动添加已知别名
- HKP4 add-alias：通过 broken link 发现缺失的别名，按需修复

## 前置条件

- broken link TARGET 与现有页面是同一概念（语料上下文确认）
- 该页面 aliases 字段缺少 TARGET

## 执行步骤

1. 在语料中确认 TARGET 与已有页同指
2. 在已有页 frontmatter 的 `aliases:` 追加 TARGET
3. 更新注册表

## 后置检查

- broken link 消失（或 TARGET 现在能解析到正确页面）
