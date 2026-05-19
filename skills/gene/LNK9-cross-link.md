---
id: LNK9-cross-link
group: LNK
wu: 10
diff_limit: 3行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P2
tags: []
born: 2026-05-10
---

# LNK9 cross-link — 互链

**定义**：为两个内容高度相关但互不链接的页面补充双向 wikilink。

## 与 E3 wikilink-pass 的区别

- E3 wikilink-pass：自动匹配所有页面的实体名
- LNK9 cross-link：人工判断相关性，补充 E3 未能自动链接的语义关联（非名称完全一致的关联）

## 前置条件

- 两个页面 A 和 B 都存在
- A 正文中提及 B 的核心概念但未用 `[[B]]`（或相反）
- 语料上下文确认两者确实相关

## 执行步骤

1. 在 A 页面正文找到提及 B 的地方，改写为 `[[B]]`
2. 在 B 页面正文找到提及 A 的地方，改写为 `[[A]]`（若存在）
3. 若 B 正文无处提及 A，在 `## 参见` 节追加 `- [[A]]`

## 后置检查

- A 和 B 页面各有指向对方的 wikilink
