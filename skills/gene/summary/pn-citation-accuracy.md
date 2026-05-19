# PN 引注准确性类基因总览

汇总所有与 **PN 引注质量**相关的基因，按问题类型分三类：**漂移**、**捏造**、**验证**。

```
漂移：引文在原文存在，但 PN 指向了错误位置
捏造：引文在原文根本不存在，是 AI 幻觉生成的
验证：引注处不是原文引用，而是对原文的概括，需检查该概括与 PN 段落是否相关
```

三类问题性质不同，检测手段也不同：漂移用**相似度/关键词匹配**，捏造用**字符串存在性**，验证用**关键词覆盖率**。

---

## 零、PN 基础设施（所有核验的前提）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [PRE7-chapter-pn-assign](../PRE7-chapter-pn-assign.md) | 15 | 对章节语料全量标注 `[NNN-PPP]` 锚点，是 PN 可查询的物理基础 |
| [PRE20-build-pn-source](../PRE20-build-pn-source.md) | 10 | 将章节页 PN 标注合并为 `data/pn-source.json`，供所有核验工具的统一查询入口 |
| [QUO20-entity-citation-search](../QUO20-entity-citation-search.md) | 10 | 按关键词在 pn-source.json 中搜索 PN，用于补引和验证引文来源 |
| [QUO7-pn-format-lint](../QUO7-pn-format-lint.md) | 10 | PN 引注格式全库巡检（括号/位数/顿号/斜线等 10+ 种格式错误），格式错误会导致核验工具误报 |
| [FIX10-pn-format-repair](../FIX10-pn-format-repair.md) | 10 | 批量修复四类格式错误，是所有核验的前置清理步骤 |

---

## 一、漂移（引文存在，PN 指向错误）

**场景**：blockquote 或行内括号中的引文确实出自原书，但标注的 PN 指向了错误段落（段落号偏移、跨章错引、块内取错句子）。

**核心特征**：在 pn-source.json 全库中**能找到**这段话，但**不在**标注的那个 PN 里。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [QUO6-pn-verify](../QUO6-pn-verify.md) | 15 | 单页 PN 核验：引文关键词能否在 pn-source[pn] 中命中，不一致则自动修正 |
| [QUO10-cross-chapter-pn-verify](../QUO10-cross-chapter-pn-verify.md) | 20 | 跨章语义一致性：PN 所指段落与引文内容是否语义吻合（WRONG_PN / NEAR_MATCH） |
| [QUO24-pn-accuracy-audit](../QUO24-pn-accuracy-audit.md) | 30 | 全库批量：扫描全页所有含 PN 的 blockquote，字符级相似度低于阈值则报偏差 |
| [QUO21-pn-sentence-alignment-check](../QUO21-pn-sentence-alignment-check.md) | 30 | 块内粒度：PN 号正确但摘录了块内错误的句子（取了第一句而非含实体的句子） |

**修复路径**：QUO6 高置信度自动修正；QUO10/QUO24 发现后交 FIX9 三层审计修复。

---

## 二、捏造（引文在原文根本不存在）

**场景**：blockquote 中的引文字面上在原书任何位置都找不到，是 AI 生成内容时凭空编造的，不应被引用。

**核心特征**：在 pn-source.json **全库子串搜索**命中率为零。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [COR9-offline-citation-integrity](../COR9-offline-citation-integrity.md) | 60 | 字符串级原文验证：引文前 10 字在 pn-source.json 全库子串搜索，命中则通过，否则报 `FABRICATED_QUOTE` |
| [CHK8-citation-validity](../CHK8-citation-validity.md) | 25 | 五维合法性门控：含"引文内容是否与 PN 匹配"维度，作为 gate 阻塞不合格引文提交 |
| [FIX9-quote-attribution-audit](../FIX9-quote-attribution-audit.md) | 40 | 三层审计（存在性 → 文本相似度 → 全语料搜索），一体化发现并删除/替换幻觉引文 |

**与漂移的区分**：COR9 在全库中找不到 → 捏造；找到了但不在标注 PN 位置 → 漂移。

---

## 三、验证（行内概括性引注与 PN 段落的相关性）

**场景**：正文中不是直接引用原文，而是作者对原文的概括陈述，后面跟一个 PN 作为出处（如"韩信于汉二年被拜为大将军（008-039）"）。需检查这个概括与 PN 所在段落是否描述了同一件事。

**核心特征**：不能要求字符串相似（概括与原话本来就不同），改用**断言关键词在原文段落中的覆盖率**。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [QUO22-assertion-pn-density-fix](../QUO22-assertion-pn-density-fix.md) | 40 | 前置：发现断言密度不足的页面（叙述/PN 比 >5），强制补 PN，保证概括性陈述有引注 |
| [QUO23-inline-pn-assertion-verify](../QUO23-inline-pn-assertion-verify.md) | 50 | 核心：提取行内 PN 前的断言关键词，分三类报告——ok（覆盖率达标）/ wrong_pn（全库有更好 PN）/ not_in_corpus（书外知识，建议改为外部知识标注） |
| [QUO8-citation-relevance-audit](../QUO8-citation-relevance-audit.md) | 30 | 相邻检查：blockquote 引文与页面主题相关性，排除"引文存在但风马牛不相及"的低质引注 |

**与漂移的区分**：漂移是原话但 PN 错了；验证是概括语句，期望的不是字面匹配而是语义支撑。

---

## 描述准确性（无 PN 支撑的叙述核查）

部分页面内容没有 PN 引注，需通过其他手段评估准确性。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [FLD1-update-description](../FLD1-update-description.md) | 10 | 补写/修正 frontmatter description 字段（角色＋特征＋PN，≤50字） |
| [FLD7-domain-field-backfill](../FLD7-domain-field-backfill.md) | 10 | 从语料识别并回填 `field` 领域字段，修正误分类实体的描述属性 |
| [QUO14-textual-criticism](../QUO14-textual-criticism.md) | 30 | 为引文标注版本来源，评估不同版本间的文本差异和可信度 |
| [RSN4-source-trace](../RSN4-source-trace.md) | 40 | 追溯历史记载信息源头和传播链，评估二手/三手来源的可靠性 |
| [RSN5-fact-credibility](../RSN5-fact-credibility.md) | 80 | 七大推理维度深度评估历史记载可信度，区分可查史料与推断 |
| [KLG4-accuracy-evaluate](../KLG4-accuracy-evaluate.md) | 50 | 随机+分层抽样，逐条对照原文评估断言准确率/召回率 |

---

## 三类问题对比

| | 漂移 | 捏造 | 验证 |
|--|------|------|------|
| 引注类型 | blockquote / 行内 PN | blockquote | 行内 PN |
| 引文性质 | 原话引用 | 原话引用（但不存在）| 概括性陈述 |
| 检测手段 | 相似度 / 关键词匹配 | 全库子串搜索 | 关键词覆盖率 |
| 期望结果 | 引文 ≈ pn-source[pn] | 全库能找到这段话 | pn-source[pn] 含断言关键词 |
| 核心 gene | QUO6 / QUO24 / QUO10 | COR9 / CHK8 | QUO23 |
| 修复 gene | FIX9 / QUO6（自动）| FIX9（删除/替换）| 人工核查 |

---

## 核验流水线

```
前提：PRE7 → PRE20（构建 pn-source.json）

格式清理：QUO7 / FIX10

─────────────────────────────────────────
一、捏造检测（优先，成本低，发现最严重问题）
  COR9（全库子串搜索）
    ├─ not_found → FABRICATED_QUOTE → FIX9 删除/替换
    └─ found but PN wrong → 转入漂移流程

二、漂移检测
  QUO6（单页快速核验）
    ↓ 有疑似问题
  QUO10（跨章语义一致性）
    ↓ 全库批量
  QUO24（相似度审计）
    ↓ 块内粒度
  QUO21（句子对齐）
  所有发现 → FIX9（修复）

三、验证（概括性引注）
  QUO22（先确保断言有 PN）
    ↓
  QUO23（关键词覆盖率 < 50% 报警）
    ↓ 人工核查 or 搜索正确 PN
─────────────────────────────────────────

门控：CHK8（五维合法性，写入前必过）
```

---

## Butler 调度建议

| 频率 | 基因 | 说明 |
|------|------|------|
| 每次写入引文后 | COR9 → CHK8 | 捏造检测 + 五维门控，不通过不提交 |
| 每轮 | QUO6 | 漂移核验，成本低，防 PN 日积月累偏移 |
| 每 3 轮 | QUO10, QUO21, QUO23 | 跨章一致性 + 句子对齐 + 断言验证 |
| 每 5 轮 | QUO24, FIX9 | 全库批量审计 + 引文溯源修复 |
| 按需（重点页面）| RSN4, RSN5, KLG4 | 无 PN 支撑的内容深度评估 |

---

## 与其他 summary 的边界

| summary | 与本文的关系 |
|---------|------------|
| hallucination-detection.md | 重叠：COR9/FIX9 同时出现；彼处按 H1/H2/H3 分类，本文按**检测手段**（漂移/捏造/验证）分类，两种视角互补 |
| error-detection-correction.md | QUO7/FIX10 格式修复类也在彼处，但彼处不关注语义溯源层 |
