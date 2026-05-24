---
name: STC1-verse-block-detect
group: STC
description: 语义区块与韵文检测——识别古籍中的太史公曰/赞/策论/韵文等特殊区块，标注区块类型并提取韵文标题。
wu: 40
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# STC1: 语义区块与韵文检测

检测古籍文本中的特殊语义区块（太史公曰、赞、序、论等）和韵文段落（诗歌、赋、颂等），进行类型标注和标题提取。

## 输入
- 已编号的古籍文本
- 韵文/散文识别规则

## 输出
- 区块标注（::: 围栏标记）
- 韵文标题和类型识别

## 适用范围
- **scope: classical-chinese** — 古籍特殊区块和韵文检测
