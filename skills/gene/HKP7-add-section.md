---
id: HKP7-add-section
group: HKP
wu: 20
diff_limit: 15行
sources: [three-body]
applicable: true
priority: H-P2
scope: general
tags: []
born: 2026-05-17
---

# HKP7 add-section — 补必要节

**定义**：为页面补充该 type 应有但缺失的标准节（如 person 页缺"背景"节、concept 页缺"定义"节）。

## 前置条件

- 页面 quality ≥ basic
- 该 type 有标准节模板（见 local/）
- 目标节在页面中不存在

## 各 type 必要节（通用版）

| type | stub→basic 必加节 | basic→standard 补充节 |
|------|-----------------|----------------------|
| person | `## 背景` `## 主要贡献` | `## 影响` |
| concept | `## 定义` `## 重要性` | `## 发展历程` |
| event | `## 经过` `## 影响` | `## 背景` |
| system | `## 技术原理` `## 在AI史中的地位` | `## 应用` |
| organization | `## 概述` `## 主要成就` | `## 历史` |

（具体字段见 local/HKP7-add-section.md）

## 执行步骤

1. 读页面，确认缺失的必要节
2. 用语料搜索找到对应内容
3. 追加缺失节（含 PN 引注）
4. 通过编辑脚本写入

## 后置检查

- 目标节现在存在
- append-only（其他节未改变）
