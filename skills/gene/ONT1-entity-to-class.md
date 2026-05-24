---
name: ONT1-entity-to-class
group: ONT
description: 实体→本体升格——将已分类的实体词表转化为OWL/RDF本体类定义，建立分类层次和约束。
wu: 60
scope: general
applicable: true
sources: [shiji-kb]
tags: [evolve, entity, batch]
born: 2026-05-14---

# ONT1: 实体→本体升格

将实体二级分类结果（如地名14类、官职21类等）升格为正式的 OWL/RDF 本体类。包含分类树设计、类层次定义、约束规则添加、TTL 序列化。

## 输入
- 实体分类索引
- 分类树设计

## 输出
- OWL/RDF 本体文件（TTL格式）
- 类层次结构图

## 适用范围
- **scope: classical-chinese** — 古籍本构构建
