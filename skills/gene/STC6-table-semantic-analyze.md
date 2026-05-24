---
name: STC6-table-semantic-analyze
group: STC
description: 表格结构语义分析——解析古籍年表/世系表的维度定义、行/列关系，挖掘表格中的隐含知识。
wu: 60
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# STC6: 表格维度语义分析

针对《史记》十表等表格化章节进行维度分析和关系挖掘：识别行列维度定义、单元格间的依赖关系、提取表格中的隐含知识。

## 输入
- 古籍表格文本
- 表格结构定义

## 输出
- 表格维度映射（行/列/单元格语义）
- 表格知识提取结果

## 适用范围
- **scope: classical-chinese** — 古籍年表/世系表专项分析
