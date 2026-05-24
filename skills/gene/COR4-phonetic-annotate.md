---
name: COR4-phonetic-annotate
group: COR
description: 正音与拼音标注——为古籍特殊读音字词标注拼音（含多音字消歧、特殊读音词表维护），使用HTML \<ruby\> 标注。
wu: 30
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# COR4: 正音与拼音标注

为古籍中的特殊读音字词标注拼音。核心原则：
- 特殊读音词表禁止使用常见字单字词条（误标率 >95%）
- 使用固定词组或正则表达式
- HTML `<ruby>` 渲染标注

## 输入
- 标注文本（chapter_md/*.tagged.md）
- 特殊读音词表

## 输出
- 拼音标注后的增强文本
- 词表更新（新增/修正条目）

## 适用范围
- **scope: classical-chinese** — 古籍正音专项
