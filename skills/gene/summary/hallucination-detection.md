# 幻觉发现与防控类基因总览

汇总所有与 **AI 生成内容真实性验证、幻觉引文检测、事实一致性核查** 相关的基因。

这类基因的共同特征：**输入是 AI 生成/辅助的 wiki 内容，输出是"哪里可能是编造的"报告或直接修复**，对抗 LLM 的幻觉倾向。

幻觉在 wiki 中主要表现为三类：

```
H1 · 引文幻觉   → AI 编造了原文中不存在的引文（最危险，最隐蔽）
H2 · 事实幻觉   → AI 捏造了事件/关系/数字等陈述性事实（难以全自动检测）
H3 · 归因幻觉   → 引文存在但归属错误（说话者/章节/PN 对不上）
```

---

## H1 · 引文幻觉（字符串级验证）

最可机器验证的一类：引文要么在原文中存在，要么不存在。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [COR9-offline-citation-integrity](../COR9-offline-citation-integrity.md) | 60 | 对全部引号/"blockquote"引文做字符串级原文验证，输出 `FABRICATED_QUOTE`，critical 级自动替换占位符；anti-hallucination 最基础防线 |
| [FIX9-quote-attribution-audit](../FIX9-quote-attribution-audit.md) | 40 | 三层审计：PN 定位→发言人归因→引文文本原文存在性，删除幻觉引文；L1 发现 + L2 修复一体 |
| [CHK8-citation-validity](../CHK8-citation-validity.md) | 25 | 引文五维合法性检查：PN 格式/章节存在性/引文内容匹配/句子完整性/主题相关性 |
| [QUO21-pn-sentence-alignment-check](../QUO21-pn-sentence-alignment-check.md) | 30 | 检测 PN 编号正确但摘录了错误句子的系统性错误（PN 块第一句≠含实体的句子） |

---

## H3 · 归因幻觉（PN 与引文语义一致性）

引文文字存在，但 PN 对错或发言者对错。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [QUO6-pn-verify](../QUO6-pn-verify.md) | 15 | 验证 blockquote 引注 PN 值与语料实际段落是否一致（格式+范围合规） |
| [QUO10-cross-chapter-pn-verify](../QUO10-cross-chapter-pn-verify.md) | 20 | 验证 PN 所指原文段落与页面引文内容是否语义吻合（捏造时 PN 往往无法对齐） |
| [FIX18-citation-content-audit](../FIX18-citation-content-audit.md) | 30 | 引文语义级精确审计：检查 PN 引用文本是否与 corpus 实际段落一致、边界是否正确切割 |
| [QUO24-pn-accuracy-audit](../QUO24-pn-accuracy-audit.md) | 30 | 核查"本书引用"节 PN 标注是否与 corpus 实际内容一致，检测文字错位/段落漂移 |
| [QUO8-citation-relevance-audit](../QUO8-citation-relevance-audit.md) | 30 | 审查引文与页面主题相关性，替换"引文存在但风马牛不相及"的类幻觉 |

---

## H2 · 事实幻觉（陈述性内容可信度）

最难全自动验证，需要语义推理与跨页交叉对比。

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [RSN3-contradiction-detect](../RSN3-contradiction-detect.md) | 40 | 跨篇章扫描矛盾/反常事实/时间矛盾/数量矛盾，标记疑似幻觉陈述 |
| [RSN5-fact-credibility](../RSN5-fact-credibility.md) | 80 | 历史记载深度可信度评估与真伪判断，区分史料可查与推断 |
| [KLG4-accuracy-evaluate](../KLG4-accuracy-evaluate.md) | 50 | 随机+分层抽样，逐条对照原文评估断言准确率/召回率 |
| [KLG6-confidence-calibrate](../KLG6-confidence-calibrate.md) | 30 | 综合多重信号为每条事实分配置信度分数，标记低置信断言 |
| [QUO23-inline-pn-assertion-verify](../QUO23-inline-pn-assertion-verify.md) | 50 | 行内 PN 断言语义核验：提取断言句与 pn-source 对比，检测"断言不在书中"的幻觉 |
| [QUO22-assertion-pn-density-fix](../QUO22-assertion-pn-density-fix.md) | 40 | 发现叙述句/PN 比 >5 的页面（大量无引文断言），追加 PN 引注强制溯源 |

---

## 预防层（写入时的防幻觉约束）

在 AI 生成内容时即介入，减少幻觉发生概率。

| 基因 | WU | 一句话定义 | 作用 |
|------|-----|----------|----|
| [CHK4-exhaustive-coverage-verify](../CHK4-exhaustive-coverage-verify.md) | 20 | 穷举语料中所有实例逐一核对是否建页，防止系统性遗漏形成的"幻觉覆盖" | 防遗漏 |
| [CRR1-chapter-entity-reflection](../CRR1-chapter-entity-reflection.md) | 25 | 按章实体标注反思：检测未闭合/空标注/错误嵌套，防止 AI 凭空标注不存在实体 | 防虚构实体 |
| [RCH9-historical-evaluation-section](../RCH9-historical-evaluation-section.md) | 20 | 明确禁止捏造史料中未出现的历史评价，强制原文引注四段式结构 | 防虚构评价 |

---

## 与引文生产类基因的关系

以下基因**产生**引文内容，是幻觉的主要来源，应与上述检测基因配套使用：

| 产生基因 | 推荐配套检测 | 说明 |
|---------|------------|------|
| [QUO1-add-quote](../QUO1-add-quote.md) | COR9 → CHK8 | 每次补引文后必须做字符串验证 |
| [QUO2-add-pn-citations](../QUO2-add-pn-citations.md) | QUO6 → QUO10 | 补 PN 后验证 PN 与引文语义一致 |
| [NEW1-create-page](../NEW1-create-page.md) | FIX9 → KLG4 | 新建页面后做引文审计+准确率抽样 |
| [NEW8-quote-page](../NEW8-quote-page.md) | COR9 | 金句页专门做原文存在性验证 |

---

## Butler 调度建议

| 频率 | 基因 | 说明 |
|------|------|------|
| 每轮必做 | COR9 | 任何有引文的页面提交前做字符串验证 |
| 每轮门控 | CHK8 | 作为 gate：citation 不通过不推进 |
| 每 3 轮 | FIX9, FIX18, QUO6, QUO10 | 引文语义审计+PN 一致性审计 |
| 每 5 轮 | RSN3, QUO23, KLG4 | 跨页矛盾检测和行内 PN 断言核验 |
| 按需 | RSN5, KLG6, QUO22 | 重点页面深度可信度评估 |

---

## 幻觉发现流水线

```
写入阶段
  QUO1/QUO2/NEW1（生成引文/PN）
      ↓ 立即
  COR9（字符串验证）→ FABRICATED_QUOTE 列表
      ↓ 通过
  CHK8（五维合法性门控）
      ↓ 通过
存储阶段
  QUO6（PN 格式）→ QUO10（PN 语义对齐）→ FIX18（引文语义审计）→ QUO24（批量漂移）
      ↓
  FIX9（三层审计修复幻觉引文）
      ↓
深度审计阶段
  RSN3（跨页矛盾）→ QUO23（行内 PN 断言核验）→ KLG4（准确率抽样）→ KLG6（置信度）
```
