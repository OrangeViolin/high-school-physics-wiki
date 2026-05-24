---
name: NER1-person-disambig
group: NER
description: 人名消歧——处理古籍中同名异人（如名"喜"者多人）和异名同人（名/字/号/谥号），建立唯一实体映射。
wu: 80
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# NER1: 人名消歧

古籍中同名异人和异名同人现象极为普遍。本动作建立统一的身份映射表，将不同写法/称呼映射到唯一实体。

## 方法
- 同名异人：上下文消歧 + 年代分隔 + 官职辅助
- 异名同人：名/字/号/谥号/封号别名合并
- alias 字段维护

## 适用范围
- **scope: classical-chinese** — 古籍人名消歧专项
