---
id: _USAGE
description: Gene 引用次数索引，按全项目引用文件数降序排列
---

# Gene Usage Index

按基因在本项目中（`.md` / `.py` / `.sh`，排除自身/元文件/summary目录）被引用的文件数量降序排列。

引用数 = 项目内直接引用该基因 ID 的文件个数。
仅统计完整 ID 匹配（如 `CHK5-genome-compliance`），避免三字母前缀误报。

共 360 个基因（统计日期：2026-05-27）

自动生成脚本：`wiki/scripts/gen_gene_usage.py`
需更新时执行 `python3 wiki/scripts/gen_gene_usage.py` 即可。

| # | 引用文件数 | 分组 | 基因 ID | 描述 |
|---|-----------|------|---------|------|
| 1 | 23 | NEW | NEW1-create-page | 新建页面 |
| 2 | 15 | SCN | SCN1-discover | 发现词条 |
| 3 | 12 | ADM | ADM4-commit | 定期提交 Wiki 变更 |
| 4 | 12 | HKP | HKP31-fix-dash-density | 破折号滥用修复 |
| 5 | 12 | QUO | QUO7-pn-format-lint | PN 引注格式检查 |
| 6 | 10 | RCH | RCH1-enrich-content | 内容增补 |
| 7 | 9 | FIX | FIX10-pn-format-repair | PN 格式错误批量修复 |
| 8 | 9 | PRE | PRE2-split-long-paragraph | 超长段落语义拆分 |
| 9 | 9 | PRE | PRE6-corpus-linebreak-repair | 语料库 PDF 伪换行修复 |
| 10 | 8 | QUO | QUO10-cross-chapter-pn-verify | 跨章 PN 引文一致性核验 |
| 11 | 8 | SRH | SRH1-build-fts-index | 全文索引构建 |
| 12 | 7 | CHK | CHK1-person-page-checklist | 人物页完成后质量核查 |
| 13 | 7 | FLD | FLD1-update-description | 填写 description |
| 14 | 7 | SCN | SCN28-wanted-discover | 红链与 LLM 词条发现 |
| 15 | 6 | FIX | FIX12-backfill-revision-history | 批量回填修订历史 |
| 16 | 6 | FIX | FIX24-pn-structure-verify | PN 定义格式与不当赋号检… |
| 17 | 6 | FIX | FIX6-cot-text-repair | 链式推理文字检测与修… |
| 18 | 6 | FIX | FIX6-fix-emdash | 已废弃 |
| 19 | 6 | HKP | HKP62-housekeeping-scan | 全库健康扫描 |
| 20 | 6 | PRE | PRE1-build-sentence-index | 句子库构建 |
| 21 | 6 | PRE | PRE7-chapter-pn-assign | 章节页 PN 段落编号全量标… |
| 22 | 6 | PRE | PRE9-corpus-ocr-qa | 语料 OCR 质量保证 |
| 23 | 6 | SCN | SCN2-chapter-scan | 章节精读扫描 |
| 24 | 6 | SCN | SCN29-pn-reflect-discover | PN 颗粒度反思发现 |
| 25 | 6 |  | _KEYWORDS | Gene Keywords Index |
| 26 | 5 | ADM | ADM1-rfc-evaluate | 巡检 memex GitHub issues 中待评审的 RFC，逐一按… |
| 27 | 5 | CHK | CHK6-wiki-page-compliance | Wiki 页面全量合规检查 |
| 28 | 5 | CHK | CHK7-new-page-system-check | 新页面系统集成核验 |
| 29 | 5 | COR | COR10-ocr-character-repair | 对扫描版 PDF 提取的中文语… |
| 30 | 5 | FIX | FIX8-type-field-audit | 页面类型字段系统性审… |
| 31 | 5 | IMG | IMG1-fetch-image | 获取配图 |
| 32 | 5 | LNK | LNK1-stub | 建存根 |
| 33 | 5 | LNK | LNK2-fix-links | 修复断链 |
| 34 | 5 | NEW | NEW19-homonym-disambig | 历史人物同名消歧义规… |
| 35 | 5 | PRE | PRE22-corpus-pre-lint | 语料预检查（PN 分配前置） |
| 36 | 5 | QLT | QLT6-size-loss-detection | 字数损失危机检测 |
| 37 | 5 | RUL | RUL1-annotation-error-to-rule | 标注错误→规则反向积累 |
| 38 | 4 | ADM | ADM5-serial-exec | ADM5: 串行执行器 |
| 39 | 4 | BLK | BLK2-wikify-chapters | 章节原文批量链接化 |
| 40 | 4 | BLK | BLK3-wikilink-pass | 增量自动链接化 |
| 41 | 4 | BLK | BLK4-semantic-wikilink-pass | 语义实体链接化 |
| 42 | 4 | CHK | CHK11-homepage-deploy-check | 首页/部署可访问性标准… |
| 43 | 4 | CHK | CHK5-genome-compliance | 基因组合规检查 |
| 44 | 4 | EVV | EVV1-page-schema-reflection | 页面 schema 反思 |
| 45 | 4 | EVV | EVV5-type-pilot-reflect | 单批次 Pilot 反思与模板迭代 |
| 46 | 4 | EVV | EVV6-type-template-meta-reflect | 类型模板元反思 |
| 47 | 4 | FIX | FIX26-pn-index-repair | PN 索引与父子关系完整性… |
| 48 | 4 | HKP | HKP13-format-check | 基础格式修复 |
| 49 | 4 | HKP | HKP20-list-update | 列表页同步更新 |
| 50 | 4 | HKP | HKP22-page-format-check | 基础格式巡检 |
| 51 | 4 | LNK | LNK11-see-also | 详细参见增补 |
| 52 | 4 | LNK | LNK16-cross-project-skill-port | 跨项目技能移植 |
| 53 | 4 | LNK | LNK3-add-alias | 加别名 |
| 54 | 4 | LNT | LNT11-footnote-completeness | 脚注完整性验证 |
| 55 | 4 | LNT | LNT12-non-latin-ocr | 非拉丁字符 OCR 核验 |
| 56 | 4 | LNT | LNT2-punctuation-format-lint | 标点格式质量检查 |
| 57 | 4 | MEA | MEA2-pn-coverage-mapping | PN 全覆盖映射 |
| 58 | 4 | MEA | MEA3-pn-gap-priority | PN 缺口优先级分析 |
| 59 | 4 | MTD | MTD3-page-schema-template | 页面细分类型图式反思… |
| 60 | 4 | NEW | NEW14-category-index-build | 分类索引页构建 |
| 61 | 4 | PRE | PRE13-normalize-fig-blocks | 图注语义块规范化 |
| 62 | 4 | PRE | PRE14-normalize-table-blocks | 表格语义块规范化 |
| 63 | 4 | PRE | PRE16-image-table-transcription | 图片即表格转录 |
| 64 | 4 | PRE | PRE3-entity-count-aggregate | 实体出现次数三层聚合… |
| 65 | 4 | PRJ | PRJ7-build-dist | 构建引擎 CDN bundle——运行 dist_build.sh，验证产物… |
| 66 | 4 | QLT | QLT1-quality-audit | 随机质量抽查 |
| 67 | 4 | QUO | QUO1-add-quote | 补原文引文块 |
| 68 | 4 | QUO | QUO2-add-pn-citations | 补 PN 行内引注 |
| 69 | 4 | QUO | QUO22-assertion-pn-density-fix | 断言PN密度修复 |
| 70 | 4 | QUO | QUO23-inline-pn-assertion-verify | 行内 PN 断言语义核验 |
| 71 | 4 | QUO | QUO6-pn-verify | 核验 PN 引注正确性 |
| 72 | 4 | RCH | RCH2-enrich-grade | 质量升档 |
| 73 | 4 | RCH | RCH8-chapter-overview | 章节概览表建设 |
| 74 | 4 | RCH | RCH9-historical-evaluation-section | 历代评价四段式节 |
| 75 | 4 | SCN | SCN14-premium-quality-matrix | 旗舰页质量评分矩阵 |
| 76 | 4 | SCN | SCN16-cross-project-diff | 跨项目全维度差异分析 |
| 77 | 4 | SCN | SCN23-entity-type-survey | 知识结构摸底：实体类型… |
| 78 | 3 | ADM | ADM2-rfc-implement | 忠实实施一份已 accepted 的 RFC。先做… |
| 79 | 3 | ADM | ADM3-rfc-review | review ADM2 的实施结果是否忠实于… |
| 80 | 3 | AFF | AFF1-person-affiliation-backfill | 人物词条 affiliation 批量推断 |
| 81 | 3 | AFF | AFF4-org-semantic-query-inject | 机构页双向语义查询注… |
| 82 | 3 | APP | APP5-homepage-featured-curation | 首页精选卡片管理 |
| 83 | 3 | BLK | BLK10-bulk-person-init | 人名对照表驱动批量人… |
| 84 | 3 | BLK | BLK5-batch-from-datasource | 结构化数据源批量建页 |
| 85 | 3 | BLK | BLK6-external-link-migrate | 外部链接批量迁移为 wikilink |
| 86 | 3 | CRR | CRR5-entity-taxonomy-audit | 实体分类体系反思审计 |
| 87 | 3 | EVT | EVT1-event-extract | 事件识别与提取——从古籍… |
| 88 | 3 | EVV | EVV3-schema-field-evolve | Schema 字段演化 |
| 89 | 3 | FIX | FIX11-compound-wikilink-merge | 复合词 Wikilink 合并修复 |
| 90 | 3 | FIX | FIX15-frontmatter-wikilink-repair | Frontmatter 纯文本字段 Wikilink 污染修复 |
| 91 | 3 | FIX | FIX16-wikilink-false-positive-purge | 自动链接化误链批量清… |
| 92 | 3 | FIX | FIX19-type-evolution | 类型体系演进式治理 |
| 93 | 3 | FIX | FIX5-audit-repair-queue | 内容损失扫描 |
| 94 | 3 | HKP | HKP14-pn-placement-fix | PN 位置修复 |
| 95 | 3 | HKP | HKP2-enrich-stub | 存根补内容（内务版） |
| 96 | 3 | HKP | HKP27-publish | 发布 Wiki |
| 97 | 3 | HKP | HKP33-queue-cleanup | 队列过期条目清理 |
| 98 | 3 | HKP | HKP34-high-citation-enrich | 高引用页面并发深化 |
| 99 | 3 | HKP | HKP35-orphan-pn-merge | 孤独 PN 行合并修复 |
| 100 | 3 | HKP | HKP39-butler-task-diversity | Butler 任务类型多样性修复 |
| 101 | 3 | HKP | HKP40-batch-fix-3phase | 批量质量问题三阶段修… |
| 102 | 3 | HKP | HKP44-multi-instance-lock | 多实例页面级锁管理 |
| 103 | 3 | HKP | HKP45-stale-lock-cleanup | 孤立锁清理与补录 |
| 104 | 3 | HKP | HKP7-add-section | 补必要节 |
| 105 | 3 | IMG | IMG10-find-fig-by-context | 基于图注+上下文寻找配… |
| 106 | 3 | IMG | IMG2-fetch-book-cover | 获取书籍封面 |
| 107 | 3 | IMG | IMG4-design-svg | 为页面设计 SVG 配图 |
| 108 | 3 | IMG | IMG8-batch-image-quality | 批量插图质量修复 |
| 109 | 3 | LNK | LNK13-wikilink-bonding | Wikilink 词边界审计修复 |
| 110 | 3 | LNK | LNK8-add-related | 补相关词条节 |
| 111 | 3 | LNK | LNK9-cross-link | 互链 |
| 112 | 3 | LNT | LNT1-paragraph-format-lint | 段落格式质量检查 |
| 113 | 3 | LNT | LNT15-block-format-lint | `:::` 区块格式统一 lint |
| 114 | 3 | LNT | LNT3-frontmatter-integrity | Frontmatter 结构完整性检查 |
| 115 | 3 | MTD | MTD1-create-skill | 创建方法论页 |
| 116 | 3 | MTD | MTD4-practice-distill | 实践知识持续沉淀 |
| 117 | 3 | NER | NER1-person-disambig | 人名消歧——处理古籍中同… |
| 118 | 3 | NEW | NEW10-entity-ontology-build | 实体分类本体构建（迭代… |
| 119 | 3 | NEW | NEW17-ruler-list-page | 政权君主列表页构建 |
| 120 | 3 | NEW | NEW27-timeline-page-build | 技术领域发展时间线页… |
| 121 | 3 | ONT | ONT1-entity-to-class | 实体→本体升格——将已分类… |
| 122 | 3 | PRE | PRE15-image-qa | 语料图片质量检查 |
| 123 | 3 | PRE | PRE20-build-pn-source | 构建 PN 统一检索源 |
| 124 | 3 | PRE | PRE21-corpus-final-format-qa | 对语料终稿（doc_final.md）执行 9 维全自… |
| 125 | 3 | PRE | PRE5-schema-migrate | Schema 版本迁移 |
| 126 | 3 | PRJ | PRJ3-changelog-maintain | CHANGELOG维护——编写和维护CHANGELOG文档，记… |
| 127 | 3 | PRJ | PRJ8-law-update | 安全更新 wiki 本地法律（LAW.md）——定义… |
| 128 | 3 | QLT | QLT7-list-page-gap | 列表页成员缺口检测 |
| 129 | 3 | QLT | QLT9-editorial-quality-gate | 编辑质量治理/废话检测 |
| 130 | 3 | QUO | QUO11-poem-prophecy | 诗词谶语与应验标注 |
| 131 | 3 | QUO | QUO21-pn-sentence-alignment-check | PN块句子对齐检测 |
| 132 | 3 | QUO | QUO3-add-section | 补主题节 |
| 133 | 3 | QUO | QUO4-enrich-original-quote | 总结式 PN 升级为原文引文 |
| 134 | 3 | QUO | QUO5-poem-annotate | 诗词注析 |
| 135 | 3 | QUO | QUO9-empty-bracket-repair | 空括号引文修复 |
| 136 | 3 | RCH | RCH4-multi-perspective | 多视角深化（他人视角 + 作… |
| 137 | 3 | RCH | RCH7-reading-guide-build | 进阶阅读指南体系构建 |
| 138 | 3 | RFT | RFT1-deduplicate | 去重合并 |
| 139 | 3 | RFT | RFT2-restructure-sections | 章节重组 |
| 140 | 3 | RFT | RFT3-segment-paragraphs | 章节长段落语义切分 |
| 141 | 3 | RFT | RFT5-type-system-reclassify | 类型体系扩展与批量迁… |
| 142 | 3 | RHT | RHT1-idiom-annotation | 成语/修辞标注 |
| 143 | 3 | SCN | SCN10-category-exhaustive-discover | 分类穷举式词条发现 |
| 144 | 3 | SCN | SCN11-corpus-coverage-quantify | 语料覆盖率量化 |
| 145 | 3 | SCN | SCN12-volume-scan-discover | 逐卷系统扫描补全词条 |
| 146 | 3 | SCN | SCN13-theme-batch-discover | 主题域穷举式批量发现 |
| 147 | 3 | SCN | SCN18-hidden-gem-discovery | 隐藏宝藏内容发现 |
| 148 | 3 | SCN | SCN19-zero-revision-discovery | 零修订页面检测 |
| 149 | 3 | SCN | SCN26-entity-insight-generate | 实体关联洞察生成 |
| 150 | 3 | SCN | SCN5-person-coverage-scan | 人物未收录内容普查 |
| 151 | 3 | SCN | SCN6-source-quality-gate | 入队前数据源质量门 |
| 152 | 3 | SCN | SCN7-wanted-pages-scan | 红链频率扫描（WantedPages） |
| 153 | 2 | ADM | ADM6-rfc-submission-audit | 核验各 wiki ref/rfc/ 目录下的 RFC 文件是… |
| 154 | 2 | AFF | AFF2-reference-affiliation-infer | 参考文献 affiliation 五层推断 |
| 155 | 2 | AFF | AFF3-affiliation-error-repair | affiliation 字段错误模式修复 |
| 156 | 2 | BLK | BLK1-wiki-import | 外部百科导入 |
| 157 | 2 | BLK | BLK8-reference-batch-create | 参考文献批量建页 |
| 158 | 2 | BLK | BLK9-book-paper-tag-classify | 参考文献书/论文标签批… |
| 159 | 2 | CHK | CHK10-content-truthfulness-sampling | 维基内容真实性随机抽… |
| 160 | 2 | CHK | CHK12-chapter-integrity-check | Phase 4 章节导入后执行章节完… |
| 161 | 2 | CHK | CHK13-deploy-verify | wiki 部署验证（D01–D07）：章节完整性、配… |
| 162 | 2 | CHK | CHK14-zero-pn-detect | 扫描 wiki pages 中所有非章节/非前… |
| 163 | 2 | CHK | CHK2-reference-page-checklist | 参考文献词条质量核查 |
| 164 | 2 | CHK | CHK3-content-boundary-audit | 内容边界/原创范围审计 |
| 165 | 2 | CHK | CHK4-exhaustive-coverage-verify | 穷举覆盖验证 |
| 166 | 2 | CHK | CHK8-citation-validity | 引用合法性核验 |
| 167 | 2 | CHK | CHK9-edit-trail-verify | 编辑足迹核验 |
| 168 | 2 | COR | COR1-text-integrity-lint | 标注文本完整性验证——确… |
| 169 | 2 | COR | COR8-annotation-symbol-lint | 标注符号合规检查——确保… |
| 170 | 2 | COR | COR9-offline-citation-integrity | 离线引文真实性检测 |
| 171 | 2 | CRR | CRR3-entity-boundary-repair | 实体边界错误综合反思 |
| 172 | 2 | EVV | EVV4-taxonomy-decompose | 类型分类体系审计与分… |
| 173 | 2 | FIX | FIX1-restore-lost-section | 恢复丢失节 |
| 174 | 2 | FIX | FIX13-office-table-duplicate-scan | 官职历任表重复/伪标题… |
| 175 | 2 | FIX | FIX14-bibtex-wikilink-repair | BibTeX 块内 Wikilink 污染修复 |
| 176 | 2 | FIX | FIX17-citation-type-audit | 参考文献 citation_type 字段审计修复 |
| 177 | 2 | FIX | FIX18-citation-content-audit | 引文语义级精确审计 |
| 178 | 2 | FIX | FIX2-restore-citation-body | 恢复空洞引文节内容 |
| 179 | 2 | FIX | FIX20-systematic-fix-loop | 批量系统性修复闭环 |
| 180 | 2 | FIX | FIX21-formula-qa | 公式/数学排版 QA |
| 181 | 2 | FIX | FIX3-revert-expand-loss | 恢复 expand 操作导致的内容丢… |
| 182 | 2 | FIX | FIX4-fix-timeline-entry | 修复年表条目错误归属 |
| 183 | 2 | FIX | FIX9-quote-attribution-audit | 引文溯源与归因审计 |
| 184 | 2 | FLD | FLD2-reclassify | 修正类型 |
| 185 | 2 | FLD | FLD3-add-tags | 补标签 |
| 186 | 2 | FLD | FLD5-single-char-disambig | 单字页面消歧义改名 |
| 187 | 2 | FLD | FLD6-character-relation-standardize | 人物关系字段标准化 |
| 188 | 2 | FLD | FLD7-domain-field-backfill | 领域语义字段批量回填 |
| 189 | 2 | FLD | FLD8-office-table-name-audit | 官职历任表人名审计 |
| 190 | 2 | HKP | HKP23-place-map | 地名地图截图 |
| 191 | 2 | HKP | HKP24-war-map | 战役地图截图 |
| 192 | 2 | HKP | HKP3-add-quote | 补引文（内务版） |
| 193 | 2 | HKP | HKP38-soft-delete | 页面软删除 |
| 194 | 2 | HKP | HKP41-deferred-items-tracking | 待审查清单跨轮追踪 |
| 195 | 2 | HKP | HKP47-frontmatter-validation | Frontmatter 字段校验 |
| 196 | 2 | HKP | HKP48-evaluation-dedup-cache | 评估结果去重缓存 |
| 197 | 2 | IMG | IMG11-image-caption-qa | 对 wiki 页面的 ::: image 块执行六类检… |
| 198 | 2 | IMG | IMG2-gen-image-prompt | 生成配图提示词 |
| 199 | 2 | IMG | IMG3-add-war-map | 添加战役地图 |
| 200 | 2 | IMG | IMG6-extract-corpus-portrait | 从书稿提取人物肖像注… |
| 201 | 2 | KLG | KLG1-granularity-standardize | 知识颗粒度标准化——设计SKU（Standard Knowledge Unit）… |
| 202 | 2 | KLG | KLG2-coverage-gap-analysis | 知识覆盖度缺口分析——评… |
| 203 | 2 | KLG | KLG4-accuracy-evaluate | 正确性评估——设计评估指… |
| 204 | 2 | KLG | KLG5-table-reflective-extract | 表格数据反思迭代提取——… |
| 205 | 2 | KLG | KLG7-content-gap-analysis | 内容缺口智能分析 |
| 206 | 2 | LNK | LNK10-add-redirect | 建重定向页 |
| 207 | 2 | LNK | LNK12-wikilink-integrity | 单词内部 wikilink 检测与修复 |
| 208 | 2 | LNK | LNK14-union-audit | REDIRECT 合并完整性审计 |
| 209 | 2 | LNK | LNK15-alias-namespace-dedup | 别名命名空间去重 |
| 210 | 2 | LNK | LNK17-inline-disambig-note | 行内消歧注注入 |
| 211 | 2 | LNK | LNK19-backlinks-rebuild | 重建反向链接索引 |
| 212 | 2 | LNK | LNK5-high-freq-redirect | 高频断链别名建 REDIRECT |
| 213 | 2 | LNK | LNK6-corpus-volume-wikify | 语料卷页专项 Wikify |
| 214 | 2 | LNK | LNK7-book-title-wikilink | 章节书名/论文名 Wikilink 标注 |
| 215 | 2 | LNT | LNT10-footnote-position-lint | 脚注位置与配对检查 |
| 216 | 2 | LNT | LNT13-annotation-symbol-cleanup | 标注符号清理 |
| 217 | 2 | LNT | LNT14-empty-wikilink-lint | 空 Wikilink 检查与修复 |
| 218 | 2 | LNT | LNT17-alias-conflict-lint | alias 冲突检测与修复——扫描所… |
| 219 | 2 | LNT | LNT5-table-format-lint | Markdown 表格列对齐格式化 |
| 220 | 2 | LNT | LNT6-lint-list-spacing | 列表标记空格修复 |
| 221 | 2 | LNT | LNT7-quote-break-repair | 段首引号碎片修复 |
| 222 | 2 | LNT | LNT9-partial-wikilink-lint | 英文单词内部 wikilink 检查 |
| 223 | 2 | NEW | NEW11-person-group-overview | 人物群体总结页 |
| 224 | 2 | NEW | NEW12-character-taxonomy | 人物多维度精细分类树 |
| 225 | 2 | NEW | NEW13-fictional-tech-page | 虚构科技词条构建 |
| 226 | 2 | NEW | NEW15-dream-round-proposal | 梦境轮次：基因自提案 |
| 227 | 2 | NEW | NEW16-office-page-build | 官职历任者词条构建 |
| 228 | 2 | NEW | NEW18-year-page | 历史年份词条批量构建 |
| 229 | 2 | NEW | NEW20-idiom-page | 成语/典故词条专项构建 |
| 230 | 2 | NEW | NEW21-reign-era-page | 年号词条批量建页 |
| 231 | 2 | NEW | NEW22-historical-quote-page | 历史名句词条构建 |
| 232 | 2 | NEW | NEW24-organization-page-build | AI机构词条建设 |
| 233 | 2 | NEW | NEW25-concept-page-build | 技术概念词条标准化建… |
| 234 | 2 | NEW | NEW26-year-page-build | AI史年份词条建设 |
| 235 | 2 | NEW | NEW28-country-page-build | 国家索引页建设 |
| 236 | 2 | NEW | NEW30-field-batch-populate | 实体字段批量参数化回… |
| 237 | 2 | NEW | NEW31-science-reality-bridge | 科学现实桥接 |
| 238 | 2 | NEW | NEW32-social-fabric-synthesis | 社会风貌综合页面构建 |
| 239 | 2 | NEW | NEW33-regime-page-build | 政权页面构建 |
| 240 | 2 | NEW | NEW34-static-category-build | 静态分类索引页 |
| 241 | 2 | NEW | NEW8-quote-page | 独立金句词条页 |
| 242 | 2 | NEW | NEW9-era-page | 纪元页面构建 |
| 243 | 2 | ONT | ONT2-bottom-up-taxonomy | Bottom-Up概念分类树构建——从实例… |
| 244 | 2 | PRE | PRE10-dialogue-visual-format | 对话/引文视觉格式标准… |
| 245 | 2 | PRE | PRE12-normalize-pandoc-spans | Pandoc span 规范化 |
| 246 | 2 | PRE | PRE17-pdf-dual-extract | PDF 双路径提取 |
| 247 | 2 | PRE | PRE18-heading-structure-rebuild | 标题层级重建 |
| 248 | 2 | PRE | PRE4-temporal-anchor | 叙事年份锚定（叙事年→公… |
| 249 | 2 | PRE | PRE8-chapter-semantic-sectioning | 章节语义分节 |
| 250 | 2 | PRE | PRE9M-multi-file-format-qa | 多文件格式一致性扫描——… |
| 251 | 2 | PRJ | PRJ1-issue-track | Issue管理——建立7类Issue分类体系（bug/feature/enhancement/refactor/docs/research/other），跟… |
| 252 | 2 | PRJ | PRJ2-git-version-control | Git版本管理规范——实施原子… |
| 253 | 2 | PRJ | PRJ5-skill-engineering | Skill工程化——将工作经验提炼… |
| 254 | 2 | QLT | QLT11-editorial-fluff-detection | 废话三类检测 |
| 255 | 2 | QLT | QLT12-random-sample-diagnosis | 随机抽样诊断 |
| 256 | 2 | QLT | QLT4-stub-triage | 存根优先级排序 |
| 257 | 2 | QRY | QRY1-group-by-query-refactor | 统计页 group_by query 改造 |
| 258 | 2 | QRY | QRY2-query-page-create | 新建 Query 聚合页 |
| 259 | 2 | QUO | QUO12-poly-genres-annotate | 多文体韵文差异化注析 |
| 260 | 2 | QUO | QUO13-gloss-citation | 传统注疏引文标注 |
| 261 | 2 | QUO | QUO14-textual-criticism | 引文版本来源标注 |
| 262 | 2 | QUO | QUO15-poet-signature | 诗人风格与人物性格映… |
| 263 | 2 | QUO | QUO16-cross-volume-pn-arc | 跨卷PN引文弧线规划 |
| 264 | 2 | QUO | QUO17-full-prose-citation | 整篇散文/诏令全文引用 |
| 265 | 2 | QUO | QUO18-foreshadowing-track | 伏笔/互见发现标注 |
| 266 | 2 | QUO | QUO19-genre-deep-annotation | 特殊文体深度解析 |
| 267 | 2 | QUO | QUO20-entity-citation-search | 实体引文检索 |
| 268 | 2 | QUO | QUO8-citation-relevance-audit | 引文相关性逐页审查 |
| 269 | 2 | RCH | RCH3-add-explanation | 新增通俗解释节 |
| 270 | 2 | RCH | RCH5-thematic-synthesis | 对主题的每个维度分别… |
| 271 | 2 | RCH | RCH6-reference-page-enrich | 参考文献词条标准化升… |
| 272 | 2 | REL | REL1-event-relation-discover | 事件关系发现——识别已提… |
| 273 | 2 | REL | REL4-spo-triple-extract | 原子事实SPO抽取——从古籍文… |
| 274 | 2 | RFT | RFT4-chapter-cross-link | 章节互见法增强 |
| 275 | 2 | RFT | RFT6-concept-taxonomy-decompose | RFT6 已迁移 |
| 276 | 2 | RFT | RFT7-year-page-dedup | 年份页三层冗余清理 |
| 277 | 2 | RSN | RSN1-birth-death-infer | 人物生卒年推断——基于古… |
| 278 | 2 | RSN | RSN3-contradiction-detect | 矛盾/反常检测——批量扫描… |
| 279 | 2 | SCN | SCN17-broken-link-domain-filter | 断链领域分类过滤 |
| 280 | 2 | SCN | SCN20-chapter-scan-progress | 逐章扫描进度追踪 |
| 281 | 2 | SCN | SCN22-entity-scan-pipeline | 多类型实体全量扫描管… |
| 282 | 2 | SCN | SCN24-coverage-scan | 语料覆盖扫描 |
| 283 | 2 | SCN | SCN27-type-pilot-build | 类型 Pilot 批量建页 |
| 284 | 2 | SCN | SCN3-scene-scan | 叙事关键场景扫描 |
| 285 | 2 | SCN | SCN4-skill-discover | 方法论发现 |
| 286 | 2 | SCN | SCN8-thematic-catalog | 主题分组语义扫描 |
| 287 | 2 | STC | STC1-verse-block-detect | 语义区块与韵文检测——识… |
| 288 | 1 | APP | APP1-syntax-highlight-render | 语法高亮渲染——将标注文… |
| 289 | 1 | APP | APP2-kb-gamify | 知识库游戏化——将知识库… |
| 290 | 1 | APP | APP3-personalized-reader | 个性化阅读配置——为阅读… |
| 291 | 1 | APP | APP4-semantic-explorer | 语义搜索探索——基于知识… |
| 292 | 1 | BLK | BLK7-ext-person-import | 外延引用人物建页 |
| 293 | 1 | CMT | CMT1-commit | 请使用 ADM4-commit.md |
| 294 | 1 | COR | COR2-multi-version-collation | 多版本互校——对照多个权… |
| 295 | 1 | COR | COR3-table-collation | 表格校勘——年表/世家类章… |
| 296 | 1 | COR | COR4-phonetic-annotate | 正音与拼音标注——为古籍… |
| 297 | 1 | COR | COR5-orthography-convert | 繁简体/异体字处理——古籍… |
| 298 | 1 | COR | COR6-punctuation-collation | 句读和标点校勘——古籍断… |
| 299 | 1 | COR | COR7-classical-translate | 文言白话翻译——将古籍文… |
| 300 | 1 | CRR | CRR1-chapter-entity-reflection | 按章实体标注反思 |
| 301 | 1 | CRR | CRR2-cross-type-entity-migration | 跨类型实体迁移 |
| 302 | 1 | CRR | CRR4-type-internal-multround-reflection | 按类型多轮反思纠错 |
| 303 | 1 | EVT | EVT2-table-event-process | 十表专用事件处理——从古… |
| 304 | 1 | EVT | EVT3-event-date-review | 事件年代审查——Agent驱动的年… |
| 305 | 1 | EVT | EVT4-verb-predicate-extract | 动词标注/谓词提取——从古… |
| 306 | 1 | EVV | EVV2-skeleton-synthesize | 骨架合成与更新 |
| 307 | 1 | FIX | FIX22-git-lost-found-extract | Git 丢失 blob 救援 |
| 308 | 1 | FIX | FIX23-bracket-removal-repair | 【】括号去除修复 |
| 309 | 1 | FIX | FIX25-section-position-repair | 古籍分节位置修复 |
| 310 | 1 | FLD | FLD4-books-field | 补出场书册字段 |
| 311 | 1 | FLD | FLD9-query-field-normalize | QRY2 前置字段批量归一化 |
| 312 | 1 | HKP | HKP49-cleanup-orphan-files | 孤立文件清理 |
| 313 | 1 | IMG | IMG12-favicon-generate | 从 Wiki 品牌色生成 Favicon |
| 314 | 1 | IMG | IMG5-fetch-book-cover | 书封图片获取注入 |
| 315 | 1 | IMG | IMG7-batch-fetch-portrait | Wikimedia 人物肖像批量获取 |
| 316 | 1 | IMG | IMG9-historical-map | 历史地图裁切 |
| 317 | 1 | KLG | KLG3-token-cost-optimize | Token成本优化——分析LLM成本结构，… |
| 318 | 1 | KLG | KLG6-confidence-calibrate | 置信度函数标定——设计通… |
| 319 | 1 | LNK | LNK18-create-missing-redirects | 缺失页面重定向创建 |
| 320 | 1 | LNK | LNK4-disambig-link-fix | 消歧义驱动的断链修复 |
| 321 | 1 | LNT | LNT16-bucket-structure-lint | pages/history 分桶结构检查与修复 |
| 322 | 1 | LNT | LNT4-html-quality-lint | HTML 质量检查 |
| 323 | 1 | LNT | LNT8-classical-format-lint | 古籍格式专项检查 |
| 324 | 1 | MEA | MEA1-coverage-statistics | Wiki 内容覆盖度统计 |
| 325 | 1 | MEA | MEA4-knowledge-k-metric | Wiki 知识量 K 值快照计算 |
| 326 | 1 | NER | NER2-render-publish | 实体标注渲染与发布——将… |
| 327 | 1 | NER | NER3-time-entity-disambig | 时间实体消歧——将古籍中… |
| 328 | 1 | NER | NER4-place-classify | 地名二级分类——为古籍地… |
| 329 | 1 | NER | NER5-official-classify | 官职二级分类——为古籍官… |
| 330 | 1 | NER | NER6-person-classify | 人物二级分类——为古籍人… |
| 331 | 1 | NER | NER7-state-classify | 邦国二级分类——为古籍中… |
| 332 | 1 | NEW | NEW35-fictional-chronology-build | 虚构纪元年表构建 |
| 333 | 1 | NEW | NEW5-poem-batch-create | 批量诗词页面建页 |
| 334 | 1 | PRE | PRE11-entity-annotation-pipeline | 实体标注五阶段流水线 |
| 335 | 1 | PRE | PRE19-epub-to-txt | epub 语料文本提取 |
| 336 | 1 | PRJ | PRJ4-file-org-standardize | 文件组织规范——定义和维… |
| 337 | 1 | PRJ | PRJ6-cost-time-track | 成本与时间统计——统计Token消… |
| 338 | 1 | QLT | QLT10-quality-assessment-7d | 7 维质量评分 |
| 339 | 1 | QRY | QRY3-query-block-lint | query 块完整性与语法检查 |
| 340 | 1 | QUO | QUO24-pn-accuracy-audit | PN 引文准确性审计 |
| 341 | 1 | REL | REL2-entity-relation-build | 实体关系构建——构建非人… |
| 342 | 1 | REL | REL3-person-relation-build | 人物关系构建——从古籍中… |
| 343 | 1 | REL | REL5-war-event-identify | 战争事件专项识别——从古… |
| 344 | 1 | RFT | RFT10-dedup-wiki-pages | 页面去重合并 |
| 345 | 1 | RFT | RFT9-narrative-restructure | 段落/叙事逻辑深度重组 |
| 346 | 1 | RSN | RSN2-surname-reason | 姓氏推理——先秦人物姓/氏… |
| 347 | 1 | RSN | RSN4-source-trace | 史源溯源推理——追溯史料… |
| 348 | 1 | RSN | RSN5-fact-credibility | 事实可信度评估——运用七… |
| 349 | 1 | SAF | SAF1-project-safety-settings | 新项目安全配置 |
| 350 | 1 | SCN | SCN21-idiom-discover | 语料成语系统性发现 |
| 351 | 1 | SCN | SCN25-scene-discover | 名场面事件发现 |
| 352 | 1 | SCN | SCN9-external-wiki-gap | 外部 Wiki 对比缺口分析 |
| 353 | 1 | STC | STC2-commentary-align | 注释对齐标注——将古籍注… |
| 354 | 1 | STC | STC3-discourse-relation | 篇章语义关系分析——识别… |
| 355 | 1 | STC | STC4-pos-tag | 词法分析/POS标注——为古籍文… |
| 356 | 1 | STC | STC5-text-metrics | 文本统计——计算古籍文本… |
| 357 | 1 | STC | STC6-table-semantic-analyze | 表格结构语义分析——解析… |
| 358 | 1 | STC | STC7-domain-glossary | 领域词表构建——从古籍中… |
| 359 | 1 | STC | STC8-anaphora-resolve | 指代消解——解析古籍中的… |
| 360 | 1 | THM | THM1-apply-theme | 应用 Wiki 主题配色 |

