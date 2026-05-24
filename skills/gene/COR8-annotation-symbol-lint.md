---
name: COR8-annotation-symbol-lint
group: COR
description: 标注符号合规检查——确保标注符号（〖〗〘〙⟦⟧等）使用符合规范，与标点符号和Markdown格式完全分离。
wu: 20
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# COR8: 标注符号合规检查

检查标注文件中的标注符号使用是否符合规范原则：
- 标点符号、标注符号、Markdown 格式三者完全分离
- 禁止混合使用（如标注符号内包含标点）
- 禁止引入半角符号污染

## 输入
- 标注文件（chapter_md/*.tagged.md）
- 标注符号规范

## 输出
- 符号违规报告
- 自动修复（可自动化部分）

## 适用范围
- **scope: classical-chinese** — 古籍标注符号专项
