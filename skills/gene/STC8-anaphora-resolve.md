---
name: STC8-anaphora-resolve
group: STC
description: 指代消解——解析古籍中的人称代词/身份指代（美人→虞姬、上→帝王等），建立指代链。
wu: 50
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# STC8: 指代消解

识别古籍文本中的人称代词、身份指代等指代关系（如"上"指某帝王、"美人"指虞姬、"寡人"指诸侯），建立指代链。依赖实体标注（03a）完成的实体边界。

## 输入
- 已完成实体标注的古籍文本
- 指代消解规则

## 输出
- 指代链标注（代词→实体映射）
- 指代消解报告

## 适用范围
- **scope: classical-chinese** — 古籍指代消解，依赖实体标注基础
