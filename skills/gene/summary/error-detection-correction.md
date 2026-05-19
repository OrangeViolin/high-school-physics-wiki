# 错误发现与纠错类基因总览

汇总所有与**错误发现、格式检查、质量审计、错误修复、规则积累**相关的基因。

这类基因的共同特征：**输入是已有页面/库状态，输出是"哪里有问题"的报告或直接修复**，驱动纠错闭环。

---

## 总体分层

```
L1 · 发现层   → 找到问题，不修改（CHK / LNT / QLT / SCN / HKP 扫描类）
L2 · 修复层   → 执行修改（FIX / HKP 修复类 / CRR）
L3 · 规则层   → 把错误沉淀为规则，防复发（RUL / MTD / FIX20）
```

任一错误走完 L1→L2→L3 才算真正关闭。只修复不沉淀规则，下轮会重复犯同类错误。

---

## L1 · 发现层

### CHK 组 — 质检清单（结构化逐项核查）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [CHK1-person-page-checklist](../CHK1-person-page-checklist.md) | 20 | 人物页升档前逐项核查格式和内容质量 |
| [CHK2-reference-page-checklist](../CHK2-reference-page-checklist.md) | 15 | 参考文献词条升档前按8项核查特有质量维度 |
| [CHK3-content-boundary-audit](../CHK3-content-boundary-audit.md) | 25 | 审计页面是否超出本wiki语料范围（书内/书外/洞察三分） |
| [CHK4-exhaustive-coverage-verify](../CHK4-exhaustive-coverage-verify.md) | 20 | 枚举语料中所有该类实例，逐一核对是否建页 |
| [CHK6-wiki-page-compliance](../CHK6-wiki-page-compliance.md) | 20 | 全量合规检查：文档结构(N1-N6) + 文字内容(C1-C8) 共14项 |
| [CHK7-new-page-system-check](../CHK7-new-page-system-check.md) | 30 | 新页面系统集成核验：渲染/PN插件/Infobox/wikilink/History/Recent 7项 |
| [CHK8-citation-validity](../CHK8-citation-validity.md) | 25 | 引文五维合法性检查：PN格式/引文存在/归因正确/相关性/格式规范 |

**CHK6 的14项检查（最常用）：**

文档结构：N1 PN格式、N2 wikilink形式、N3 frontmatter完整性、N4 label唯一性、N5 标题无wikilink、N6 YAML特殊字符

文字内容：C1 破折号滥用、C2 巨型段落、C3 AI链式表达、C4 无PN断言、C5 语义块空行、C6 引文格式、C7 标题wikilink、C8 截断wikilink

---

### LNT 组 — 格式 Lint（自动化格式扫描）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [LNT1-paragraph-format-lint](../LNT1-paragraph-format-lint.md) | 20 | 段落四类问题：引号完整性/平行结构/合并机会/异常长度 |
| [LNT2-punctuation-format-lint](../LNT2-punctuation-format-lint.md) | 15 | 标点一致性：全角半角混用/引号配对/标点上下文合法性 |
| [LNT3-frontmatter-integrity](../LNT3-frontmatter-integrity.md) | 10 | frontmatter 结构完整性：YAML格式/必填字段/值域合法性 |
| [LNT4-html-quality-lint](../LNT4-html-quality-lint.md) | 8 | HTML结构完整性：标签闭合/编码声明/特殊字符转义 |
| [LNT5-table-format-lint](../LNT5-table-format-lint.md) | 5 | Markdown表格列宽视觉对齐 |
| [LNT6-lint-list-spacing](../LNT6-lint-list-spacing.md) | 5 | 修复列表标记后缺少空格问题 |
| [LNT7-quote-break-repair](../LNT7-quote-break-repair.md) | 10 | 修复段首右引号碎片（agent切分导致） |
| [LNT8-classical-format-lint](../LNT8-classical-format-lint.md) | 25 | 古籍格式四项：赞文格式/标题编号/分节位置/段落编号完整性 |
| [LNT9-partial-wikilink-lint](../LNT9-partial-wikilink-lint.md) | 10 | 检测wikilink将英文单词拆散的问题 |
| [LNT10-footnote-position-lint](../LNT10-footnote-position-lint.md) | 12 | 脚注位置和配对问题 |
| [LNT11-footnote-completeness](../LNT11-footnote-completeness.md) | 10 | 对比PDF脚注总数与Markdown脚注数量，发现丢失脚注 |
| [LNT12-non-latin-ocr](../LNT12-non-latin-ocr.md) | 15 | 非拉丁文字章节OCR质量核验 |
| [LNT13-annotation-symbol-cleanup](../LNT13-annotation-symbol-cleanup.md) | 30 | 清理正文中泄漏的KG标注符号 |

---

### QLT 组 — 质量审计（抽查与评分）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [QLT1-quality-audit](../QLT1-quality-audit.md) | 100 | 随机抽5页逐项运行Q-check，问题写入队列 |
| [QLT4-stub-triage](../QLT4-stub-triage.md) | 30 | 重新评估stub优先级：高引用升P1，长期无人降P3 |
| [QLT6-size-loss-detection](../QLT6-size-loss-detection.md) | 3 | 每次编辑后字数损失检测：≥20%立即回滚，10-20%人工确认 |
| [QLT7-list-page-gap](../QLT7-list-page-gap.md) | 20 | 列表页成员缺口审计：有词条但未被列表收录的遗漏项 |
| [QLT9-editorial-quality-gate](../QLT9-editorial-quality-gate.md) | 15 | 检测空洞评价和无信息增量语句 |
| [QLT10-quality-assessment-7d](../QLT10-quality-assessment-7d.md) | 7 | 7维度自动化质量评分，输出优先升级清单 |
| [QLT11-editorial-fluff-detection](../QLT11-editorial-fluff-detection.md) | 5 | 废话三类检测：复读/评价语/阐释性提升 |
| [QLT12-random-sample-diagnosis](../QLT12-random-sample-diagnosis.md) | 20 | 随机抽5页对照8项标准诊断，问题写入队列 |

---

### HKP 扫描类 — 运营层面健康扫描

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [HKP13-format-check](../HKP13-format-check.md) | 5 | 基础格式问题：缺一级标题/frontmatter缺失/YAML格式错误 |
| [HKP22-page-format-check](../HKP22-page-format-check.md) | 5 | 全库格式巡检：无frontmatter/无一级标题，每11轮执行 |
| [HKP47-frontmatter-validation](../HKP47-frontmatter-validation.md) | 15 | 全库frontmatter结构校验：缺失必填字段/类型错误/值域违规 |
| [HKP62-housekeeping-scan](../HKP62-housekeeping-scan.md) | 60 | 全库健康检查，发现问题写入队列，不修改页面 |

---

### QUO 发现类 — 引文问题发现

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [QUO6-pn-verify](../QUO6-pn-verify.md) | 15 | 验证blockquote引注PN值是否与语料实际段落一致 |
| [QUO7-pn-format-lint](../QUO7-pn-format-lint.md) | 10 | 全库扫描PN引注格式违规，自动修复可修模式 |
| [QUO8-citation-relevance-audit](../QUO8-citation-relevance-audit.md) | 30 | 核查引文是否与页面主题直接相关，替换泛泛提及型引文 |
| [QUO21-pn-sentence-alignment-check](../QUO21-pn-sentence-alignment-check.md) | 30 | 检测PN编号正确但摘录了错误句子的系统性错误 |
| [QUO22-assertion-pn-density-fix](../QUO22-assertion-pn-density-fix.md) | 40 | 发现叙述句/PN比>5的页面，为关键断言句追加PN引注 |

---

### SCN / LNK / RSN / KLG 中的发现类

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [QUO24-pn-accuracy-audit](../QUO24-pn-accuracy-audit.md) | 30 | 核查引文PN是否与corpus实际段落内容一致 |
| [SCN16-cross-project-diff](../SCN16-cross-project-diff.md) | 30 | 对兄弟wiki做全维度差异扫描：gene覆盖/质量规范/插件/脚本 |
| [SCN19-zero-revision-discovery](../SCN19-zero-revision-discovery.md) | 10 | 发现存在页面但无revision历史记录的无跟踪页面 |
| [LNK12-wikilink-integrity](../LNK12-wikilink-integrity.md) | 30 | 扫描修复英文单词内部wikilink（禁止拆词） |
| [LNK14-union-audit](../LNK14-union-audit.md) | 30 | 审计REDIRECT页面，检查独有内容是否已完整并入目标页 |
| [LNK15-alias-namespace-dedup](../LNK15-alias-namespace-dedup.md) | 25 | 审计全局别名唯一性，检测多页面共享同一别名 |
| [RSN3-contradiction-detect](../RSN3-contradiction-detect.md) | 40 | 批量扫描识别跨篇章矛盾/反常事实/时间矛盾/数量矛盾 |
| [RSN5-fact-credibility](../RSN5-fact-credibility.md) | 80 | 历史记载深度可信度评估与真伪判断 |
| [KLG4-accuracy-evaluate](../KLG4-accuracy-evaluate.md) | 50 | 随机抽样+分层抽样+边界案例测试，计算准确率/召回率 |
| [KLG6-confidence-calibrate](../KLG6-confidence-calibrate.md) | 30 | 综合多重信号为每条事实分配置信度分数 |

---

## L2 · 修复层

### FIX 组 — 错误修复（P0 最高优先级）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [FIX1-restore-lost-section](../FIX1-restore-lost-section.md) | 2 | 从history JSON恢复当前页面缺失的历史节 |
| [FIX2-restore-citation-body](../FIX2-restore-citation-body.md) | 3 | 引文节标题存在但内容空洞时，从历史版本恢复引文内容 |
| [FIX3-revert-expand-loss](../FIX3-revert-expand-loss.md) | 3 | 批量恢复expand/enrich操作导致内容丢失的缺失节 |
| [FIX4-fix-timeline-entry](../FIX4-fix-timeline-entry.md) | 2 | 修复年表中因单字别名误匹配导致的错误归属事件 |
| [FIX5-audit-repair-queue](../FIX5-audit-repair-queue.md) | 1 | 批量检测近期操作页面字数损失，critical结果写入队列 |
| [FIX6-cot-text-repair](../FIX6-cot-text-repair.md) | 40 | 检测并将AI推理链式文字转化为流畅散文 |
| [FIX8-type-field-audit](../FIX8-type-field-audit.md) | 30 | 通过内容特征词检测type字段与实际内容不符的页面 |
| [FIX9-quote-attribution-audit](../FIX9-quote-attribution-audit.md) | 40 | 三层次引文审计：PN定位/发言人归因/引文文本实际存在 |
| [FIX10-pn-format-repair](../FIX10-pn-format-repair.md) | 30 | 扫描全库识别不规范PN格式，批量修复为独立标注标准格式 |
| [FIX11-compound-wikilink-merge](../FIX11-compound-wikilink-merge.md) | 40 | 检测并合并被错误拆分为相邻独立wikilink的复合词 |
| [FIX12-backfill-revision-history](../FIX12-backfill-revision-history.md) | 25 | 解析git log逆向重建缺失的修订条目 |
| [FIX13-office-table-duplicate-scan](../FIX13-office-table-duplicate-scan.md) | 35 | 系统性扫描官职页面历任列表，识别重复记录和伪标题 |
| [FIX14-bibtex-wikilink-repair](../FIX14-bibtex-wikilink-repair.md) | 10 | 清除bibtex代码块内部错误注入的wikilink标记 |
| [FIX15-frontmatter-wikilink-repair](../FIX15-frontmatter-wikilink-repair.md) | 10 | 清除frontmatter纯文本字段中被错误注入的wikilink语法 |
| [FIX16-wikilink-false-positive-purge](../FIX16-wikilink-false-positive-purge.md) | 30 | 识别并清除自动链接化工具产生的误链，修复脚本防复发 |
| [FIX17-citation-type-audit](../FIX17-citation-type-audit.md) | 25 | 系统审计citation_type字段误分类并批量修复 |
| [FIX18-citation-content-audit](../FIX18-citation-content-audit.md) | 30 | 检查PN引文文本是否与corpus实际段落一致 |
| [FIX19-type-evolution](../FIX19-type-evolution.md) | 20 | 检测重复/重叠类型标签，建议新增类型，执行迁移计划 |
| [FIX20-systematic-fix-loop](../FIX20-systematic-fix-loop.md) | 40 | 孤例错误→诊断根因→定义扩散规则→全库搜索→批量修复→记录 |
| [FIX21-formula-qa](../FIX21-formula-qa.md) | 15 | 检查数学公式渲染质量：KaTeX兼容性/LaTeX符号转义 |
| [FIX22-git-lost-found-extract](../FIX22-git-lost-found-extract.md) | 8 | 从.git/lost-found/中提取blob，恢复误删文件 |
| [FIX23-bracket-removal-repair](../FIX23-bracket-removal-repair.md) | 15 | 扫描修复因错误去除【】括号导致的丢字问题 |
| [FIX25-section-position-repair](../FIX25-section-position-repair.md) | 15 | 修复古籍标注文件中分节位置错误 |

---

### CRR 组 — 实体审查纠错

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [CRR1-chapter-entity-reflection](../CRR1-chapter-entity-reflection.md) | 50 | 单章深度反思：检测并修正类型误标/边界错误/遗漏实体 |
| [CRR2-cross-type-entity-migration](../CRR2-cross-type-entity-migration.md) | 35 | 系统性类型错误时，将词汇整体从源类型迁移到目标类型 |
| [CRR3-entity-boundary-repair](../CRR3-entity-boundary-repair.md) | 40 | 全库实体边界切分错误检测与修复 |
| [CRR4-type-internal-multround-reflection](../CRR4-type-internal-multround-reflection.md) | 60 | 单类型多轮系统性反思，通过未分类驱动和白名单冲突审计发现误标 |
| [CRR5-entity-taxonomy-audit](../CRR5-entity-taxonomy-audit.md) | 20 | 审计实体索引分类树，检测跨类重复和错误分类 |

---

### HKP 修复类

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [HKP31-fix-dash-density](../HKP31-fix-dash-density.md) | 20 | 扫描违规使用——的段落，按语义判断替换为正确标点 |

---

## L3 · 规则层（错误→规则，防复发）

| 基因 | WU | 一句话定义 |
|------|-----|----------|
| [RUL1-annotation-error-to-rule](../RUL1-annotation-error-to-rule.md) | 15 | 修正标注错误后，提取错误模式写入规则文件，并扫描其他章节同类错误 |
| [MTD4-practice-distill](../MTD4-practice-distill.md) | 20 | 将实践经验持续沉淀为方法论：扫描近期经验→分类→合并到memory→提炼标准化方法论 |
| [FIX20-systematic-fix-loop](../FIX20-systematic-fix-loop.md) | 40 | 孤例→根因→扩散规则→全库→批量修复→记录（兼属L2+L3） |

---

## 纠错闭环标准流程

```
发现（L1）
  CHK6/LNT/QLT 扫描 → 报告问题清单

修复（L2）
  FIX/CRR/HKP31 → 批量修复存量
  QLT6 → 每次编辑后字数检测，Critical立即回滚

沉淀规则（L3）
  RUL1 → 写入规则文件（what/when/how to detect/how to fix）
  MTD4 → 提炼为方法论
  → 规则归档到 ref/spec/
  → 下轮 W4/CHK7 加入该规则的检查
```

---

## 按错误类型的快速索引

| 错误类型 | 发现 gene | 修复 gene | 规则化 |
|---------|----------|----------|--------|
| 字数骤降/关键节丢失 | QLT6 | FIX1/2/3，git checkout | QLT6铁律 |
| 破折号滥用 | CHK6-C1, LNT2 | HKP31 | RUL1 |
| AI链式/废话 | CHK6-C3, QLT11, QLT9 | FIX6 | MTD4 |
| PN格式错误 | CHK6-N1, QUO7 | FIX10 | RUL1 |
| 无PN断言 | CHK6-C4, QUO22 | 补引文或删叙述 | CHK8规则 |
| PN引文内容不符 | QUO24, QUO6, FIX18 | FIX18 | RUL1 |
| wikilink截断/误拆 | CHK6-N2, LNT9, LNK12 | FIX11/15/16 | RUL1 |
| frontmatter缺失/错误 | CHK6-N3, LNT3, HKP47 | FIX（手工补全）, HKP13 | LNT3规则 |
| label不唯一 | CHK6-N4 | FLD5, NEW19 | — |
| 段落超长 | CHK6-C2, LNT1 | PRE2 | — |
| 引文不相关/归因错误 | QUO8, FIX9 | QUO8替换 | RUL1 |
| 实体边界错误 | CRR1/3/4 | CRR2/3 | RUL1 |
| 类型字段错误 | FIX8, CRR5 | FIX19, CRR2 | RUL1 |
| history/recent缺失 | CHK7-S5/S6, SCN19 | FIX12 | CHK7规则 |
| REDIRECT合并不完整 | LNK14 | LNK14修复 | — |
| 批量操作误删内容 | QLT6, FIX5 | FIX3，git回滚 | QLT6铁律 |

---

## butler 调度建议

| 频率 | 执行 gene |
|------|----------|
| 每轮（每页编辑后） | QLT6（字数检测）、QLT11（废话三类） |
| 每轮（提交前） | CHK6（本轮新建/修改页）、CHK7-S5/S6（新建页首次） |
| 每 mod 11 轮 | HKP22（全库格式巡检）、HKP47（frontmatter校验） |
| 每 mod 17 轮 | QUO7（PN格式全库扫描）、LNK12/LNT9（wikilink lint） |
| 每 mod 29 轮（W5） | QLT12（随机抽样诊断）、HKP62（全库健康扫描）、QUO24（PN准确度）、RSN3（矛盾检测） |
| 按需/P0触发 | FIX1-25（发现即处理）、CRR1-5（实体批量错误）、RUL1（每次修复后） |
