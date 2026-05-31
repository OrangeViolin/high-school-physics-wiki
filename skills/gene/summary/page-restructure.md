# 页面重构类基因总览

> 日期：2026-05-25
> 目的：汇总与**页面结构/叙事重构、去重合并、类型迁移**直接相关的基因，形成重构执行链路参考。

---

## RFT 组 — 重构执行（9 个）

页面重构的主力基因组。覆盖从章节重排、去重合并到章节互见法的全谱系。

| 基因 | 名称 | 核心动作 | 优先级 |
|------|------|----------|--------|
| [RFT1](../RFT1-deduplicate.md) | 去重合并 | 合并 >60% 重叠页面，副页改重定向 | H-P1 |
| [RFT2](../RFT2-restructure-sections.md) | 章节重组 | 只重排 H2 节序，不增删内容 | H-P2 |
| [RFT3](../RFT3-segment-paragraphs.md) | 长段落切分 | >300 字段落按语义边界拆分 | — |
| [RFT4](../RFT4-chapter-cross-link.md) | 章节互见法 | 追加跨章节叙事关联链接（4-5 条） | — |
| [RFT5](../ONT4-type-system-reclassify.md) | 类型批量迁移 | 旧 type → 细分新 type，更新 frontmatter | — |
| RFT6 | 已废弃 | 功能迁移至 EVV4 | — |
| [RFT7](../RFT7-year-page-dedup.md) | 年份页去重 | year 页 born/died/event 三块去重合并 | — |
| [RFT9](../RFT9-narrative-restructure.md) | 叙事深度重组 | 段落内部逻辑流重构（RFT2 的深化版） | H-P1 |
| [RFT10](../RFT10-dedup-wiki-pages.md) | 批量去重合并 | 脚本级多版本检测合并 | — |

## QRY 组 — 语义查询（1 个）

基于 `::: query` 动态查询块的操作，将硬编码静态列表改造为随库自动更新的查询块。

| 基因 | 名称 | 核心动作 |
|------|------|----------|
| [QRY1](../QRY1-group-by-query-refactor.md) | 统计页动态化 | 硬编码列表 → `::: query` 动态块 |

## EVV 组 — 分析与规划（3 个）

重构前的分析诊断层。只读不修改，输出改进方案驱动 RFT 执行。

| 基因 | 名称 | 核心动作 |
|------|------|----------|
| [EVV1](../EVV1-page-schema-reflection.md) | schema 反思 | 分析 frontmatter/节结构/内容密度，输出改进报告 |
| [EVV2](../EVV2-skeleton-synthesize.md) | 骨架合成 | 从高质量页提炼节结构模板，供 RFT2 参照 |
| [EVV4](../EVV4-taxonomy-decompose.md) | 分类体系分解 | 识别异质子群，输出分解方案 CSV，驱动 RFT5 |

## PRE 组 — 结构准备（2 个）

语料层面的底层结构重建，通常是其他重构的前置条件。

| 基因 | 名称 | 核心动作 | 范围 |
|------|------|----------|------|
| [PRE8](../PRE8-chapter-semantic-sectioning.md) | 章节语义分节 | 无分节原文插入 H2/H3 节标题 | classical-chinese |
| [PRE18](../PRE18-heading-structure-rebuild.md) | 标题层级重建 | 扁平 H2 → H1-H4 四级层次 | 通用 |

## FIX 组 — 结构修复（2 个）

安全网。处理因工具链或人为操作导致的残损。

| 基因 | 名称 | 核心动作 | 优先级 |
|------|------|----------|--------|
| [FIX1](../FIX1-restore-lost-section.md) | 恢复丢失节 | 从 history JSON 恢复缺失标准节 | P0 |
| [FIX25](../FIX25-section-position-repair.md) | 分节位置修复 | 修复古籍标题在非顶级段落前的错位 | — |

## HKP 组 — 缺失补充（1 个）

重构后补齐该 type 应有的标准结构。

| 基因 | 名称 | 核心动作 |
|------|------|----------|
| [HKP7](../HKP7-add-section.md) | 补必要节 | 补充该 type 应有但缺失的标准节 |

## QLT 组 — 重构门禁（1 个）

每次重构操作后的强制质量检查。

| 基因 | 名称 | 核心动作 |
|------|------|----------|
| [QLT6](../QLT6-size-loss-detection.md) | 字数损失检测 | 对比重构前后字数，防止批量操作误删内容 |

---

## 执行链路

```
EVV1/EVV2/EVV4 (分析规划)
  ↓
RFT2/RFT9 (结构/叙事重排) ─→ QLT6 (字数校验)
  ↓
HKP7 (补齐缺失节) → RFT1/RFT10 (去重合并)
  ↓
QRY1 (动态化) / RFT7 (年份页去重)
```

辅助层：PRE8/PRE18（语料底层重建）、FIX1/FIX25（残损修复安全网）
