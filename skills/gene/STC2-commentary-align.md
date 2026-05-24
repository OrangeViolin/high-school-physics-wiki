---
name: STC2-commentary-align
group: STC
description: 注释对齐标注——将古籍注释（三家注等）与原文逐句精确对齐，建立注释↔原文映射层。
wu: 60
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# STC2: 注释对齐标注

将古籍注释（如《史记》三家注：裴骃集解、司马贞索隐、张守节正义）与正文逐句对齐，建立独立的注释层，不污染原文。

## 输入
- 古籍正文（已编号）
- 注释文本（三种注释来源）

## 输出
- 注释对齐标注文件
- 注释↔原文锚点映射

## 适用范围
- **scope: classical-chinese** — 古籍注释对齐，尤其适用于有三家注的史部典籍
