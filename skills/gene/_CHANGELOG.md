# gene/ CHANGELOG — 基因库演化史

基因库（gene/）由各子 wiki 的"原子行动"体系提炼汇总而来，历经四个月、跨越五个项目仓库，最终以 RFC-memex-0013 命名为"基因"。命名的隐喻是：基因（spec）通过 butler skill 的表达（expression）转化为具体 wiki 内容；`local/` 目录对应同一基因在不同物种（wiki）中的差异化表达。本文记录从概念诞生到当前形态的完整演化过程。

---

## 第零代：shiji-kb 单文件原型期（2026-04-22 ~ 2026-05-09）

### 2026-04-22 · [shiji-kb] 原子行动概念诞生

Butler 进化框架（W0–W5）首次引入"原子行动"：每个动作是不可再分的最小操作，1 动作 = 1 commit，由 W5 反思流程持续追加。首批 18 种动作全部内嵌于单文件，以 A/B/C/D/H 组分类，尚未独立成文件。

宿主文件：`shiji-kb/skills/SKILL_W2_Butler原子行动目录.md`

首批动作（内嵌于单文件，无独立文件）：
`add-link`、`enrich-stub`、`add-quote`、`discover`、`housekeeping-scan` 等。

2026-04-22 ~ 2026-05-09 期间，shiji-kb、honglou、three-body 的原子行动均以单文件形式演进，每次迭代为原文件 modify，无独立基因文件产生。

### 2026-04-25 · [shiji-kb] WU 批量模式初版

W2 重构，引入批量执行模式，每轮目标从单页扩展为 batch_n 页。

### 2026-04-28 · [honglou] 首次跨项目移植

原子行动从 shiji-kb 移植至 honglou（`honglou/skills/SKILL_W2_Butler原子行动.md`），证明了单文件方案的跨项目可迁移性。

### 2026-05-08 · [ai-history] PN 引注体系 + WU 计费成熟

在 ai-history 中完成了两项关键演进：引入完整 WU 计费体系（create-page=100 WU，housekeeping-scan=60 WU），以及将 PN（段落编号）引注规范整合至动作定义。文件扩展至 485 行，动作分组清晰化。此版本是独立文件拆分的直接前驱。

---

## 第一代：ai-history/atomic/ 独立文件期（2026-05-10 ~ 05-12）

### 2026-05-10 · [ai-history] 原子动作首次拆分为独立文件（共 59 个）

重构里程碑：`skills/atomic/` 独立目录诞生，SKILL_W2 改为纯执行框架，不再内嵌动作定义。这是 gene/ 目录结构的直接前驱。首批拆出的动作以 HKP（内务整理）为主干，辅以 BLK/FIX/LNK/NEW/SCN 等基础前缀。值得注意的是，此阶段 HKP 承担了远超其名字的职责——链接管理、字段维护、质量审计、重构整理等后来独立为专属前缀的动作，彼时全都挂在 HKP 下。

- [BLK1-wiki-import.md](BLK1-wiki-import.md)（honglou）
- [BLK2-wikify-chapters.md](BLK2-wikify-chapters.md)（three-body）
- [BLK3-wikilink-pass.md](BLK3-wikilink-pass.md)（honglou）
- create-reference-page.md（ai-history）     → 升级重写为 [BLK8-reference-batch-create.md](BLK8-reference-batch-create.md)
- [FIX1-restore-lost-section.md](FIX1-restore-lost-section.md)（shiji-kb）
- [FIX2-restore-citation-body.md](FIX2-restore-citation-body.md)（shiji-kb）
- [FIX3-revert-expand-loss.md](FIX3-revert-expand-loss.md)（shiji-kb）
- [FIX4-fix-timeline-entry.md](FIX4-fix-timeline-entry.md)（shiji-kb）
- [FIX5-audit-repair-queue.md](FIX5-audit-repair-queue.md)（shiji-kb）
- HKP1-fix-links.md（shiji-kb）           → 后改名为 [LNK2-fix-links.md](LNK2-fix-links.md)
- [HKP2-enrich-stub.md](HKP2-enrich-stub.md)（shiji-kb）
- [HKP3-add-quote.md](HKP3-add-quote.md)（shiji-kb）
- HKP4-add-alias.md（shiji-kb）           → 后改名为 [LNK3-add-alias.md](LNK3-add-alias.md)
- HKP5-add-related.md（shiji-kb）         → 后改名为 [LNK8-add-related.md](LNK8-add-related.md)
- HKP6-quality-audit.md（shiji-kb）       → 后改名为 [QLT1-quality-audit.md](QLT1-quality-audit.md)
- [HKP7-add-section.md](HKP7-add-section.md)（three-body）
- HKP8-cross-link.md（shiji-kb）          → 后改名为 [LNK9-cross-link.md](LNK9-cross-link.md)
- HKP9-update-description.md（shiji-kb）  → 后改名为 [FLD1-update-description.md](FLD1-update-description.md)
- HKP10-housekeeping-scan.md（shiji-kb）  → 后改名为 [HKP62-housekeeping-scan.md](HKP62-housekeeping-scan.md)
- HKP11-reclassify.md（shiji-kb）         → 后改名为 [FLD2-reclassify.md](FLD2-reclassify.md)
- HKP12-add-tags.md（shiji-kb）           → 后改名为 [FLD3-add-tags.md](FLD3-add-tags.md)
- [HKP13-format-check.md](HKP13-format-check.md)（shiji-kb）
- [HKP14-pn-placement-fix.md](HKP14-pn-placement-fix.md)（shiji-kb）
- HKP15-deduplicate.md（shiji-kb）        → 后改名为 [RFT1-deduplicate.md](RFT1-deduplicate.md)
- HKP16-add-redirect.md（shiji-kb）       → 后改名为 [LNK10-add-redirect.md](LNK10-add-redirect.md)
- HKP17-coverage-scan.md（shiji-kb）      → 后改名为 [MEA1-coverage-statistics.md](MEA1-coverage-statistics.md)
- HKP18-stub-triage.md（shiji-kb）        → 后改名为 [QLT4-stub-triage.md](QLT4-stub-triage.md)
- HKP19-books-field.md（three-body）        → 后改名为 [FLD4-books-field.md](FLD4-books-field.md)
- [HKP20-list-update.md](HKP20-list-update.md)（shiji-kb）
- HKP21-restructure-sections.md（honglou） → 后改名为 [RFT2-restructure-sections.md](RFT2-restructure-sections.md)
- [HKP22-page-format-check.md](HKP22-page-format-check.md)（shiji-kb）
- [HKP23-place-map.md](HKP23-place-map.md)（shiji-kb）
- [HKP24-war-map.md](HKP24-war-map.md)（shiji-kb）
- HKP25-see-also.md（shiji-kb）           → 后改名为 [LNK11-see-also.md](LNK11-see-also.md)
- HKP26-scene-discover.md（three-body）     → 后并入 [SCN3-scene-scan.md](SCN3-scene-scan.md)
- [HKP27-publish.md](HKP27-publish.md)（shiji-kb）
- [IMG1-fetch-image.md](IMG1-fetch-image.md)（shiji-kb）
- [IMG2-gen-image-prompt.md](IMG2-gen-image-prompt.md)（shiji-kb）
- [IMG3-add-war-map.md](IMG3-add-war-map.md)（shiji-kb）
- [LNK1-stub.md](LNK1-stub.md)（shiji-kb）
- [LNK2-fix-links.md](LNK2-fix-links.md)（shiji-kb）
- [LNK3-add-alias.md](LNK3-add-alias.md)（shiji-kb）
- [MTD1-create-skill.md](MTD1-create-skill.md)（shiji-kb）
- [NEW1-create-page.md](NEW1-create-page.md)（shiji-kb）
- NEW2-enrich-page.md（shiji-kb）         → 后改名为 [RCH1-enrich-page.md](RCH1-enrich-page.md)
- NEW3-enrich-quality.md（shiji-kb）      → 后改名为 [RCH2-enrich-quality.md](RCH2-enrich-quality.md)
- [PRE1-build-sentence-index.md](PRE1-build-sentence-index.md)（shiji-kb）
- [QUO1-add-quote.md](QUO1-add-quote.md)（shiji-kb）
- [QUO2-add-pn-citations.md](QUO2-add-pn-citations.md)（shiji-kb）
- [QUO3-add-section.md](QUO3-add-section.md)（shiji-kb）
- [QUO4-enrich-original-quote.md](QUO4-enrich-original-quote.md)（honglou）
- [QUO5-poem-annotate.md](QUO5-poem-annotate.md)（honglou）
- [QUO6-pn-verify.md](QUO6-pn-verify.md)（shiji-kb）
- [SCN1-discover.md](SCN1-discover.md)（shiji-kb）
- [SCN2-chapter-scan.md](SCN2-chapter-scan.md)（shiji-kb）
- [SCN3-scene-scan.md](SCN3-scene-scan.md)（three-body）
- [SCN4-skill-discover.md](SCN4-skill-discover.md)（shiji-kb）
- [SCN5-person-coverage-scan.md](SCN5-person-coverage-scan.md)（shiji-kb）

### 2026-05-11 · [ai-history] 新增 6 个

持续迭代，补入语义 wikilink、质检清单、em-dash 修复等动作。

- [BLK4-semantic-wikilink-pass.md](BLK4-semantic-wikilink-pass.md)（shiji-kb）
- [CHK1-person-page-checklist.md](CHK1-person-page-checklist.md)（shiji-kb）
- [FIX6-fix-emdash.md](FIX6-fix-emdash.md)（ai-history）
- HKP28-wikilink-integrity.md（shiji-kb）  → 后改名为 [LNK12-wikilink-integrity.md](LNK12-wikilink-integrity.md)
- [PRE2-split-long-paragraph.md](PRE2-split-long-paragraph.md)（shiji-kb）
- [QUO7-pn-format-lint.md](QUO7-pn-format-lint.md)（three-body）

### 2026-05-12 · [ai-history] 多项目提炼大扩充，新增 115 个

这是第一代最重要的一次扩充：从 shiji-kb / honglou / three-body 三个项目提炼合并，AFF（机构关联）、CHK（质检清单）、QUO（引文标注）、PRE（预处理）、SCN（扫描发现）等前缀大幅扩充。这批动作首次引入了 REF 前缀（实体审查纠错，后改名为 CRR）和大量 HKP 编号（HKP29–58），后者在下一代重构中将被系统性地疏解到专属前缀下。总量达 115 个。

- [AFF1-person-affiliation-backfill.md](AFF1-person-affiliation-backfill.md)（shiji-kb）
- [AFF2-reference-affiliation-infer.md](AFF2-reference-affiliation-infer.md)（shiji-kb）
- [AFF3-affiliation-error-repair.md](AFF3-affiliation-error-repair.md)（shiji-kb）
- [AFF4-org-semantic-query-inject.md](AFF4-org-semantic-query-inject.md)（shiji-kb）
- [BLK5-batch-from-datasource.md](BLK5-batch-from-datasource.md)（shiji-kb）
- [BLK6-external-link-migrate.md](BLK6-external-link-migrate.md)（shiji-kb）
- [BLK7-ext-person-import.md](BLK7-ext-person-import.md)（honglou）
- [BLK8-reference-batch-create.md](BLK8-reference-batch-create.md)（shiji-kb）
- [BLK9-book-paper-tag-classify.md](BLK9-book-paper-tag-classify.md)（shiji-kb）
- [BLK10-bulk-person-init.md](BLK10-bulk-person-init.md)（shiji-kb）
- [CHK2-reference-page-checklist.md](CHK2-reference-page-checklist.md)（shiji-kb）
- [FIX6-cot-text-repair.md](FIX6-cot-text-repair.md)（shiji-kb）
- [FIX8-type-field-audit.md](FIX8-type-field-audit.md)（shiji-kb）
- [FIX9-quote-attribution-audit.md](FIX9-quote-attribution-audit.md)（shiji-kb）
- [FIX10-pn-format-repair.md](FIX10-pn-format-repair.md)（shiji-kb）
- [FIX11-compound-wikilink-merge.md](FIX11-compound-wikilink-merge.md)（shiji-kb）
- [FIX12-backfill-revision-history.md](FIX12-backfill-revision-history.md)（shiji-kb）
- [FIX13-office-table-duplicate-scan.md](FIX13-office-table-duplicate-scan.md)（shiji-kb）
- [FIX14-bibtex-wikilink-repair.md](FIX14-bibtex-wikilink-repair.md)（shiji-kb）
- [FIX15-frontmatter-wikilink-repair.md](FIX15-frontmatter-wikilink-repair.md)（shiji-kb）
- [FIX16-wikilink-false-positive-purge.md](FIX16-wikilink-false-positive-purge.md)（shiji-kb）
- [FIX17-citation-type-audit.md](FIX17-citation-type-audit.md)（shiji-kb）
- HKP29-segment-paragraphs.md（shiji-kb）    → 后改名为 [RFT3-segment-paragraphs.md](RFT3-segment-paragraphs.md)
- HKP30-chapter-cross-link.md（shiji-kb）    → 后改名为 [RFT4-chapter-cross-link.md](RFT4-chapter-cross-link.md)
- [HKP31-fix-dash-density.md](HKP31-fix-dash-density.md)（shiji-kb）
- HKP32-single-char-disambig.md（shiji-kb）  → 后改名为 [FLD5-single-char-disambig.md](FLD5-single-char-disambig.md)
- [HKP33-queue-cleanup.md](HKP33-queue-cleanup.md)（shiji-kb）
- [HKP34-high-citation-enrich.md](HKP34-high-citation-enrich.md)（three-body）
- [HKP35-orphan-pn-merge.md](HKP35-orphan-pn-merge.md)（shiji-kb）
- HKP36-wikilink-bonding.md（shiji-kb）      → 后改名为 [LNK13-wikilink-bonding.md](LNK13-wikilink-bonding.md)
- HKP37-union-audit.md（shiji-kb）           → 后改名为 [LNK14-union-audit.md](LNK14-union-audit.md)
- [HKP38-soft-delete.md](HKP38-soft-delete.md)（shiji-kb）
- [HKP39-butler-task-diversity.md](HKP39-butler-task-diversity.md)（shiji-kb）
- [HKP40-batch-fix-3phase.md](HKP40-batch-fix-3phase.md)（shiji-kb）
- [HKP41-deferred-items-tracking.md](HKP41-deferred-items-tracking.md)（shiji-kb）
- HKP42-size-loss-detection.md（shiji-kb）   → 后改名为 [QLT6-size-loss-detection.md](QLT6-size-loss-detection.md)
- HKP43-character-relation-standardize.md（three-body） → 后改名为 [FLD6-character-relation-standardize.md](FLD6-character-relation-standardize.md)
- [HKP44-multi-instance-lock.md](HKP44-multi-instance-lock.md)（shiji-kb）
- [HKP45-stale-lock-cleanup.md](HKP45-stale-lock-cleanup.md)（shiji-kb）
- HKP46-alias-namespace-dedup.md（shiji-kb） → 后改名为 [LNK15-alias-namespace-dedup.md](LNK15-alias-namespace-dedup.md)
- [HKP47-frontmatter-validation.md](HKP47-frontmatter-validation.md)（shiji-kb）
- [HKP48-evaluation-dedup-cache.md](HKP48-evaluation-dedup-cache.md)（shiji-kb）
- HKP49-list-page-gap.md（shiji-kb）         → 后改名为 [QLT7-list-page-gap.md](QLT7-list-page-gap.md)
- HKP50-cross-project-skill-port.md（shiji-kb） → 后改名为 [LNK16-cross-project-skill-port.md](LNK16-cross-project-skill-port.md)
- HKP51-inline-disambig-note.md（shiji-kb）  → 后改名为 [LNK17-inline-disambig-note.md](LNK17-inline-disambig-note.md)
- HKP52-domain-field-backfill.md（shiji-kb） → 后改名为 [FLD7-domain-field-backfill.md](FLD7-domain-field-backfill.md)
- HKP53-type-system-reclassify.md（shiji-kb） → 后改名为 [ONT4-type-system-reclassify.md](ONT4-type-system-reclassify.md)
- HKP54-office-table-name-audit.md（shiji-kb） → 后改名为 [FLD8-office-table-name-audit.md](FLD8-office-table-name-audit.md)
- HKP55-concept-taxonomy-decompose.md（ai-history） → 后改名为 [RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)
- HKP56-knowledge-k-metric.md（ai-history）    → 后改名为 [MEA4-knowledge-k-metric.md](MEA4-knowledge-k-metric.md)
- HKP57-year-page-dedup.md（ai-history）       → 后改名为 [RFT7-year-page-dedup.md](RFT7-year-page-dedup.md)
- HKP58-group-by-query-refactor.md（ai-history） → 后改名为 RFT8-group-by-query-refactor（→ 2026-05-25 再改为 [QRY1-group-by-query-refactor](QRY1-group-by-query-refactor.md)）
- [IMG2-fetch-book-cover.md](IMG2-fetch-book-cover.md)（shiji-kb）
- [IMG4-design-svg.md](IMG4-design-svg.md)（shiji-kb）
- [IMG5-fetch-book-cover.md](IMG5-fetch-book-cover.md)（ai-history）
- [IMG6-extract-corpus-portrait.md](IMG6-extract-corpus-portrait.md)（shiji-kb）
- [IMG7-batch-fetch-portrait.md](IMG7-batch-fetch-portrait.md)（ai-history）
- [LNK4-disambig-link-fix.md](LNK4-disambig-link-fix.md)（shiji-kb）
- [LNK5-high-freq-redirect.md](LNK5-high-freq-redirect.md)（shiji-kb）
- [LNK6-corpus-volume-wikify.md](LNK6-corpus-volume-wikify.md)（shiji-kb）
- [LNK7-book-title-wikilink.md](LNK7-book-title-wikilink.md)（shiji-kb）
- [MTD3-page-schema-template.md](MTD3-page-schema-template.md)（shiji-kb）
- NEW4-add-explanation.md（ai-history）         → 后改名为 [RCH3-add-explanation.md](RCH3-add-explanation.md)
- [NEW5-poem-batch-create.md](NEW5-poem-batch-create.md)（shiji-kb）
- NEW6-multi-perspective.md（honglou）       → 后改名为 [RCH4-multi-perspective.md](RCH4-multi-perspective.md)
- NEW7-thematic-synthesis.md（three-body）      → 后改名为 [RCH5-thematic-synthesis.md](RCH5-thematic-synthesis.md)
- [NEW8-quote-page.md](NEW8-quote-page.md)（three-body）
- [NEW9-era-page.md](NEW9-era-page.md)（three-body）
- [NEW10-entity-ontology-build.md](NEW10-entity-ontology-build.md)（shiji-kb）
- [NEW11-person-group-overview.md](NEW11-person-group-overview.md)（shiji-kb）
- [NEW12-character-taxonomy.md](NEW12-character-taxonomy.md)（three-body）
- [NEW13-fictional-tech-page.md](NEW13-fictional-tech-page.md)（three-body）
- [NEW14-category-index-build.md](NEW14-category-index-build.md)（shiji-kb）
- [NEW15-dream-round-proposal.md](NEW15-dream-round-proposal.md)（shiji-kb）
- [NEW16-office-page-build.md](NEW16-office-page-build.md)（shiji-kb）
- [NEW17-ruler-list-page.md](NEW17-ruler-list-page.md)（shiji-kb）
- [NEW18-year-page.md](NEW18-year-page.md)（shiji-kb）
- [NEW19-homonym-disambig.md](NEW19-homonym-disambig.md)（shiji-kb）
- [NEW20-idiom-page.md](NEW20-idiom-page.md)（shiji-kb）
- [NEW21-reign-era-page.md](NEW21-reign-era-page.md)（shiji-kb）
- [NEW22-historical-quote-page.md](NEW22-historical-quote-page.md)（shiji-kb）
- NEW23-reference-page-enrich.md（shiji-kb）  → 后改名为 [RCH6-reference-page-enrich.md](RCH6-reference-page-enrich.md)
- [NEW24-organization-page-build.md](NEW24-organization-page-build.md)（shiji-kb）
- [NEW25-concept-page-build.md](NEW25-concept-page-build.md)（shiji-kb）
- [NEW26-year-page-build.md](NEW26-year-page-build.md)（shiji-kb）
- [NEW27-timeline-page-build.md](NEW27-timeline-page-build.md)（shiji-kb）
- [NEW28-country-page-build.md](NEW28-country-page-build.md)（shiji-kb）
- NEW29-reading-guide-build.md（shiji-kb）    → 后改名为 [RCH7-reading-guide-build.md](RCH7-reading-guide-build.md)
- [NEW30-field-batch-populate.md](NEW30-field-batch-populate.md)   ⚠ ai-history 当日创建，2026-05-14 才迁入 memex
- [NEW31-science-reality-bridge.md](NEW31-science-reality-bridge.md) ⚠ 同上
- [NEW32-social-fabric-synthesis.md](NEW32-social-fabric-synthesis.md) ⚠ 同上
- [NEW33-regime-page-build.md](NEW33-regime-page-build.md)      ⚠ 同上
- [NEW34-static-category-build.md](NEW34-static-category-build.md)  ⚠ 同上
- [NEW35-fictional-chronology-build.md](NEW35-fictional-chronology-build.md) ⚠ ai-history 当日创建，2026-05-16 才迁入 memex
- PRE2-entity-annotation-pipeline.md（shiji-kb） → 后改名为 [PRE11-entity-annotation-pipeline.md](PRE11-entity-annotation-pipeline.md)
- [PRE3-entity-count-aggregate.md](PRE3-entity-count-aggregate.md)（shiji-kb）
- [PRE4-temporal-anchor.md](PRE4-temporal-anchor.md)（shiji-kb）
- [PRE5-schema-migrate.md](PRE5-schema-migrate.md)（shiji-kb）
- [PRE6-corpus-linebreak-repair.md](PRE6-corpus-linebreak-repair.md)（memex）
- [PRE7-chapter-pn-assign.md](PRE7-chapter-pn-assign.md)（memex）
- [QUO8-citation-relevance-audit.md](QUO8-citation-relevance-audit.md)（shiji-kb）
- [QUO9-empty-bracket-repair.md](QUO9-empty-bracket-repair.md)（shiji-kb）
- [QUO10-cross-chapter-pn-verify.md](QUO10-cross-chapter-pn-verify.md)（shiji-kb）
- [QUO11-poem-prophecy.md](QUO11-poem-prophecy.md)（honglou）
- [QUO12-poly-genres-annotate.md](QUO12-poly-genres-annotate.md)（honglou）
- [QUO13-gloss-citation.md](QUO13-gloss-citation.md)（shiji-kb）
- [QUO14-textual-criticism.md](QUO14-textual-criticism.md)（three-body）
- [QUO15-poet-signature.md](QUO15-poet-signature.md)（honglou）
- [QUO16-cross-volume-pn-arc.md](QUO16-cross-volume-pn-arc.md)（shiji-kb）
- [QUO17-full-prose-citation.md](QUO17-full-prose-citation.md)（shiji-kb）
- REF1-chapter-entity-reflection.md（shiji-kb）  → 后改名为 [CRR1-chapter-entity-reflection.md](CRR1-chapter-entity-reflection.md)
- REF2-cross-type-entity-migration.md（shiji-kb） → 后改名为 [CRR2-cross-type-entity-migration.md](CRR2-cross-type-entity-migration.md)
- REF3-entity-boundary-repair.md（shiji-kb）     → 后改名为 [CRR3-entity-boundary-repair.md](CRR3-entity-boundary-repair.md)
- REF4-type-internal-multround-reflection.md（shiji-kb） → 后改名为 [CRR4-type-internal-multround-reflection.md](CRR4-type-internal-multround-reflection.md)
- [SCN6-source-quality-gate.md](SCN6-source-quality-gate.md)（shiji-kb）
- [SCN7-wanted-pages-scan.md](SCN7-wanted-pages-scan.md)（shiji-kb）
- [SCN8-thematic-catalog.md](SCN8-thematic-catalog.md)（three-body）
- [SCN9-external-wiki-gap.md](SCN9-external-wiki-gap.md)（three-body）
- [SCN10-category-exhaustive-discover.md](SCN10-category-exhaustive-discover.md)（shiji-kb）
- [SCN11-corpus-coverage-quantify.md](SCN11-corpus-coverage-quantify.md)（shiji-kb）
- [SCN12-volume-scan-discover.md](SCN12-volume-scan-discover.md)（shiji-kb）
- [SCN13-theme-batch-discover.md](SCN13-theme-batch-discover.md)（shiji-kb）
- [SCN14-premium-quality-matrix.md](SCN14-premium-quality-matrix.md)（shiji-kb）
- SCN15-pn-accuracy-audit.md（shiji-kb）  → 后改名为 [QUO24-pn-accuracy-audit.md](QUO24-pn-accuracy-audit.md)

---

## 第二代：memex/atomic/ 迁入与扩建期（2026-05-12 ~ 05-17）

### 2026-05-12 · [memex] 全量迁入（两批，共 185 个）

两批 commit 将 ai-history 截至当日的全部 atomic/ 内容迁入 memex，同时迁入 `scripts/atomic/` 工具脚本和 `local/` 覆盖文件（项目级差异化表达机制自此确立）。文件列表即第一代 2026-05-10~05-12 全部文件。

### 2026-05-14 · [memex] 全面重构，frontmatter 统一，新增前缀组，新增 144 个

这是迄今最大规模的结构性重构，一天之内完成两件事：其一，将 ai-history 原 HKP/NEW/REF 下职能独立的 42 个动作正式改名为各自专属前缀（FLD/LNK/QLT/RCH/RFT/CRR/PRE），旧名文件同时删除（详见本文末尾"改名记录汇总"）；其二，全面扩充前缀体系，新增 APP（应用构造）、COR（语料校勘）、CRR（实体审查纠错）、EVT（事件提取）、KLG（知识库管驭）、LNT（格式检查）、MEA（度量统计）、NER（实体消歧）、ONT（本体构造）、PRJ（项目管理）、RFT（重构整理）、RSN（逻辑推理）、REL（关系构建）、SAF（安全）、STC（结构分析）等。frontmatter 统一（name/scope/sources/wu 字段规范化），前缀体系从此成形。

**改名落地（42 个，旧名见改名记录汇总）：**

- [CRR1-chapter-entity-reflection.md](CRR1-chapter-entity-reflection.md)（shiji-kb）      （原 REF1）
- [CRR2-cross-type-entity-migration.md](CRR2-cross-type-entity-migration.md)（shiji-kb）    （原 REF2）
- [CRR3-entity-boundary-repair.md](CRR3-entity-boundary-repair.md)（shiji-kb）         （原 REF3）
- [CRR4-type-internal-multround-reflection.md](CRR4-type-internal-multround-reflection.md)（shiji-kb） （原 REF4）
- [FLD1-update-description.md](FLD1-update-description.md)（shiji-kb）             （原 HKP9）
- [FLD2-reclassify.md](FLD2-reclassify.md)（shiji-kb）                      （原 HKP11）
- [FLD3-add-tags.md](FLD3-add-tags.md)（shiji-kb）                        （原 HKP12）
- [FLD4-books-field.md](FLD4-books-field.md)（three-body）                     （原 HKP19）
- [FLD5-single-char-disambig.md](FLD5-single-char-disambig.md)（shiji-kb）            （原 HKP32）
- [FLD6-character-relation-standardize.md](FLD6-character-relation-standardize.md)（three-body）  （原 HKP43）
- [FLD7-domain-field-backfill.md](FLD7-domain-field-backfill.md)（shiji-kb）           （原 HKP52）
- [FLD8-office-table-name-audit.md](FLD8-office-table-name-audit.md)（shiji-kb）         （原 HKP54）
- [LNK8-add-related.md](LNK8-add-related.md)（shiji-kb）                    （原 HKP5）
- [LNK9-cross-link.md](LNK9-cross-link.md)（shiji-kb）                     （原 HKP8）
- [LNK10-add-redirect.md](LNK10-add-redirect.md)（shiji-kb）                  （原 HKP16）
- [LNK11-see-also.md](LNK11-see-also.md)（shiji-kb）                      （原 HKP25）
- [LNK12-wikilink-integrity.md](LNK12-wikilink-integrity.md)（shiji-kb）            （原 HKP28）
- [LNK13-wikilink-bonding.md](LNK13-wikilink-bonding.md)（shiji-kb）              （原 HKP36）
- [LNK14-union-audit.md](LNK14-union-audit.md)（shiji-kb）                   （原 HKP37）
- [LNK15-alias-namespace-dedup.md](LNK15-alias-namespace-dedup.md)（shiji-kb）         （原 HKP46）
- [LNK16-cross-project-skill-port.md](LNK16-cross-project-skill-port.md)（shiji-kb）      （原 HKP50）
- [LNK17-inline-disambig-note.md](LNK17-inline-disambig-note.md)（shiji-kb）          （原 HKP51）
- [MEA1-coverage-statistics.md](MEA1-coverage-statistics.md)（shiji-kb）            （原 HKP17）
- [PRE11-entity-annotation-pipeline.md](PRE11-entity-annotation-pipeline.md)（shiji-kb）    （原 PRE2-entity-annotation-pipeline）
- [QLT1-quality-audit.md](QLT1-quality-audit.md)（shiji-kb）                  （原 HKP6）
- [QLT4-stub-triage.md](QLT4-stub-triage.md)（shiji-kb）                    （原 HKP18）
- [QLT6-size-loss-detection.md](QLT6-size-loss-detection.md)（shiji-kb）            （原 HKP42）
- [QLT7-list-page-gap.md](QLT7-list-page-gap.md)（shiji-kb）                  （原 HKP49）
- [RCH1-enrich-page.md](RCH1-enrich-page.md)（shiji-kb）                    （原 NEW2）
- [RCH2-enrich-quality.md](RCH2-enrich-quality.md)（shiji-kb）                 （原 NEW3）
- [RCH3-add-explanation.md](RCH3-add-explanation.md)（ai-history）                （原 NEW4）
- [RCH4-multi-perspective.md](RCH4-multi-perspective.md)（honglou）              （原 NEW6）
- [RCH5-thematic-synthesis.md](RCH5-thematic-synthesis.md)（three-body）             （原 NEW7）
- [RCH6-reference-page-enrich.md](RCH6-reference-page-enrich.md)（shiji-kb）          （原 NEW23）
- [RCH7-reading-guide-build.md](RCH7-reading-guide-build.md)（shiji-kb）            （原 NEW29）
- [RFT1-deduplicate.md](RFT1-deduplicate.md)（shiji-kb）                    （原 HKP15）
- [RFT2-restructure-sections.md](RFT2-restructure-sections.md)（honglou）           （原 HKP21）
- [RFT3-segment-paragraphs.md](RFT3-segment-paragraphs.md)（shiji-kb）             （原 HKP29）
- [RFT4-chapter-cross-link.md](RFT4-chapter-cross-link.md)（shiji-kb）             （原 HKP30）
- [ONT4-type-system-reclassify.md](ONT4-type-system-reclassify.md)（shiji-kb）         （原 HKP53）
- [RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)（ai-history）     （原 HKP55）
- [RFT7-year-page-dedup.md](RFT7-year-page-dedup.md)（ai-history）                （原 HKP57）
- ~~RFT8-group-by-query-refactor.md~~（→ 2026-05-25 改为 [QRY1-group-by-query-refactor](QRY1-group-by-query-refactor.md)）（ai-history）        （原 HKP58）

**全新引入（101 个）：**

- [APP1-syntax-highlight-render.md](APP1-syntax-highlight-render.md)（shiji-kb）
- [APP2-kb-gamify.md](APP2-kb-gamify.md)（shiji-kb）
- [APP3-personalized-reader.md](APP3-personalized-reader.md)（shiji-kb）
- [APP4-semantic-explorer.md](APP4-semantic-explorer.md)（shiji-kb）
- [CHK3-content-boundary-audit.md](CHK3-content-boundary-audit.md)（shiji-kb）
- [CHK4-exhaustive-coverage-verify.md](CHK4-exhaustive-coverage-verify.md)（shiji-kb）
- [COR1-text-integrity-lint.md](COR1-text-integrity-lint.md)（shiji-kb）
- [COR2-multi-version-collation.md](COR2-multi-version-collation.md)（shiji-kb）
- [COR3-table-collation.md](COR3-table-collation.md)（shiji-kb）
- [COR4-phonetic-annotate.md](COR4-phonetic-annotate.md)（shiji-kb）
- [COR5-orthography-convert.md](COR5-orthography-convert.md)（shiji-kb）
- [COR6-punctuation-collation.md](COR6-punctuation-collation.md)（shiji-kb）
- [COR7-classical-translate.md](COR7-classical-translate.md)（shiji-kb）
- [COR8-annotation-symbol-lint.md](COR8-annotation-symbol-lint.md)（shiji-kb）
- [CRR5-entity-taxonomy-audit.md](CRR5-entity-taxonomy-audit.md)（shiji-kb）
- [EVT1-event-extract.md](EVT1-event-extract.md)（shiji-kb）
- [EVT2-table-event-process.md](EVT2-table-event-process.md)（shiji-kb）
- [EVT3-event-date-review.md](EVT3-event-date-review.md)（shiji-kb）
- [EVT4-verb-predicate-extract.md](EVT4-verb-predicate-extract.md)（shiji-kb）
- [FIX18-citation-content-audit.md](FIX18-citation-content-audit.md)（shiji-kb）
- [EVV8-type-evolution.md](EVV8-type-evolution.md)（three-body）
- [FIX20-systematic-fix-loop.md](FIX20-systematic-fix-loop.md)（shiji-kb）
- [FIX21-formula-qa.md](FIX21-formula-qa.md)（shiji-kb）
- [FIX22-git-lost-found-extract.md](FIX22-git-lost-found-extract.md)（shiji-kb）
- [HKP49-cleanup-orphan-files.md](HKP49-cleanup-orphan-files.md)（shiji-kb）
- [HKP61-homepage-featured-curation.md](HKP61-homepage-featured-curation.md)（shiji-kb）
- [IMG8-batch-image-quality.md](IMG8-batch-image-quality.md)（shiji-kb）
- [IMG9-historical-map.md](IMG9-historical-map.md)（shiji-kb）
- [KLG1-granularity-standardize.md](KLG1-granularity-standardize.md)（shiji-kb）
- [KLG2-coverage-gap-analysis.md](KLG2-coverage-gap-analysis.md)（shiji-kb）
- [KLG3-token-cost-optimize.md](KLG3-token-cost-optimize.md)（shiji-kb）
- [KLG4-accuracy-evaluate.md](KLG4-accuracy-evaluate.md)（shiji-kb）
- [KLG5-table-reflective-extract.md](KLG5-table-reflective-extract.md)（shiji-kb）
- [KLG6-confidence-calibrate.md](KLG6-confidence-calibrate.md)（shiji-kb）
- [KLG7-content-gap-analysis.md](KLG7-content-gap-analysis.md)（three-body）
- [LNK18-create-missing-redirects.md](LNK18-create-missing-redirects.md)（shiji-kb）
- [LNT1-paragraph-format-lint.md](LNT1-paragraph-format-lint.md)（shiji-kb）
- [LNT2-punctuation-format-lint.md](LNT2-punctuation-format-lint.md)（shiji-kb）
- [LNT3-frontmatter-integrity.md](LNT3-frontmatter-integrity.md)（shiji-kb）
- [LNT4-html-quality-lint.md](LNT4-html-quality-lint.md)（shiji-kb）
- [LNT5-table-format-lint.md](LNT5-table-format-lint.md)（shiji-kb）
- [MEA2-pn-coverage-mapping.md](MEA2-pn-coverage-mapping.md)（three-body）
- [MTD4-practice-distill.md](MTD4-practice-distill.md)（shiji-kb）
- [NER1-person-disambig.md](NER1-person-disambig.md)（shiji-kb）
- [NER2-render-publish.md](NER2-render-publish.md)（shiji-kb）
- [NER3-time-entity-disambig.md](NER3-time-entity-disambig.md)（shiji-kb）
- [NER4-place-classify.md](NER4-place-classify.md)（shiji-kb）
- [NER5-official-classify.md](NER5-official-classify.md)（shiji-kb）
- [NER6-person-classify.md](NER6-person-classify.md)（shiji-kb）
- [NER7-state-classify.md](NER7-state-classify.md)（shiji-kb）
- [NEW30-field-batch-populate.md](NEW30-field-batch-populate.md)（three-body）   （ai-history 2026-05-12 创建，此日补充迁入 memex）
- [NEW31-science-reality-bridge.md](NEW31-science-reality-bridge.md)（three-body） （同上）
- [NEW32-social-fabric-synthesis.md](NEW32-social-fabric-synthesis.md)（three-body） （同上）
- [NEW33-regime-page-build.md](NEW33-regime-page-build.md)（shiji-kb）      （同上）
- [NEW34-static-category-build.md](NEW34-static-category-build.md)（three-body）  （同上）
- [ONT1-entity-to-class.md](ONT1-entity-to-class.md)（shiji-kb）
- [ONT2-bottom-up-taxonomy.md](ONT2-bottom-up-taxonomy.md)（shiji-kb）
- [PRE8-chapter-semantic-sectioning.md](PRE8-chapter-semantic-sectioning.md)（shiji-kb）
- [PRE9-corpus-ocr-qa.md](PRE9-corpus-ocr-qa.md)（memex）
- [PRE10-dialogue-visual-format.md](PRE10-dialogue-visual-format.md)（three-body）
- [PRJ1-issue-track.md](PRJ1-issue-track.md)（shiji-kb）
- [PRJ2-git-version-control.md](PRJ2-git-version-control.md)（shiji-kb）
- [PRJ3-changelog-maintain.md](PRJ3-changelog-maintain.md)（shiji-kb）
- [PRJ4-file-org-standardize.md](PRJ4-file-org-standardize.md)（shiji-kb）
- [PRJ5-skill-engineering.md](PRJ5-skill-engineering.md)（shiji-kb）
- [PRJ6-cost-time-track.md](PRJ6-cost-time-track.md)（shiji-kb）
- [QLT9-editorial-quality-gate.md](QLT9-editorial-quality-gate.md)（shiji-kb）
- [QLT10-quality-assessment-7d.md](QLT10-quality-assessment-7d.md)（three-body）
- [QLT11-editorial-fluff-detection.md](QLT11-editorial-fluff-detection.md)（three-body）
- [QUO18-foreshadowing-track.md](QUO18-foreshadowing-track.md)（three-body）
- [QUO19-genre-deep-annotation.md](QUO19-genre-deep-annotation.md)（three-body）
- [QUO20-entity-citation-search.md](QUO20-entity-citation-search.md)（shiji-kb）
- [RCH8-chapter-overview.md](RCH8-chapter-overview.md)（shiji-kb）
- [REL1-event-relation-discover.md](REL1-event-relation-discover.md)（shiji-kb）
- [REL2-entity-relation-build.md](REL2-entity-relation-build.md)（shiji-kb）
- [REL3-person-relation-build.md](REL3-person-relation-build.md)（shiji-kb）
- [REL4-spo-triple-extract.md](REL4-spo-triple-extract.md)（shiji-kb）
- [REL5-war-event-identify.md](REL5-war-event-identify.md)（shiji-kb）
- [RFT9-narrative-restructure.md](RFT9-narrative-restructure.md)（shiji-kb）
- [RFT10-dedup-wiki-pages.md](RFT10-dedup-wiki-pages.md)（shiji-kb）
- [RHT1-idiom-annotation.md](RHT1-idiom-annotation.md)（shiji-kb）
- [RSN1-birth-death-infer.md](RSN1-birth-death-infer.md)（shiji-kb）
- [RSN2-surname-reason.md](RSN2-surname-reason.md)（shiji-kb）
- [RSN3-contradiction-detect.md](RSN3-contradiction-detect.md)（shiji-kb）
- [RSN4-source-trace.md](RSN4-source-trace.md)（shiji-kb）
- [RSN5-fact-credibility.md](RSN5-fact-credibility.md)（shiji-kb）
- [RUL1-annotation-error-to-rule.md](RUL1-annotation-error-to-rule.md)（shiji-kb）
- [SAF1-project-safety-settings.md](SAF1-project-safety-settings.md)（shiji-kb）
- [SCN16-cross-project-diff.md](SCN16-cross-project-diff.md)（honglou）
- [SCN17-broken-link-domain-filter.md](SCN17-broken-link-domain-filter.md)（shiji-kb）
- [SCN18-hidden-gem-discovery.md](SCN18-hidden-gem-discovery.md)（three-body）
- [SCN19-zero-revision-discovery.md](SCN19-zero-revision-discovery.md)（shiji-kb）
- [SCN20-chapter-scan-progress.md](SCN20-chapter-scan-progress.md)（three-body）
- [STC1-verse-block-detect.md](STC1-verse-block-detect.md)（shiji-kb）
- [STC2-commentary-align.md](STC2-commentary-align.md)（shiji-kb）
- [STC3-discourse-relation.md](STC3-discourse-relation.md)（shiji-kb）
- [STC4-pos-tag.md](STC4-pos-tag.md)（shiji-kb）
- [STC5-text-metrics.md](STC5-text-metrics.md)（shiji-kb）
- [STC6-table-semantic-analyze.md](STC6-table-semantic-analyze.md)（shiji-kb）
- [STC7-domain-glossary.md](STC7-domain-glossary.md)（shiji-kb）
- [STC8-anaphora-resolve.md](STC8-anaphora-resolve.md)（shiji-kb）

### 2026-05-15 · [memex] ADM 三段式 + epub 流水线，新增 7 个

RFC 评审/实施/review 三段式 ADM 前缀正式建立，同时补入 ai-history epub 导入流水线专用的三个 PRE 动作。

- [ADM1-rfc-evaluate.md](ADM1-rfc-evaluate.md)（memex）
- [ADM2-rfc-implement.md](ADM2-rfc-implement.md)（memex）
- [ADM3-rfc-review.md](ADM3-rfc-review.md)（memex）
- [LNT6-lint-list-spacing.md](LNT6-lint-list-spacing.md)（aima）
- [PRE12-normalize-pandoc-spans.md](PRE12-normalize-pandoc-spans.md)（aima）
- [PRE13-normalize-fig-blocks.md](PRE13-normalize-fig-blocks.md)（aima）
- [PRE14-normalize-table-blocks.md](PRE14-normalize-table-blocks.md)（aima）

### 2026-05-16 · [memex] 跨项目泛化，古籍专项扩充，新增 9 个

将 three-body 绑定的动作泛化为通用，补入古籍格式检查（LNT8）、脚注管理（LNT10）、成语发现（SCN21）等 shiji-kb 专项动作，RFC 体系在 memex 内正式确立。

- [FIX23-bracket-removal-repair.md](FIX23-bracket-removal-repair.md)（honglou）
- [FIX25-section-position-repair.md](FIX25-section-position-repair.md)（shiji-kb）
- [LNT7-quote-break-repair.md](LNT7-quote-break-repair.md)（honglou）
- [LNT8-classical-format-lint.md](LNT8-classical-format-lint.md)（shiji-kb）
- [LNT9-partial-wikilink-lint.md](LNT9-partial-wikilink-lint.md)（ai-history）
- [LNT10-footnote-position-lint.md](LNT10-footnote-position-lint.md)（shiji-kb）
- [NEW35-fictional-chronology-build.md](NEW35-fictional-chronology-build.md)（three-body）
- [SCN21-idiom-discover.md](SCN21-idiom-discover.md)（shiji-kb）
- [SCN22-entity-scan-pipeline.md](SCN22-entity-scan-pipeline.md)（honglou）

### 2026-05-17 · [memex] 收官扩充（更名前），新增 9 个

更名前最后一批新增，补入脚注完整性验证、非拉丁 OCR 核验、PN 缺口分析、图片 QA、全文索引构建等。至此 atomic/ 总量达 306 个。

- [LNT11-footnote-completeness.md](LNT11-footnote-completeness.md)（ai-history）
- [LNT12-non-latin-ocr.md](LNT12-non-latin-ocr.md)（ai-history）
- [MEA3-pn-gap-priority.md](MEA3-pn-gap-priority.md)（three-body）
- [PRE15-image-qa.md](PRE15-image-qa.md)（ai-history）
- [PRE16-image-table-transcription.md](PRE16-image-table-transcription.md)（ai-history）
- [PRJ7-build-dist.md](PRJ7-build-dist.md)（memex）
- [PRJ8-law-update.md](PRJ8-law-update.md)（aima）
- [SCN23-entity-type-survey.md](SCN23-entity-type-survey.md)（shiji-kb）
- [SRH1-build-fts-index.md](SRH1-build-fts-index.md)（shiji-kb）

---

## 第三代：memex/gene/ 更名期（2026-05-17 至今）

### 2026-05-17 · [memex] `atomic` → `gene` 更名（RFC-0013），同日新增 4 个

RFC-0013 实施：`skills/atomic/` 全量更名为 `skills/gene/`（306 个文件，git rename R100），`scripts/atomic/` 同步更名为 `scripts/gene/`，全库 61 个文件 / 223 处"原子动作"替换为"基因"。**gene/ 目录正式命名。**

更名当日新增 4 个文件（其余改名后的文件均已于 2026-05-14 落地）：

- [HKP62-housekeeping-scan.md](HKP62-housekeeping-scan.md)（shiji-kb）   （原 HKP10）
- [MEA4-knowledge-k-metric.md](MEA4-knowledge-k-metric.md)（ai-history）   （原 HKP56）
- [SCN24-coverage-scan.md](SCN24-coverage-scan.md)（three-body）
- [SCN25-scene-discover.md](SCN25-scene-discover.md)（three-body）

### 2026-05-18 · [memex] butler 通用化 + 新增 2 个

butler skill 通用化重构，PN 括号支持多语言。新增 PDF 处理专用的两个 PRE 动作。

- [PRE17-pdf-dual-extract.md](PRE17-pdf-dual-extract.md)（ai-history）
- [PRE18-heading-structure-rebuild.md](PRE18-heading-structure-rebuild.md)（ai-history）

### 2026-05-18 · [memex] 质检/引文/语料专项扩充，新增 8 个；README 分组节；tags 字段全量注入

**新增基因（8 个）：**

- [CHK5-wiki-page-compliance.md](CHK5-wiki-page-compliance.md)（memex）               （RFC-aima-0054 落地，文档规范合规检查）
- [COR9-offline-citation-integrity.md](COR9-offline-citation-integrity.md)（shiji-kb） （离线引文真实性检测，blockquote 幻觉引文扫描）
- [LNT13-annotation-symbol-cleanup.md](LNT13-annotation-symbol-cleanup.md)（shiji-kb） （KG 泄漏标注符号清理）
- [QLT12-random-sample-diagnosis.md](QLT12-random-sample-diagnosis.md)（shiji-kb）   （随机抽样诊断，只写队列不修复）
- [QUO21-pn-sentence-alignment-check.md](QUO21-pn-sentence-alignment-check.md)（shiji-kb） （PN 块句子对齐检测）
- [QUO22-assertion-pn-density-fix.md](QUO22-assertion-pn-density-fix.md)（shiji-kb）  （断言 PN 密度修复）
- [RCH9-historical-evaluation-section.md](RCH9-historical-evaluation-section.md)（shiji-kb） （历代评价四段式节）
- [SCN26-entity-insight-generate.md](SCN26-entity-insight-generate.md)（shiji-kb）   （实体关联洞察生成，写入 insight_queue）

**结构性变更：**

- README：新增**前缀功能分组**节（7 组，覆盖全部 34 个前缀：A内容建设、B引文与语料、C知识抽取、D质量保证、E链接与导航、F元数据与度量、G系统工程）（memex）
- README：动作索引补录上述 8 个新基因及 [PRJ8-law-update](PRJ8-law-update.md)（CHANGELOG 已录，README 漏收）（aima）
- README：总数更新至 **316**（general: 209，classical-chinese: 70，literary-fiction: 20，academic-text: 11，memex-admin: 4，sci-fi: 1，cjk-only: 1；含 1 个废弃文件 [FIX6-fix-emdash](FIX6-fix-emdash.md)）（memex）
- 全库基因文件（311 个）新增 `tags: []` frontmatter 字段，为后续按标签检索奠基（memex）

当前总量：**316 个**基因文件（含 1 个废弃文件；不含 README.md 和 CHANGELOG.md）。

### 2026-05-18 · [memex] CHK 检查体系重构：CHK5 重写，新增 CHK6，新增 /comply skill

**背景**：原 [CHK5-wiki-page-compliance](CHK5-wiki-page-compliance.md) 定位模糊，且只覆盖文档结构 6 项（无内容合规检查）。本次重构厘清两个方向的检查职责，同步建立 `/comply` skill 入口。

**基因变更：**

- **[CHK5-genome-compliance.md](CHK5-genome-compliance.md)**（重写，原 [CHK5-wiki-page-compliance.md](CHK5-wiki-page-compliance.md) 内容全部替换；→ 后改名为 CHK5-genome-compliance，见 2026-05-20 条目）：（memex）
  检查对象为**项目文档**（`CLAUDE.md`/`LAW.md`）和**基因文件**（`skills/gene/`）。
  D 组：D1 CLAUDE.md 必要节、D2 项目约定陈述完整性、D3 命名规约、D4 LAW.md 必要章节、D5 目录结构；
  G 组：G1–G6 gene frontmatter 规范（必填字段、id 一致性、scope 合法值、applicable 布尔值、wu 数字、tags 列表）。

- **[CHK6-wiki-page-compliance.md](CHK6-wiki-page-compliance.md)**（新建）：检查对象为**wiki 页面**（`pages/` 下 .md 文件）。（memex）
  N 组（文档结构 7 项）：N1 PN 引注格式、N2 Wikilink slug 形式、N3 Frontmatter 完整性、N4 Label 唯一性、N5 节标题无 wikilink、N6 YAML 特殊字符、N7 裸单字 wikilink；
  C 组（文字内容 8 项）：C1 破折号滥用、C2 巨型段落、C3 AI 链式表达、C4 无 PN 断言、C5 语义块空行缺失、C6 引文格式、C7 标题含 wikilink、C8 截断 wikilink。
  覆盖 CONSTITUTION §4.5 §13.1 §7.2 §八 §九 §十一 §十二，共 15 项检查。

- ~~CHK5-wiki-page-compliance.md~~（旧文件）：已降级为废弃占位文件（`applicable: false`），后于 2026-05-18 由 commit `578ca14` 删除。（memex）

**Skill 变更：**

- **新增 `.claude/skills/comply/SKILL.md`**：`/comply <文件路径>` 入口，调用 CHK6，对任意 wiki 页面执行 15 项全量合规检查，只报告不修改。（memex）
- **停用 `.claude/skills/wiki-page-compliance/SKILL.md`**：功能已被 CHK6 全量覆盖（CHK6 在原 N1–N6 基础上增加 C1–C8），skill 标记为 `disabled: true`。（memex）

**同步更新**：
- gene/README.md：CHK 前缀文件数 5→6，动作索引补录 CHK5/CHK6（memex）

当前总量：**319 个**基因文件（含 2 个废弃文件 [FIX6-fix-emdash](FIX6-fix-emdash.md)/[CHK5-wiki-page-compliance](CHK5-wiki-page-compliance.md)；不含 README.md 和 CHANGELOG.md）。

### 2026-05-18 · [memex] EVV 进化前缀建立，新增 8 个（含迁移 1 个）

新增进化反思前缀 **EVV**（Evolve），定义对 wiki 自身 schema/skeleton 的持续反思循环，无需等待固定 W9 轮次。同日将 RFT6-concept-taxonomy-decompose 迁移为 EVV4（纯规划层，符合进化反思定义），新增 Phase 8-A Pilot 建页基因 SCN27 与系统核验基因 CHK7。

**新增基因（8 个）：**

- [EVV1-page-schema-reflection.md](EVV1-page-schema-reflection.md)（memex）  （只读诊断：frontmatter 覆盖率 + H2/H3 节结构分布，输出反思报告）
- [EVV2-skeleton-synthesize.md](EVV2-skeleton-synthesize.md)（memex）  （骨架合成：从高质量页面提取 H2/H3 频率，生成 local/template/<type>-skeleton.md）
- [EVV3-schema-field-evolve.md](EVV3-schema-field-evolve.md)（memex）  （字段演化审计：新兴字段 ≥30% 覆盖即提案，废弃字段 <30% 标记，命名漂移检测）
- [EVV4-taxonomy-decompose.md](EVV4-taxonomy-decompose.md)（shiji-kb）  （分类体系分解规划，原 RFT6，输出 CSV 方案，不修改页面文件）
- [EVV5-type-pilot-reflect.md](EVV5-type-pilot-reflect.md)（aima）  （Pilot 页反思：读取 15 个 pilot 页，更新类型模板 memory，EVV3 触发）
- [EVV6-type-template-meta-reflect.md](EVV6-type-template-meta-reflect.md)（memex）  （模板元反思：跨类型整合骨架约定，EVV5 触发）
- [SCN27-type-pilot-build.md](SCN27-type-pilot-build.md)（memex）  （Phase 8-A 类型 Pilot 选页与建页，建后触发 EVV5）
- [CHK7-new-page-system-check.md](CHK7-new-page-system-check.md)（memex）  （新页面系统集成核验 checklist，Phase 8-A 专用，涵盖渲染/插件/历史/Recent Changes）

**结构性变更：**

- [RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)：迁移为 EVV4，原文件降级为废弃占位（`replaced_by: EVV4`，`tags: [deprecated]`）

当前总量：**326 个**活跃基因文件（含 3 个废弃文件；不含 README.md 和 CHANGELOG.md）。

---

## 改名记录汇总

2026-05-14 大重构将 HKP 旗下 30 余个职能独立的动作疏解到专属前缀，是迄今规模最大的改名事件。

| 日期 | 旧名 | 新名 | 说明 |
|------|------|------|------|
| 2026-05-14 | HKP1-fix-links.md | [LNK2-fix-links.md](LNK2-fix-links.md) | LNK 前缀独立 |
| 2026-05-14 | HKP4-add-alias.md | [LNK3-add-alias.md](LNK3-add-alias.md) | LNK 前缀独立 |
| 2026-05-14 | HKP5-add-related.md | [LNK8-add-related.md](LNK8-add-related.md) | LNK 前缀独立 |
| 2026-05-14 | HKP6-quality-audit.md | [QLT1-quality-audit.md](QLT1-quality-audit.md) | QLT 前缀独立 |
| 2026-05-14 | HKP8-cross-link.md | [LNK9-cross-link.md](LNK9-cross-link.md) | LNK 前缀独立 |
| 2026-05-14 | HKP9-update-description.md | [FLD1-update-description.md](FLD1-update-description.md) | FLD 前缀独立 |
| 2026-05-14 | HKP10-housekeeping-scan.md | [HKP62-housekeeping-scan.md](HKP62-housekeeping-scan.md) | 编号重排 |
| 2026-05-14 | HKP11-reclassify.md | [FLD2-reclassify.md](FLD2-reclassify.md) | FLD 前缀独立 |
| 2026-05-14 | HKP12-add-tags.md | [FLD3-add-tags.md](FLD3-add-tags.md) | FLD 前缀独立 |
| 2026-05-14 | HKP15-deduplicate.md | [RFT1-deduplicate.md](RFT1-deduplicate.md) | RFT 前缀独立 |
| 2026-05-14 | HKP16-add-redirect.md | [LNK10-add-redirect.md](LNK10-add-redirect.md) | LNK 前缀独立 |
| 2026-05-14 | HKP17-coverage-scan.md | [MEA1-coverage-statistics.md](MEA1-coverage-statistics.md) | MEA 前缀独立 |
| 2026-05-14 | HKP18-stub-triage.md | [QLT4-stub-triage.md](QLT4-stub-triage.md) | QLT 前缀独立 |
| 2026-05-14 | HKP19-books-field.md | [FLD4-books-field.md](FLD4-books-field.md) | FLD 前缀独立 |
| 2026-05-14 | HKP21-restructure-sections.md | [RFT2-restructure-sections.md](RFT2-restructure-sections.md) | RFT 前缀独立 |
| 2026-05-14 | HKP25-see-also.md | [LNK11-see-also.md](LNK11-see-also.md) | LNK 前缀独立 |
| 2026-05-14 | HKP26-scene-discover.md | （并入 [SCN3-scene-scan.md](SCN3-scene-scan.md)） | 功能合并 |
| 2026-05-14 | HKP28-wikilink-integrity.md | [LNK12-wikilink-integrity.md](LNK12-wikilink-integrity.md) | LNK 前缀独立 |
| 2026-05-14 | HKP29-segment-paragraphs.md | [RFT3-segment-paragraphs.md](RFT3-segment-paragraphs.md) | RFT 前缀独立 |
| 2026-05-14 | HKP30-chapter-cross-link.md | [RFT4-chapter-cross-link.md](RFT4-chapter-cross-link.md) | RFT 前缀独立 |
| 2026-05-14 | HKP32-single-char-disambig.md | [FLD5-single-char-disambig.md](FLD5-single-char-disambig.md) | FLD 前缀独立 |
| 2026-05-14 | HKP36-wikilink-bonding.md | [LNK13-wikilink-bonding.md](LNK13-wikilink-bonding.md) | LNK 前缀独立 |
| 2026-05-14 | HKP37-union-audit.md | [LNK14-union-audit.md](LNK14-union-audit.md) | LNK 前缀独立 |
| 2026-05-14 | HKP42-size-loss-detection.md | [QLT6-size-loss-detection.md](QLT6-size-loss-detection.md) | QLT 前缀独立 |
| 2026-05-14 | HKP43-character-relation-standardize.md | [FLD6-character-relation-standardize.md](FLD6-character-relation-standardize.md) | FLD 前缀独立 |
| 2026-05-14 | HKP46-alias-namespace-dedup.md | [LNK15-alias-namespace-dedup.md](LNK15-alias-namespace-dedup.md) | LNK 前缀独立 |
| 2026-05-14 | HKP49-list-page-gap.md | [QLT7-list-page-gap.md](QLT7-list-page-gap.md) | QLT 前缀独立 |
| 2026-05-14 | HKP50-cross-project-skill-port.md | [LNK16-cross-project-skill-port.md](LNK16-cross-project-skill-port.md) | LNK 前缀独立 |
| 2026-05-14 | HKP51-inline-disambig-note.md | [LNK17-inline-disambig-note.md](LNK17-inline-disambig-note.md) | LNK 前缀独立 |
| 2026-05-14 | HKP52-domain-field-backfill.md | [FLD7-domain-field-backfill.md](FLD7-domain-field-backfill.md) | FLD 前缀独立 |
| 2026-05-14 | HKP53-type-system-reclassify.md | [ONT4-type-system-reclassify.md](ONT4-type-system-reclassify.md) | RFT 前缀独立 |
| 2026-05-14 | HKP54-office-table-name-audit.md | [FLD8-office-table-name-audit.md](FLD8-office-table-name-audit.md) | FLD 前缀独立 |
| 2026-05-14 | HKP55-concept-taxonomy-decompose.md | [RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md) | RFT 前缀独立 |
| 2026-05-14 | HKP56-knowledge-k-metric.md | [MEA4-knowledge-k-metric.md](MEA4-knowledge-k-metric.md) | MEA 前缀独立 |
| 2026-05-14 | HKP57-year-page-dedup.md | [RFT7-year-page-dedup.md](RFT7-year-page-dedup.md) | RFT 前缀独立 |
| 2026-05-14 | HKP58-group-by-query-refactor.md | [QRY1-group-by-query-refactor](QRY1-group-by-query-refactor.md) | RFT 前缀独立（2026-05-25 再迁入 QRY） |
| 2026-05-14 | NEW2-enrich-page.md | [RCH1-enrich-page.md](RCH1-enrich-page.md) | RCH 前缀独立 |
| 2026-05-14 | NEW3-enrich-quality.md | [RCH2-enrich-quality.md](RCH2-enrich-quality.md) | RCH 前缀独立 |
| 2026-05-14 | NEW4-add-explanation.md | [RCH3-add-explanation.md](RCH3-add-explanation.md) | RCH 前缀独立 |
| 2026-05-14 | NEW6-multi-perspective.md | [RCH4-multi-perspective.md](RCH4-multi-perspective.md) | RCH 前缀独立 |
| 2026-05-14 | NEW7-thematic-synthesis.md | [RCH5-thematic-synthesis.md](RCH5-thematic-synthesis.md) | RCH 前缀独立 |
| 2026-05-14 | NEW23-reference-page-enrich.md | [RCH6-reference-page-enrich.md](RCH6-reference-page-enrich.md) | RCH 前缀独立 |
| 2026-05-14 | NEW29-reading-guide-build.md | [RCH7-reading-guide-build.md](RCH7-reading-guide-build.md) | RCH 前缀独立 |
| 2026-05-14 | REF1-chapter-entity-reflection.md | [CRR1-chapter-entity-reflection.md](CRR1-chapter-entity-reflection.md) | CRR 前缀独立 |
| 2026-05-14 | REF2-cross-type-entity-migration.md | [CRR2-cross-type-entity-migration.md](CRR2-cross-type-entity-migration.md) | CRR 前缀独立 |
| 2026-05-14 | REF3-entity-boundary-repair.md | [CRR3-entity-boundary-repair.md](CRR3-entity-boundary-repair.md) | CRR 前缀独立 |
| 2026-05-14 | REF4-type-internal-multround-reflection.md | [CRR4-type-internal-multround-reflection.md](CRR4-type-internal-multround-reflection.md) | CRR 前缀独立 |
| 2026-05-14 | PRE2-entity-annotation-pipeline.md | [PRE11-entity-annotation-pipeline.md](PRE11-entity-annotation-pipeline.md) | 编号重排（与 split-long-paragraph 冲突） |

---

### 2026-05-19 · [memex] pn-source 体系落地 + 新增 6 个（含 1 个更名）

**RFC-memex-0015 落地**：`data/pn-source.json` 成为 PN 检索唯一权威来源，所有涉及 PN 查找的脚本（`corpus_search.py`、`pn_verify.py`、`build_page_map.py`）全面迁移；新增 `build_pn_source.py` 脚本并封装为基因 PRE20。

**更名（1 个）：**

- [APP5-homepage-featured-curation.md](APP5-homepage-featured-curation.md)（shiji-kb）  （原 HKP61，首页精选卡片管理；迁入 APP 前缀）

**新增基因（5 个）：**

- [CHK8-citation-validity.md](CHK8-citation-validity.md)（memex）  （引用合法性核验：PN 格式、章节存在性、引文内容匹配、句子完整性、主题词相关性五维检查；EVV5 Step 2.5 批量调用或独立使用）
- [IMG10-find-fig-by-context.md](IMG10-find-fig-by-context.md)（aima）  （基于图注+上下文从 chapter 文件寻找配图；RFC-memex-0014 落地）
- [LNK19-backlinks-rebuild.md](LNK19-backlinks-rebuild.md)（memex）  （封装 `build_backlinks.py` 重建 `docs/wiki/backlinks.json`；触发场景：新增/删除页面、批量改链）
- [PRE19-epub-to-txt.md](PRE19-epub-to-txt.md)（aima）  （epub 源文件 spine 顺序提取为 `corpus/raw.txt`，epub 专用入口，替代 PRE17 PDF 流程）
- [PRE20-build-pn-source.md](PRE20-build-pn-source.md)（memex）  （构建 `data/pn-source.json` PN 统一检索源；PRE7 完成后执行，所有 PN 工具的下游依赖）
- [QUO23-inline-pn-assertion-verify.md](QUO23-inline-pn-assertion-verify.md)（memex）  （行内 PN 断言语义核验；后于 2026-05-20 重构为三类结果 + 英文支持，详见当日更新记录）

**结构性变更：**

- 全库 330 个基因文件新增 `born:` frontmatter 字段（诞生日期来源：本 CHANGELOG）
- 全库 89 个基因文件修正过时 `group:` 字段（单字母 → 三字母前缀）

当前总量：**331 个**基因文件（其中 **329 个**活跃，**2 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)；CHK5-wiki-page-compliance.md 已删除；不含 README.md 和 CHANGELOG.md）。

---

### 2026-05-19 · [memex] SCN15 改前缀为 QUO24

**更名（1 个）：**

- SCN15-pn-accuracy-audit.md → [QUO24-pn-accuracy-audit.md](QUO24-pn-accuracy-audit.md)（memex）  （PN 引文准确性审计职能属 QUO 引文核验组，原置 SCN 组不当；文件内容不变，id/group/调用示例同步更新）

---

### 2026-05-20 · [memex] QUO23 重构：三类结果 + 英文支持

**更新（1 个）：**

- [QUO23-inline-pn-assertion-verify.md](QUO23-inline-pn-assertion-verify.md)（memex）
  - **三类结果**：`ok`（覆盖率达标，不报告）/ `wrong_pn`（全库有更好 PN，附 `suggested_pn`）/ `not_in_corpus`（全库均无足够覆盖，断言疑为书外知识，建议改为外部知识标注）
  - **全库搜索**：新增 `find_best_pn()` 遍历 pn-source.json，区分 wrong_pn 与 not_in_corpus
  - **英文支持**（aima 实验）：`detect_lang()` 自动判断 CJK/Latin；英文路径用小写单词提取 + 英文停用词过滤 + `\b` 词边界匹配；正则兼容半角括号 `(NNN-PPP)`
  - WU 35 → 50；sources 加入 `[aima]`
  - 新增第四类结果 `no_citation_needed`（全库有部分覆盖但不及阈值，断言合理但不可精确引注，建议去掉 PN 保留断言）

---

### 2026-05-20 · [memex] CHK5 改名 genome-compliance（确立"基因组"术语）

**背景**：gene/skill/law/spec 等定义系统行为的规范文件需要统一称谓。引入术语**基因组**（genome），对应该类文件的集合。CHK5 的检查对象正是这些文件，随之更名以准确描述职能。

**更名（1 个）：**

- CHK5-nonwiki-compliance.md → [CHK5-genome-compliance.md](CHK5-genome-compliance.md)（memex）  （检查对象重新命名为"基因组文件"；定义、标题同步更新；D1–D5 / G1–G8 检查内容不变）

**同步更新：**
- gene/README.md：CHK5 行描述从"非 wiki 页面合规"改为"基因组合规"，文件链接更新
- gene/README.md：CHK 组简介 "CHK5 非wiki页面合规" → "CHK5 基因组合规"

---

### 2026-05-20 · [memex] ADM4 提交基因 + SCN28 红链发现 + CHK5 S 组扩充，新增 2 个

**新增基因（2 个）：**

- [ADM4-commit.md](ADM4-commit.md)（memex）  （定期提交 Wiki 变更；每 17 轮自动触发，通过 `skill_commit.sh` 打包页面变更/butler 日志/基因表达日志；不自动 push；ADM 组 commit 门控的标准入口）
- [SCN28-wanted-discover.md](SCN28-wanted-discover.md)（memex）  （红链与 LLM 词条发现；两阶段：Phase 1 封装 `discover_wanted.py` 扫描 broken wikilinks，Phase 2 读取 `type:chapter` 正文发现高频实体；经 SCN6 质量门后写入 queue.md；SCN1-discover 的具体实现，W1 源A/源B 标准执行基因）

**废弃占位（1 个）：**

- [CMT1-commit.md](CMT1-commit.md)（memex）  （废弃占位，无 frontmatter；指向 ADM4；CMT 前缀已废弃，编号不再复用）

**更新（1 个）：**

- [CHK5-genome-compliance.md](CHK5-genome-compliance.md)（memex）
  - **新增 S 组**（内容时效检查）：S1 过时路径、S2 硬编码项目值、S3 过时基因/工具引用、S4 PN 格式描述合规、S5 :::块空格；适用对象扩展至 `skills/SKILL_*.md`
  - **G 组精简**：原 G7/G8 职能移入 S1/S5，保留 G1–G6 frontmatter 基本检查
  - WU 不变（20）；检查维度从 11 项扩充为 16 项（D1–D5 / G1–G6 / S1–S5）

**同步更新：**
- gene/README.md：ADM 文件数 3→4，SCN 文件数 27→28，活跃基因 329→331，废弃基因 2→3，统计日期更新至 2026-05-20
- gene/README.md：ADM 动作索引补录 ADM4，CHK5 描述更新

当前总量：**334 个**基因文件（其中 **331 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 README.md 和 CHANGELOG.md）。

---

### 2026-05-21 · [memex] RFC investor/aima 批量落地 + CHK3 颗粒度修正 + CHK9/CHK10 新增

#### RFC 实施（7 个）

**RFC-investor-0012**（PRE6 + PRE9 扩充）：

- [PRE6-corpus-linebreak-repair.md](PRE6-corpus-linebreak-repair.md)（investor）
  - 新增**第四类截断**：年份跨段截断（`is_year_cross_paragraph()`）——年份行后双空行 + 下一非空行以年月日季开头；第四类"表格边界截断"顺延为第五类

- [PRE9-corpus-ocr-qa.md](PRE9-corpus-ocr-qa.md)（investor）
  - **OCR 字符检测规则**新增三条：`detect_english_merge()`（`[a-z][A-Z]` 英文单词粘连）、`detect_improper_hyphen()`（混合大小写词中连字符）、`detect_table_quote_annotation()`（表格末尾引号→批注字母）、`detect_table_title_missing_space()`（`^表\d` 与正文间缺空格）
  - **结构性 QA 检查**新增三条：`check_annotation_continuity()`（批注字母 b 无前置 a）、`check_orphan_fragment()`（孤立语法词开头的碎片行）、`check_unmatched_quotes()`（引号 `"` `"` 不平衡）

**RFC-investor-0013**（首页 chip 标签截断）：

- [APP5-homepage-featured-curation.md](APP5-homepage-featured-curation.md)（investor）— 无文件改动，变更在 wiki 脚本/插件层（`chipLabel(max=10)` helper、`renderBookStrip()` strip 模式）

**RFC-investor-0014**（book-strip 单行横排模式）：

- [APP5-homepage-featured-curation.md](APP5-homepage-featured-curation.md)（investor）— 无文件改动，变更在插件层（`BOOK_DISPLAY='strip'` feature flag 及 `renderBookStrip()` 新渲染函数）

**RFC-aima-0073**（内容真实性抽样核验）：

- [CHK10-content-truthfulness-sampling.md](CHK10-content-truthfulness-sampling.md)（aima）  （新增；加权采样 + LLM 初判 + 人工复审；4 类标签 correct/minor_inaccuracy/hallucination/fragment；hallucination 率统计；原创建为 CHK7 但与 CHK7-new-page-system-check 冲突，本次更名为 CHK10）

**RFC-investor-0015**（type:chapter 宪法规范 + build_registry lint）：

- 无 gene 文件新增；变更在 `BIOS.spec.md`（type:chapter 警告框）和 `wiki/scripts/build_registry.py`（pn_prefix lint + chapter_map lint）

**RFC-investor-0016**（build_chapter_pages pn_prefix 文档注释）：

- 无 gene 文件新增；变更在 `wiki/scripts/build_chapter_pages.py`（正确模式注释 + 禁止 enumerate 模式说明）和 `wiki/scripts/build_registry.py`（chapter_map 键一致性 lint）

**RFC-investor-0017**（add_page.py 使用 page_bucket()）：

- 无 gene 文件新增；变更在 `wiki/scripts/add_page.py`（`from page_bucket import page_bucket` + 替换 `slug[:2].lower()` 调用）

#### 直接修正

- [CHK3-content-boundary-audit.md](CHK3-content-boundary-audit.md)（memex）
  - **审计颗粒度从页面级改为句子级**：步骤 1 对每页每个**句子**判定三类（句子边界不清晰时退化到段落末尾）；步骤 5 清单标注"具体句子位置"；steps 2/3 的标记触发条件从"页面含书外/洞察"→"含书外/洞察**句子**的页面"

#### 新增基因（2 个）

- [CHK9-edit-trail-verify.md](CHK9-edit-trail-verify.md)（memex）  （编辑足迹核验：T1 验证 history/.jsonl 存在且含本轮写入、T2 验证 recent.lite.jsonl 含该页；出口质量门 E6，commit 前触发，仅报告不修复，修复命令为 `record_revision.py`）
- [CHK10-content-truthfulness-sampling.md](CHK10-content-truthfulness-sampling.md)（aima）  （见 RFC-aima-0073 实施项）

**同步更新：**
- gene/README.md：CHK 文件数 8→10，活跃基因 331→333，统计日期更新至 2026-05-21
- gene/README.md：CHK3 说明补充"句子级颗粒度"；CHK9/CHK10 动作索引新增行；前缀表 CHK 简介扩充
- CHK7-content-truthfulness-sampling.md → CHK10-content-truthfulness-sampling.md（更名 + 内部 id/标题/日志路径同步更新）

当前总量：**336 个**基因文件（其中 **333 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 README.md 和 CHANGELOG.md）。

---

## 2026-05-22

#### 新增基因（3 个）

- [CHK11-homepage-deploy-check.md](CHK11-homepage-deploy-check.md)（memex-admin）  （见 RFC-aima-0074 实施项；首页/部署可访问性核验：L1 DNS、L2 TLS、L3 HTTP 200、L4 内容特征、L5 静态资源、L6 浏览器人工确认；BIRTH Phase 9-E 专用门控）
- [LNT14-empty-wikilink-lint.md](LNT14-empty-wikilink-lint.md)  （空 wikilink 检查与修复：`[[]]` 空链及 `[[]][[词条]]` 粘连两类；支持分桶目录扫描）
- [SCN29-pn-reflect-discover.md](SCN29-pn-reflect-discover.md)（tongjian）  （见 RFC-tongjian-0005 实施项；PN 颗粒度反思发现：逐段语义阅读，发现应链未链实体及 mislink；覆盖单字名/官职/别名等机械匹配盲区；每 PN 停顿 5 秒防遗漏）

**同步更新：**
- gene/README.md：CHK 文件数 10→11，LNT 文件数 13→14，SCN 文件数 28→29
- gene/README.md：活跃基因 333→337，general 225→230，memex-admin 4→5，统计日期更新至 2026-05-22
- gene/README.md：CHK11、LNT14、SCN29 动作索引新增行

#### CHK5 全库合规修复（commit 541413f）

对全库 342 个基因文件执行 CHK5-genome-compliance 系统性扫描，修复 155 个文件：

- **G1 frontmatter 补全**：65 个文件补加 `applicable: true`；20 个文件补加 `tags: []`；2 个废弃基因（FIX6、RFT6）补加 `wu: 0` + `scope: general`
- **G3/G4 字段规范化**：12 个文件将 `applicable` 从字符串改为布尔值 `true`；1 个文件（CHK11）修正 `scope: 'wiki'` → `scope: memex-admin`
- **S1 过时路径**：ADM4 中 `wiki/public/pages.json` → `docs/wiki/pages.json`
- **S2 硬编码项目值**：IMG6 书稿文件名改为 `$CORPUS_FILE`；RFT4 去除绝对 WU 数值
- **S3 过时引用名**：7 个文件 `housekeeping_queue.md` → `queue.md`；多个文件 `A1 create-page` → `NEW1-create-page`、`A2 enrich-page` → `RCH1-enrich-page`
- **S4 PN 括号 WIKI_LANG 说明**：36 个文件在首处 PN 格式说明旁追加多语言注解
- **S5 ::: 空格**：RCH7 中 `:::query` → `::: query`
- **V 违宪修复**：PRE5 中 `git add -A` 改为指定路径 `git add docs/wiki/pages/`
- **YAML 语法修复**：RFT7、RFT8 的 `origin` 字段含 `:::` 导致解析失败，加引号修复

当前总量：**340 个**基因文件（其中 **337 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 README.md 和 CHANGELOG.md）。

---

## 2026-05-23

#### 新增基因（2 个）

- [CHK12-chapter-integrity-check.md](CHK12-chapter-integrity-check.md)（ggs）  （RFC-ggs-0005 落地；Phase 4 章节导入后执行章节完整性检查 C01–C07：注册完整性、type/label/book_seq 正确性、frontmatter 一致性、语料 H2 全覆盖；支持 `--fix` 自动修复 pages.json；各 wiki 须在 `local/chapter_list.py` 中定义 `EXPECTED_CHAPTERS`）

- [PRE21-corpus-final-format-qa.md](PRE21-corpus-final-format-qa.md)（ggs）  （RFC-ggs-0004 落地；对语料终稿执行 9 维全自动格式扫描：标题内嵌空格、编码完整性、括号配对、中英边界、断行异常、数字异常、工具残留、序号跳跃、标题层级；只报告，不修改；适用于 epub/数字版 PDF/扫描版 PDF 所有语料来源）

**同步更新：**
- gene/README.md：CHK 文件数 11→12，PRE 文件数 20→21，活跃基因 337→339，general 230→232，统计日期更新至 2026-05-23
- gene/README.md：CHK12、PRE21 动作索引新增行；CHK 前缀简介补录 CHK11、CHK12

#### CHK6 功能完善 + 合规自修（/comply CHK6 自查结果）

**更新（1 个）：**

- [CHK6-wiki-page-compliance.md](CHK6-wiki-page-compliance.md)（memex）
  - **新增 C9 检查**：`语义块空格缺失`（CONSTITUTION §13.2）——`grep -n "^:::[a-zA-Z]"` 检测 `:::` 后紧跟字母（无空格）导致解析静默失效的情况
  - **N4 路径修复**：`wiki/data/pages.json` → `docs/wiki/pages.json`（过时路径修复，运行时 FileNotFoundError）
  - C1–C8 → C1–C9，共 **16 项**（N1–N7 + C1–C9）
  - WU 20 → 21

**同步更新：**
- `.claude/skills/comply/SKILL.md`：C9 定义从"裸单字 Wikilink"（已移至 N7）同步为"语义块空格缺失（§13.2）"；全文"C1–C8"→"C1–C9"；description 补充"N1–N7 + C1–C9，共 16 项"
- gene/README.md：CHK6 说明从"N1–N6 + C1–C8，共 14 项"更新为"N1–N7 + C1–C9，共 16 项"，WU 20→21

当前总量：**342 个**基因文件（其中 **339 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 README.md 和 CHANGELOG.md）。

---

## 2026-05-24

#### 法源体系规范建立

正式建立项目六层法源体系（宪法 > 本地法律 > 实施条例 > 技术规范 > 基因/技能 > 配置/规则/脚本），创建 `ref/spec/sys-norm-hierarchy.md`，同步更新 CONSTITUTION §1.5、CLAUDE.md、CHK5/CHK6、BIRTH.spec、comply/SKILL.md 中所有冲突描述。

#### 新增基因（6 个）

- [ADM5-serial-exec.md](ADM5-serial-exec.md)（memex）  （通用串行执行器，RFC-memex-0025）
- [CHK13-deploy-verify.md](CHK13-deploy-verify.md)（ggs）  （部署验证核验，RFC-ggs-0007）
- [FIX24-pn-structure-verify.md](FIX24-pn-structure-verify.md)（memex）  （PN 段落结构验证与自动修复）
- [FIX26-pn-index-repair.md](FIX26-pn-index-repair.md)（memex）  （PN 索引一致性修复）
- [IMG11-image-caption-qa.md](IMG11-image-caption-qa.md)（aima）  （插图 caption 完整性 QA，集成至 /comply，RFC-ggs-0006）
- [PRE22-corpus-pre-lint.md](PRE22-corpus-pre-lint.md)（aima）  （语料预处理前 7 维格式扫描）

#### 脚本与工具

- **gen_gene_usage.py**（新建）：自动生成 _USAGE.md，统计全项目引用数降序排列；新增中文描述列（≤10 字），统计范围扩展至 .sh 文件
- **pn_patterns.py 回归测试**：`wiki/tests/test_pn_patterns.py`，72 测试覆盖全部 20 模式 + 3 fragments
- **comply --fix 功能**：支持 C5（`:::` 前补空行）、C9（`:::` 后补空格）、D3（禁用名替换）、S1/S3（过时路径/引用替换）自动修复
- **edit_page.py 强制化**：data-pn.md §6 修正——所有 wiki 必须通过 edit_page.py 写入，禁止直接 Edit/Write

#### 结构性变更

- **114 基因补全 group frontmatter**：从 ID 前缀推断分组（如 CHK1 → CHK），批量注入
- **README.md → _README.md**、**CHANGELOG.md → _CHANGELOG.md**：统一元文件下划线前缀命名
- **RCH5** 修正 scope: general--- → general

#### 存量修复

- **COR10 补录**：2026-05-20 已新增但 _README 动作索引缺漏，补入 COR 段
- **CHK12/PRE21 范围修正**：scope 从 general 更正为 all-wikis（与基因文件一致）

**同步更新：**
- _README.md：前缀文件数、FIX ② 细分为三子组（格式修复/Wikilink 修复/内容专项修复）、新增基因动作索引行、scope 范围全部与基因文件对齐
- _README.md：header 统计更新——345 活跃基因 + 3 废弃，scope 分布增加 all-wikis: 4

当前总量：**348 个**基因文件（其中 **345 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 _README.md、_CHANGELOG.md 和 _USAGE.md）。

---

| 2026-05-17 | skills/atomic/（全部 306 个） | skills/gene/（全部 306 个） | RFC-0013，atomic → gene 命名更替 |

### 2026-05-25 · [memex] 新增 QRY 前缀：RFT8 → QRY1

**背景**：`::: query` 语义查询块与其他 RFT（重构整理）职能（去重/重排/切分）性质不同，涉及动态查询而非静态结构整理。建立独立 QRY（**Qu**e**r**y）前缀，统管所有 `::: query` 相关的基因。当前 AFF4 和 APP4 尚未迁移，仅先将 RFT8 迁入。

**更名（1 个）：**

- [RFT8-group-by-query-refactor.md](RFT8-group-by-query-refactor.md) → [QRY1-group-by-query-refactor.md](QRY1-group-by-query-refactor.md)（ai-history）  （统计页 group_by query 改造；prefix: RFT→QRY，group: RFT→QRY；文件 id/标题同步更新）

**同步更新：**
- _README.md：新增 QRY 前缀（QLT 与 QUO 之间）；RFT 文件数 9→8；RFT 动作索引移除 RFT8；新增 QRY 动作索引
- _USAGE.md：RFT8→QRY1 引用更新
- summary/page-restructure.md：RFT8 移入 QRY 新组
- summary/gene-evolution-cluster.md、wiki-lifecycle.md：RFT8→QRY1 引用更新
- scripts/gene/scope_mapping.py：key 更新
- ref/spec/butler-phased-strategy-seed.md：RFT8→QRY1 引用更新

当前总量：**348 个**基因文件（其中 **345 个**活跃，**3 个**废弃；不含 _README.md、_CHANGELOG.md 和 _USAGE.md）。

---

### 2026-05-26 · [memex] 新增 IMG12 favicon-generate

**新增基因（1 个）：**

- [IMG12-favicon-generate.md](IMG12-favicon-generate.md)（wiki）  （从 Wiki 品牌色生成多尺寸 Favicon：SVG + ICO + Apple Touch Icon，支持 dark mode）

**同步更新：**
- _README.md：IMG 文件数 12→13，header 活跃基因 345→346（general 231→232），动作索引新增 IMG12
- _USAGE.md：新增 IMG12 条目

当前总量：**349 个**基因文件（其中 **346 个**活跃，**3 个**废弃；不含 _README.md、_CHANGELOG.md 和 _USAGE.md）。

---

### 2026-05-27 · [memex] 新增 9 个：QRY/LNT/FLD/CHK/THM/PRE 扩充

#### 新增基因（9 个）

- [CHK14-zero-pn-detect.md](CHK14-zero-pn-detect.md)（investor）  （零 PN 引注页面扫描；扫描非章节/非前置/非列表类页面，检出无任何 PN 引注的页面，按类型分组输出并标注处理建议；scope: wiki）
- [FLD9-query-field-normalize.md](FLD9-query-field-normalize.md)  （QRY2 前置基因；批量检查并回填目标过滤字段，确保字段覆盖率 ≥ 30%，避免 query 块渲染空表格；通用版 FLD7）
- [LNT15-block-format-lint.md](LNT15-block-format-lint.md)（ggs）  （`:::` 区块格式统一 lint；检查并自动修复区块周围空行和空格规范问题）
- [LNT16-bucket-structure-lint.md](LNT16-bucket-structure-lint.md)  （pages/history 分桶结构检查与修复；检出直接放在目录根下的 .md 文件，用 page_bucket() 算法移入正确分桶，重建 pages.* registry；BIRTH/GROW 每 Phase 开始时执行一次）
- [LNT17-alias-conflict-lint.md](LNT17-alias-conflict-lint.md)  （alias 冲突检测与修复；扫描所有页面 frontmatter 中的 alias 冲突，支持 auto-fix 和人工决策）
- [QRY2-query-page-create.md](QRY2-query-page-create.md)  （新建 Query 聚合页；基于现有词条设计并创建以 `::: query` 块为主体的 type=list 页面；需先执行 FLD9 检查字段覆盖率（≥30%）；建后执行 QRY3 检查）
- [QRY3-query-block-lint.md](QRY3-query-block-lint.md)  （query 块完整性与语法检查；Q1 缺空格/Q2 未关闭/Q3 未知字段/Q4 空结果预测/Q5 非法 display/Q6 字段列表/Q7 YAML 错误/Q8 NOT NULL 格式，8 类检查；集成 `lint_query_blocks.py`）
- [THM1-apply-theme.md](THM1-apply-theme.md)（memex）  （Wiki 主题配色应用；从 wiki/themes/ 选择并应用主题配色方案到 docs/wiki/local/local.css；新建 THM 前缀）
- [PRE9M-multi-file-format-qa.md](PRE9M-multi-file-format-qa.md)  （多文件语料格式一致性扫描；检查多文件语料集合中各文件的命名、层级、编码、分段、双语对齐一致性；scope: corpus）

**同步更新：**
- _README.md：CHK 文件数 13→14，FLD 文件数 8→9，LNT 文件数 15→18，QRY 文件数 1→3；新增 THM 前缀（1 个文件）；活跃基因 346→355（general 232→239，新增 wiki: 1, corpus: 1），统计日期更新至 2026-05-27
- _README.md：CHK14/FLD9/LNT15~17/QRY2~3/THM1/PRE9M 动作索引新增行；scope 字段说明表新增 memex-admin/all-wikis/cjk-only/wiki/corpus 行

当前总量：**358 个**基因文件（其中 **355 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 _README.md、_CHANGELOG.md 和 _USAGE.md）。

---

### 2026-05-27 ~ 05-28 · [memex] 新增 3 个：ADM6 + EVV7 + EVV8

#### 新增基因（3 个）

- [ADM6-rfc-submission-audit.md](ADM6-rfc-submission-audit.md)（memex）  （核验各 wiki `ref/rfc/` 下的 RFC 文件是否已提交为 GitHub issue；五步流程：定仓 → 收本地编号 → 查 issue → 正则匹配 → 列未提交；scope: memex-admin）
- [EVV7-type-fission-reflect.md](EVV7-type-fission-reflect.md)  （类型分裂反思：检测同一 type 下出现多套实质不同的字段集时，触发 type 裂变，产出新 type 模板与迁移建议；每轮 ≤1 个源 type、≤50 页）
- [EVV8-type-evolution.md](EVV8-type-evolution.md)（three-body）  （页面 type 字段批量演化；替代原 FIX19 的"类型演化"职责，归入 EVV 演化族，前缀 FIX→EVV）

**同步更新：**
- _README.md：header 活跃基因 355→358（general 239→241，memex-admin 5→6），统计日期更新至 2026-05-30
- _KEYWORDS.md / _USAGE.md：由 `build_gene_keywords.py` / `gen_gene_usage.py` 重新生成

当前总量：**361 个**基因文件（其中 **358 个**活跃，**3 个**废弃：[FIX6-fix-emdash.md](FIX6-fix-emdash.md)、[RFT6-concept-taxonomy-decompose.md](RFT6-concept-taxonomy-decompose.md)、[CMT1-commit.md](CMT1-commit.md)；不含 _README.md、_CHANGELOG.md 和 _USAGE.md）。

---

### 2026-05-31 · [memex] 新增 PRE23 + 植入 publish.sh + route-map 文档补全

**新增基因（1 个）：**

- [PRE23-build-place-coords.md](PRE23-build-place-coords.md)（memex）  （构建地名坐标数据：从 pages/ coords 字段生成 place_coords.json，供 route-map/geomap 前端插件查询坐标）

**脚本变更：**

- `build_place_coords.py`：从 shiji-kb 移植入 memex wiki/scripts/，docstring 路径同步为 docs/wiki/
- `publish.sh`：Step 6（坐标数据重建，自动调用 PRE23）

**文档变更：**

- `plugins/route-map/README.md`：新增"更新坐标数据"说明，写明调用脚本和运行时机

**同步更新：**
- _README.md：PRE 文件数 22→23，header 活跃基因 359→360（general 244→245），统计日期更新至 2026-05-31；动作索引 PRE 表新增 PRE23 行

**新增基因（1 个）：**

- [FIX27-mtime-incremental-backfill.md](FIX27-mtime-incremental-backfill.md)（shiji-kb）  （基于文件 mtime 的增量修订回填，与 FIX12 git log 全量模式互补；封装 `backfill_recent.py --mode mtime`，适用于日常增量维护和 git 历史不可用场景；RFC-lingao-0003）

**同步更新：**
- _README.md：FIX 文件数 24→25，header 活跃基因 358→359（general 243→244），统计日期更新至 2026-05-31；FIX ① 内容恢复表新增 FIX27 行

### 2026-06-01 · [memex] 新建 SKL 前缀 + ONT 体系扩充

**新增前缀（1 个）：**
- **SKL**（Skill）：封装 `type=skill` 页面生成流程，含 frontmatter/H2 节/实例列表。首批基因：[SKL1-skill-page-build.md](SKL1-skill-page-build.md)（memex）

**改名落地（2 个）：**
- `TPG1-type-classify.md` → [ONT3-type-classify.md](ONT3-type-classify.md)（TPG 试用前缀取消，归入 ONT 体系）
- `RFT5-type-system-reclassify.md` → [ONT4-type-system-reclassify.md](ONT4-type-system-reclassify.md)（类型分类迁移职能归入 ONT 体系）

**废弃（1 个）：**
- `FIX19-type-evolution.md` → [ONT5-type-evolution.md](ONT5-type-evolution.md)（移入 ONT 后标记 `deprecated: true`，由 EVV8 取代）

**同步更新：**
- _README.md：新增 SKL 前缀（1 个文件）；ONT 文件数 2→5（含 1 个废弃）

### 2026-06-04 · [memex] 新增 NEW36 精品样板基因

**新增基因（1 个）：**
- [NEW36-seed-showcase-build.md](NEW36-seed-showcase-build.md)（memex）  （首批 10–15 页 quality:featured 精品样板奠基；与 SCN27 滚动循环互补，BIRTH Phase 7→8 之间一次性投入；scope: general，适用于所有新建 wiki 的 BIRTH 阶段）

### 2026-06-04 · [memex] THM 前缀 → DSG 前缀

**迁移：**
- `THM1-apply-theme.md` → `DSG2-apply-theme.md`（新建 DSG 前缀，THM 前缀取消）
- `UI1-hero-svg-design.md` → `DSG1-hero-svg-design.md`（新建；前身 UI1 试用前缀）

**同步更新：**
- _README.md：新增 DSG 前缀（2 个文件：DSG1/DSG2），移除 THM 前缀；header 活跃基因数不变（349→349，仅重命名）
- _KEYWORDS.md：THM1→DSG2，新增 DSG1 条目
