---
id: QUO1-add-quote
group: QUO
wu: 20
diff_limit: 10行
sources: [shiji-kb]
applicable: true
scope: general
tags: [citation, build]
born: 2026-05-10
---

# B1 add-quote — 补原文引文块

**定义**：从语料中提取代表性段落，以 blockquote 形式追加到页面。

## 前置条件

- 页面已存在
- 语料有值得引用的段落（关键定义/经典表述/重要事件直述）

## 执行步骤

1. 搜索代表性段落（关键词 + PN）
2. 选 1–2 段，每段 ≤ 200 字
3. blockquote 格式 + PN（PN 在 blockquote 最后一行）
4. 追加到页面合适节的末尾

## blockquote 格式规范

```markdown
> 原文内容（完整 surface form，不得截断词语）。
>
> （NNN-PPP）
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


**多条 blockquote 之间必须有空行**。

## 后置检查

- 引文内容可在语料中原样找到
- PN 来自搜索结果，未捏造
- blockquote 格式正确（PN 在内部最后一行）