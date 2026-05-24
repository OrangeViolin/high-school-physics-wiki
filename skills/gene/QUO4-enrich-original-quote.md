---
id: QUO4-enrich-original-quote
group: QUO
wu: 30
diff_limit: 30行
sources: [honglou]
applicable: true
scope: general
tags: [edit]
born: 2026-05-10
---

# B4 enrich-original-quote — 总结式 PN 升级为原文引文

**定义**：将页面中"总结式 PN"（`总结文字（NNN-PPP）`）改造为"总结 + 原文 blockquote + PN"格式，提升可读性和可核验性。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 前置条件

- 页面存在
- 页面中有 inline PN 引注但无对应 blockquote（`> 原文`）
- 语料中可找到对应原文段落

## 新旧对照

**旧（总结式）**：
```markdown
图灵在1950年发表《计算机器与智能》，提出了模仿游戏的概念（002-015）。
```

**新（原文引文化）**：
```markdown
图灵在1950年发表《计算机器与智能》，提出了模仿游戏的概念。

> I propose to consider the question, "Can machines think?"
>
> （002-015）
```

## 执行步骤

1. 扫描页面，找到 inline PN（`（NNN-PPP）` 格式）
2. 对每个 PN，用 corpus_search 获取对应原文
3. 保留总结句（可适当精简），其后追加 `> ` 原文 blockquote
4. PN 移至 blockquote 最后一行
5. 通过 `edit_page.py --enrich` 写入（已有节不得删除）

## 后置检查

- blockquote 中的原文与语料逐字一致（surface form 铁律）
- PN 位于 blockquote 内部最后一行
- 原总结句保留（不因追加 blockquote 而删除）