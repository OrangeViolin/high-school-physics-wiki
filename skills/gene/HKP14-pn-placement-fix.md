---
id: HKP14-pn-placement-fix
group: HKP
wu: 15
diff_limit: 5行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P1
tags: []
born: 2026-05-10
---

# HKP14 pn-placement-fix — PN 位置修复

**定义**：将放在 blockquote 外面的 PN 编号移入 blockquote 内部（最后一行），修复渲染错位问题。

## 触发条件

```markdown
<!-- 错误：PN 在 blockquote 外 -->
> 引用原文。

（002-015）

<!-- 正确：PN 在 blockquote 内最后一行 -->
> 引用原文。
> （002-015）
```

## 前置条件

- 页面存在 blockquote 后紧跟独立 PN 行（PN 在空行之后，非 `> ` 开头）

## 执行步骤

1. 扫描页面，找 blockquote 结束后的独立 PN 行
2. 将 PN 行移入 blockquote（加 `> ` 前缀，删除原 PN 行）
3. 通过编辑脚本写入

## 后置检查

- 所有 PN 都以 `> （` 开头（在 blockquote 内）
- 无独立的 `（NNN-PPP）` 行出现在 blockquote 之后

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。
