---
name: REL4-spo-triple-extract
group: REL
description: 原子事实SPO抽取——从古籍文本中抽取原子事实三元组（Subject-Predicate-Object），构成知识图谱的事实层。
wu: 100
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# REL4: 原子事实SPO抽取

从古籍文本中抽取事实原子事实三元组（S-P-O 全汉字格式），构成知识图谱的最细粒度事实层。每条事实包含上下文（ctx）锚点。

## 输入
- 实体标注、事件标注完成后的古籍文本

## 输出
- 原子事实三元组列表（~10万条级别）

## 适用范围
- **scope: classical-chinese** — 古籍原子事实抽取
