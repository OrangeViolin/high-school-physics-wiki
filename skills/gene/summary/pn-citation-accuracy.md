# PN 溯源准确性与描述准确性类基因总览

汇总所有与 **PN 引注是否指向正确语料段落** 和 **wiki 词条描述/断言是否忠实于原文** 相关的基因。

与幻觉检测（hallucination-detection.md）的区别：幻觉检测聚焦"引文是否被捏造"，本文聚焦"引文确实存在，但指向是否准确"以及"没有引文支撑的描述如何被核验"。两者有重叠，但本文更关注**溯源精度**而非虚实二元判断。

---

## 一、PN 基础设施（溯源的前提）

PN 核验的所有工具都依赖以下两步的产出。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| PRE7-chapter-pn-assign | 15 | 对章节语料全量标注 `[NNN-PPP]` 锚点，是 PN 可查询的物理基础 |
| PRE20-build-pn-source | 10 | 将章节页 PN 标注合并为 `data/pn-source.json`，供所有核验工具的统一查询入口 |
| QUO20-entity-citation-search | 10 | 按关键词在 pn-source.json 中搜索 PN，用于补引和验证引文来源 |

---

## 二、PN 溯源准确性

### A. PN 格式规范（核验前置）

PN 格式错误会导致溯源工具误报或漏报，需先清理。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| QUO7-pn-format-lint | 10 | PN 引注格式全库巡检（10+ 种模式），支持 `--fix` 自动修复 |
| FIX10-pn-format-repair | 10 | 针对四类格式错误（顿号/斜线/括号/位数）的批量修复 |

### B. PN 与引文的对应核验

核心问题：**引文里写的 PN，真的指向那段话吗？**

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| QUO6-pn-verify | 15 | 从 pn-source.json 反查：blockquote 标注的 PN 是否在该章存在，引文关键词能否在对应段落中命中 |
| QUO10-cross-chapter-pn-verify | 20 | 跨章验证：PN 所指段落与引文文字的语义一致性（检测 WRONG_PN / NEAR_MATCH） |
| SCN15-pn-accuracy-audit | 30 | 全库扫描"本书引用"节，批量检测 PN 标注与 corpus 原文的偏差（段落漂移/文字错位） |
| QUO21-pn-sentence-alignment-check | 30 | PN 块内句子对齐：PN 编号正确，但摘录的是块内错误句子（如首句而非含实体的句子） |

### C. 引文真实性（与 hallucination-detection 重叠层）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| COR9-offline-citation-integrity | 60 | 字符串级原文验证：引文要么在语料中存在，要么报 `FABRICATED_QUOTE` |
| FIX9-quote-attribution-audit | 40 | 三层审计（PN 定位 → 归因 → 原文存在性），一体化发现并修复幻觉引文 |
| CHK8-citation-validity | 25 | 五维合法性门控（PN 格式/章节存在/引文内容匹配/句子完整/主题相关性） |

### D. 引文覆盖度（溯源密度）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| QUO22-assertion-pn-density-fix | 40 | 发现断言句/PN 比 >5 的页面，为无引注断言句追加 PN，强制溯源 |
| QUO23-inline-pn-assertion-verify | 35 | 验证行内 PN 前的断言描述与原文段落的关键词覆盖率（≥50% 视为支撑） |
| QUO8-citation-relevance-audit | 30 | 审查引文与页面主题相关性，替换"风马牛不相及"的低溯源价值引文 |

---

## 三、描述准确性

### A. 描述字段维护

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| FLD1-update-description | 10 | 补写/修正 frontmatter description 字段（≤50 字，格式：角色＋特征＋PN） |
| FLD7-domain-field-backfill | 10 | 从语料识别并回填 `field` 领域字段，修正误分类实体的描述属性 |

### B. 内容与来源可信度评估

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| QUO14-textual-criticism | 30 | 为引文标注版本来源，标注不同版本间的实质差异，评估引文文本可信度 |
| RSN4-source-trace | 40 | 追溯历史记载的信息源头和传播链，评估二手/三手来源的可靠性 |
| RSN5-fact-credibility | 80 | 七大推理维度深度评估历史记载可信度，区分可查史料与推断 |
| KLG4-accuracy-evaluate | 50 | 随机+分层抽样，逐条对照原文评估断言准确率/召回率，输出数字化质量指标 |

---

## 精度核验流水线

```
前提层（确保 PN 可查）
  PRE7（标注锚点） → PRE20（构建索引） → QUO20（按需搜索）

PN 格式层（清理噪声）
  QUO7 / FIX10

PN 溯源层（核心）
  QUO6（单页 PN 核验）
    ↓
  QUO10（跨章语义一致性）
    ↓
  SCN15（全库批量审计）
    ↓
  QUO21（块内句子对齐）

引文真实性门控
  COR9（字符串验证）→ CHK8（五维门控）→ FIX9（修复）

描述准确性
  FLD1（补写描述）→ QUO22（追加 PN 溯源）→ QUO23（断言-PN 语义核验）
    ↓
  QUO14 / RSN4（来源可信度）→ RSN5 / KLG4（深度评估）
```

---

## 与其他 summary 的边界

| summary | 与本文的关系 |
|---------|------------|
| hallucination-detection.md | 重叠：COR9/FIX9/QUO10/SCN15 同时出现，但彼处聚焦"捏造/虚构"，本文聚焦"指向偏差/精度不足" |
| error-detection-correction.md | 本文的 QUO7/FIX10 等格式修复类也在彼处，但彼处不关注语义溯源层 |

---

## Butler 调度建议

| 频率 | 基因 | 说明 |
|------|------|------|
| 每次写入引文后 | COR9 → CHK8 | 字符串验证 + 五维门控，不通过不提交 |
| 每轮 | QUO6 | PN 核验，成本低，防日积月累的 PN 漂移 |
| 每 3 轮 | QUO10, QUO21 | 语义一致性 + 句子对齐，捕捉 QUO6 漏掉的精度问题 |
| 每 5 轮 | SCN15, FIX9 | 全库 PN 审计 + 引文溯源修复 |
| 按需（重点页面）| RSN4, RSN5, KLG4 | 描述可信度深度评估，优先旗舰词条 |
