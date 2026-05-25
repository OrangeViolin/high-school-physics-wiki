# Gene 库：与"演化"主题相关的基因聚类

> 日期：2026-05-18  
> 目的：整理 gene 库中与知识演化、结构演化、类型体系演化直接相关的基因，供 wiki 建库后期治理阶段参考。

---

## 概念界定

这里"演化"涵盖三层含义：

1. **内容结构演化**：wiki 页面节结构的重组、叙事逻辑的调整
2. **类型/分类体系演化**：随建库深入而扩展或修正的 type 体系、实体分类树
3. **实体标注演化**：对已标注实体的批量反思、边界修正、跨类型迁移

---

## CRR 组：实体标注演化（5 个）

来源：shiji-kb 史记实体标注实践，scope 均为 classical-chinese（前 4 个 applicable: false，为专项基因）。

| 基因 | 名称 | 核心动作 | WU |
|------|------|---------|-----|
| [CRR1](../CRR1-chapter-entity-reflection.md) | chapter-entity-reflection | 按章深度反思，检测类型误标/边界错误/遗漏实体，每章平均 30–80 处修正 | 50 |
| [CRR2](../CRR2-cross-type-entity-migration.md) | cross-type-entity-migration | 跨类型系统性迁移（always/context/exclude 三类词表 + 两阶段执行），先于 CRR4 运行 | 35 |
| [CRR3](../CRR3-entity-boundary-repair.md) | entity-boundary-repair | 实体边界切分错误综合反思，主动搜索已知误标模式（vs 启发式检测），三阶段置信度分治 | 40 |
| [CRR4](../CRR4-type-internal-multround-reflection.md) | type-internal-multround-reflection | 按类型多轮反思纠错（R1–R7），未分类驱动 + 白名单审计 + L1–L5 分层诊断，目标 100% 分类 | 60 |
| [CRR5](../CRR5-entity-taxonomy-audit.md) | entity-taxonomy-audit | 实体索引分类树审计，检测跨类重复，建议新增/合并/重分类 | 20 |

**执行顺序**：CRR2（清源头类型错误）→ CRR3（修边界）→ CRR4（细分类）→ CRR1（按章反思）→ CRR5（审计分类树）

---

## RFT 组：页面/知识结构演化（8 个活跃 + 1 个废弃）

scope: general，多数 applicable: true，可跨项目复用。

| 基因 | 名称 | 核心动作 | WU |
|------|------|---------|-----|
| [RFT1](../RFT1-deduplicate.md) | deduplicate | 合并高度重叠词条，副页改重定向 | 50 |
| [RFT2](../RFT2-restructure-sections.md) | restructure-sections | 章节逻辑重排（不增删内容，只重排） | 40 |
| [RFT3](../RFT3-segment-paragraphs.md) | segment-paragraphs | 超长段落切分为语义独立段 | 30 |
| [RFT4](../RFT4-chapter-cross-link.md) | chapter-cross-link | 章节页间交叉引用补充 | 30 |
| [RFT5](../RFT5-type-system-reclassify.md) | type-system-reclassify | 类型体系扩展后历史词条批量迁移（concept→theory/system/method 等） | 50 |
| ~~RFT6~~ | concept-taxonomy-decompose | 已迁移至 EVV4 | — |
| [RFT7](../RFT7-year-page-dedup.md) | year-page-dedup | 年份页（NNN年）去重与合并 | 30 |
| [RFT9](../RFT9-narrative-restructure.md) | narrative-restructure | 段落/叙事逻辑深度重组（节内容不变，逻辑线重排） | 50 |
| [RFT10](../RFT10-dedup-wiki-pages.md) | dedup-wiki-pages | 批量 wiki 页去重（对比内容相似度） | 40 |

## QRY 组：语义查询（1 个）

基于 `::: query` 动态查询块的语义列表重构。

| 基因 | 名称 | 核心动作 | WU |
|------|------|---------|-----|
| [QRY1](../QRY1-group-by-query-refactor.md) | group-by-query-refactor | 按 query 分组重构统计页（原 RFT8） | 20 |

**典型使用场景**：建库中期 enrich 轮次结束后，页面结构已杂乱，以 RFT2/RFT9 重组；类型体系扩展后，以 RFT5 批量治理；`type=overview/list` 页的静态列表以 QRY1 动态化。

---

## ONT 组：本体/分类树演化（2 个）

| 基因 | 名称 | 核心动作 | WU |
|------|------|---------|-----|
| [ONT1](../ONT1-entity-to-class.md) | entity-to-class | 将实体二级分类结果升格为 OWL/RDF 本体类（TTL 序列化，含约束规则） | 60 |
| [ONT2](../ONT2-bottom-up-taxonomy.md) | bottom-up-taxonomy | 数据驱动的概念分类树构建：实例统计→归纳分类→拆分/合并→TTL 追加 | 80 |

ONT 组是 CRR/RFT 治理后的上游输出物，将 wiki 内的分类实践形式化为可复用本体。

---

## FIX 组（相关 1 个）

| 基因 | 名称 | 核心动作 | WU |
|------|------|---------|-----|
| [FIX19](../FIX19-type-evolution.md) | type-evolution | 审查类型体系完备性，检测重复/重叠类型标签，建议新增类型，执行迁移计划 | 20 |

FIX19 是类型体系演化的轻量入口，适合周期性健康检查，发现问题后引导使用 RFT5/RFT6 深入处理。

---

## 协作关系图

```
实体层演化（CRR）         结构层演化（RFT）         本体层（ONT）
─────────────────         ─────────────────         ────────────
CRR2 清类型源头  ──┐
CRR3 修边界      ──┤
CRR4 细分类      ──┤──→ CRR5 审计分类树 ──→ ONT1/ONT2 升格本体
CRR1 按章反思    ──┘

FIX19 类型体系检查 ──→ RFT5 批量迁移 ←── RFT6 分解规划
                        RFT2/RFT9 结构重组
                        RFT1/RFT10 去重合并
```

---

## 总量统计

| 组 | 数量 | applicable: true | scope |
|----|------|-----------------|-------|
| CRR | 5 | 1（CRR5） | 4 classical-chinese + 1 general |
| RFT | 10 | 10 | general |
| ONT | 2 | 未设/默认 | general |
| FIX（相关） | 1 | 1 | general |
| **合计** | **18** | **12** | — |
