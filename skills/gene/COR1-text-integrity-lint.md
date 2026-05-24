---
name: COR1-text-integrity-lint
group: COR
description: 标注文本完整性验证——确保标注文件去除所有标注符号后与原始底本逐字逐句相同。适用于古籍标注后的P0质量门禁。
wu: 30
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# COR1: 标注完整性检查

标注工作的铁律：只能添加标注符号，不得对原文字符做任何增删改。本动作确保标注文件去除全部 `〖TYPE〗` 标记后，与原始底本 `corpus/archive/chapter/*.txt` 逐字相同。

## 输入
- 原始底本文件（corpus/archive/chapter/）
- 标注文件（chapter_md/*.tagged.md）

## 输出
- lint 报告：实质差异 / 标点规范化 / 编码规范化 三类分类
- 白名单记录（已确认的正确校勘）

## 流程
1. 运行完整性检查脚本，生成差异报告
2. 逐处分析差异：标注错误 vs 正确校勘
3. 修复标注错误（恢复原文字符）
4. 正确校勘写入白名单
5. 重新运行验证，确保 0 处实质差异

## 适用范围
- **scope: classical-chinese** — 专用于古籍标注完整性校验
- 适用于任何需要确保标注不篡改原文的场景
