---
id: _USAGE
description: Gene 引用次数索引，按全项目引用文件数降序排列
---

# Gene Usage Index

按基因在本项目中（`.md` / `.py` / `.sh`，排除自身/元文件/summary目录）被引用的文件数量降序排列。

引用数 = 项目内直接引用该基因 ID 的文件个数。
仅统计完整 ID 匹配（如 `CHK5-genome-compliance`），避免三字母前缀误报。

共 367 个基因（统计日期：2026-06-04）

自动生成脚本：`wiki/scripts/gen_gene_usage.py`
需更新时执行 `python3 wiki/scripts/gen_gene_usage.py` 即可。

| # | 引用文件数 | 分组 | 基因 ID | 描述 |
|---|-----------|------|---------|------|
| 1 | 24 | NEW | NEW1-create-page | 新建页面 |
| 2 | 15 | SCN | SCN1-discover | 发现词条 |
| 3 | 13 | ADM | ADM4-commit | 定期提交 Wiki 变更 |
| 4 | 11 | QUO | QUO7-pn-format-lint | PN 引注格式检查 |
| 5 | 10 | RCH | RCH1-enrich-content | 内容增补 |
| 6 | 9 | HKP | HKP31-fix-dash-density | 破折号滥用修复 |
| 7 | 8 | FIX | FIX10-pn-format-repair | PN 格式错误批量修复 |
| 8 | 8 | PRE | PRE2-split-long-paragraph | 超长段落语义拆分 |
| 9 | 8 | PRE | PRE6-corpus-linebreak-repair | 语料库 PDF 伪换行修复 |
| 10 | 8 | SRH | SRH1-build-fts-index | 全文索引构建 |
| 11 | 7 | QUO | QUO10-cross-chapter-pn-verify | 跨章 PN 引文一致性核验 |
| 12 | 7 | SCN | SCN28-wanted-discover | 红链与 LLM 词条发现 |
| 13 | 7 | SCN | SCN29-pn-reflect-discover | PN 颗粒度反思发现 |
| 14 | 6 | CHK | CHK1-person-page-checklist | 人物页完成后质量核查 |
| 15 | 6 | FLD | FLD1-update-description | 填写 description |
| 16 | 5 | CHK | CHK7-new-page-system-check | 新页面系统集成核验 |
| 17 | 5 | FIX | FIX12-backfill-revision-history | 批量回填修订历史 |
| 18 | 5 | FIX | FIX24-pn-structure-verify | PN 定义格式与不当赋号检… |
| 19 | 5 | FIX | FIX6-cot-text-repair | 链式推理文字检测与修… |
| 20 | 5 | HKP | HKP62-housekeeping-scan | 全库健康扫描 |
| 21 | 5 | PRE | PRE1-build-sentence-index | 句子库构建 |
| 22 | 5 | PRE | PRE7-chapter-pn-assign | 章节页 PN 段落编号全量标… |
| 23 | 5 | PRE | PRE9-corpus-ocr-qa | 语料 OCR 质量保证 |
| 24 | 5 | SCN | SCN2-chapter-scan | 章节精读扫描 |
| 25 | 4 | ADM | ADM1-rfc-evaluate | 巡检 memex GitHub issues 中待评审的 RFC，逐一按… |
| 26 | 4 | ADM | ADM2-rfc-implement | 忠实实施一份已 accepted 的 RFC。先做… |
| 27 | 4 | ADM | ADM5-serial-exec | ADM5: 串行执行器 |
| 28 | 4 | BLK | BLK3-wikilink-pass | 增量自动链接化 |
| 29 | 4 | BLK | BLK4-semantic-wikilink-pass | 语义实体链接化 |
| 30 | 4 | COR | COR10-ocr-character-repair | 对扫描版 PDF 提取的中文语… |
| 31 | 4 | EVV | EVV5-type-pilot-reflect | 单批次 Pilot 反思与模板迭代 |
| 32 | 4 | EVV | EVV6-type-template-meta-reflect | 类型模板元反思 |
| 33 | 4 | FIX | FIX8-type-field-audit | 页面类型字段系统性审… |
| 34 | 4 | IMG | IMG1-fetch-image | 获取配图 |
| 35 | 4 | LNK | LNK1-stub | 建存根 |
| 36 | 4 | LNK | LNK2-fix-links | 修复断链 |
| 37 | 4 | NEW | NEW19-homonym-disambig | 历史人物同名消歧义规… |
| 38 | 4 | PRE | PRE22-corpus-pre-lint | 语料预检查（PN 分配前置） |
| 39 | 4 | QLT | QLT6-size-loss-detection | 字数损失危机检测 |
| 40 | 4 | RCH | RCH2-enrich-grade | 质量升档 |
| 41 | 4 | RUL | RUL1-annotation-error-to-rule | 标注错误→规则反向积累 |
| 42 | 3 | BLK | BLK2-wikify-chapters | 章节原文批量链接化 |
| 43 | 3 | CHK | CHK11-homepage-deploy-check | 首页/部署可访问性标准… |
| 44 | 3 | CHK | CHK5-genome-compliance | 基因组合规检查 |
| 45 | 3 | CHK | CHK6-wiki-page-compliance | Wiki 页面全量合规检查 |
| 46 | 3 | EVV | EVV1-page-schema-reflection | 页面 schema 反思 |
| 47 | 3 | EVV | EVV8-type-evolution | 类型体系演进式治理 |
| 48 | 3 | FIX | FIX26-pn-index-repair | PN 索引与父子关系完整性… |
| 49 | 3 | HKP | HKP13-format-check | 基础格式修复 |
| 50 | 3 | HKP | HKP20-list-update | 列表页同步更新 |
| 51 | 3 | HKP | HKP22-page-format-check | 基础格式巡检 |
| 52 | 3 | LNK | LNK11-see-also | 详细参见增补 |
| 53 | 3 | LNK | LNK16-cross-project-skill-port | 跨项目技能移植 |
| 54 | 3 | LNK | LNK3-add-alias | 加别名 |
| 55 | 3 | LNT | LNT11-footnote-completeness | 脚注完整性验证 |
| 56 | 3 | LNT | LNT12-non-latin-ocr | 非拉丁字符 OCR 核验 |
| 57 | 3 | LNT | LNT2-punctuation-format-lint | 标点格式质量检查 |
| 58 | 3 | MEA | MEA2-pn-coverage-mapping | PN 全覆盖映射 |
| 59 | 3 | MEA | MEA3-pn-gap-priority | PN 缺口优先级分析 |
| 60 | 3 | MTD | MTD3-page-schema-template | 页面细分类型图式反思… |
| 61 | 3 | NEW | NEW14-category-index-build | 分类索引页构建 |
| 62 | 3 | PRE | PRE13-normalize-fig-blocks | 图注语义块规范化 |
| 63 | 3 | PRE | PRE14-normalize-table-blocks | 表格语义块规范化 |
| 64 | 3 | PRE | PRE16-image-table-transcription | 图片即表格转录 |
| 65 | 3 | PRJ | PRJ7-build-dist | 构建引擎 CDN bundle——运行 dist_build.sh，验证产物… |
| 66 | 3 | QLT | QLT1-quality-audit | 随机质量抽查 |
| 67 | 3 | QUO | QUO1-add-quote | 补原文引文块 |
| 68 | 3 | QUO | QUO2-add-pn-citations | 补 PN 行内引注 |
| 69 | 3 | QUO | QUO22-assertion-pn-density-fix | 断言PN密度修复 |
| 70 | 3 | QUO | QUO23-inline-pn-assertion-verify | 行内 PN 断言语义核验 |
| 71 | 3 | QUO | QUO6-pn-verify | 核验 PN 引注正确性 |
| 72 | 3 | RCH | RCH9-historical-evaluation-section | 历代评价四段式节 |
| 73 | 3 | SCN | SCN14-premium-quality-matrix | 旗舰页质量评分矩阵 |
| 74 | 3 | SCN | SCN16-cross-project-diff | 跨项目全维度差异分析 |
| 75 | 3 | SCN | SCN19-zero-revision-discovery | 零修订页面检测 |
| 76 | 3 | SCN | SCN23-entity-type-survey | 知识结构摸底：实体类型… |
| 77 | 3 | SCN | SCN7-wanted-pages-scan | 红链频率扫描（WantedPages） |
| 78 | 2 | ADM | ADM3-rfc-review | review ADM2 的实施结果是否忠实于… |
| 79 | 2 | ADM | ADM6-rfc-submission-audit | 核验各 wiki ref/rfc/ 目录下的 RFC 文件是… |
| 80 | 2 | AFF | AFF1-person-affiliation-backfill | 人物词条 affiliation 批量推断 |
| 81 | 2 | AFF | AFF4-org-semantic-query-inject | 机构页双向语义查询注… |
| 82 | 2 | APP | APP5-homepage-featured-curation | 首页精选卡片管理 |
| 83 | 2 | BLK | BLK10-bulk-person-init | 人名对照表驱动批量人… |
| 84 | 2 | BLK | BLK5-batch-from-datasource | 结构化数据源批量建页 |
| 85 | 2 | BLK | BLK6-external-link-migrate | 外部链接批量迁移为 wikilink |
| 86 | 2 | CHK | CHK14-zero-pn-detect | 扫描 wiki pages 中所有非章节/非前… |
| 87 | 2 | CRR | CRR5-entity-taxonomy-audit | 实体分类体系反思审计 |
| 88 | 2 | EVT | EVT1-event-extract | 事件识别与提取——从古籍… |
| 89 | 2 | EVV | EVV3-schema-field-evolve | Schema 字段演化 |
| 90 | 2 | FIX | FIX11-compound-wikilink-merge | 复合词 Wikilink 合并修复 |
| 91 | 2 | FIX | FIX15-frontmatter-wikilink-repair | Frontmatter 纯文本字段 Wikilink 污染修复 |
| 92 | 2 | FIX | FIX16-wikilink-false-positive-purge | 自动链接化误链批量清… |
| 93 | 2 | FIX | FIX27-mtime-incremental-backfill | 基于文件 mtime 的增量修订回… |
| 94 | 2 | FIX | FIX5-audit-repair-queue | 内容损失扫描 |
| 95 | 2 | HKP | HKP14-pn-placement-fix | PN 位置修复 |
| 96 | 2 | HKP | HKP2-enrich-stub | 存根补内容（内务版） |
| 97 | 2 | HKP | HKP27-publish | 发布 Wiki |
| 98 | 2 | HKP | HKP33-queue-cleanup | 队列过期条目清理 |
| 99 | 2 | HKP | HKP34-high-citation-enrich | 高引用页面并发深化 |
| 100 | 2 | HKP | HKP35-orphan-pn-merge | 孤独 PN 行合并修复 |
| 101 | 2 | HKP | HKP39-butler-task-diversity | Butler 任务类型多样性修复 |
| 102 | 2 | HKP | HKP40-batch-fix-3phase | 批量质量问题三阶段修… |
| 103 | 2 | HKP | HKP44-multi-instance-lock | 多实例页面级锁管理 |
| 104 | 2 | HKP | HKP45-stale-lock-cleanup | 孤立锁清理与补录 |
| 105 | 2 | HKP | HKP7-add-section | 补必要节 |
| 106 | 2 | IMG | IMG10-find-fig-by-context | 基于图注+上下文寻找配… |
| 107 | 2 | IMG | IMG2-fetch-book-cover | 获取书籍封面 |
| 108 | 2 | IMG | IMG4-design-svg | 为页面设计 SVG 配图 |
| 109 | 2 | IMG | IMG8-batch-image-quality | 批量插图质量修复 |
| 110 | 2 | LNK | LNK13-wikilink-bonding | Wikilink 词边界审计修复 |
| 111 | 2 | LNK | LNK8-add-related | 补相关词条节 |
| 112 | 2 | LNK | LNK9-cross-link | 互链 |
| 113 | 2 | LNT | LNT1-paragraph-format-lint | 段落格式质量检查 |
| 114 | 2 | LNT | LNT15-block-format-lint | `:::` 区块格式统一 lint |
| 115 | 2 | LNT | LNT3-frontmatter-integrity | Frontmatter 结构完整性检查 |
| 116 | 2 | MTD | MTD1-create-skill | 创建方法论页 |
| 117 | 2 | MTD | MTD4-practice-distill | 实践知识持续沉淀 |
| 118 | 2 | NER | NER1-person-disambig | 人名消歧——处理古籍中同… |
| 119 | 2 | NEW | NEW10-entity-ontology-build | 实体分类本体构建（迭代… |
| 120 | 2 | NEW | NEW17-ruler-list-page | 政权君主列表页构建 |
| 121 | 2 | NEW | NEW27-timeline-page-build | 技术领域发展时间线页… |
| 122 | 2 | ONT | ONT1-entity-to-class | 实体→本体升格——将已分类… |
| 123 | 2 | ONT | ONT3-type-classify | 兜底类型判定 |
| 124 | 2 | PRE | PRE15-image-qa | 语料图片质量检查 |
| 125 | 2 | PRE | PRE18-heading-structure-rebuild | 标题层级重建 |
| 126 | 2 | PRE | PRE20-build-pn-source | 构建 PN 统一检索源 |
| 127 | 2 | PRE | PRE21-corpus-final-format-qa | 对语料终稿（doc_final.md）执行 9 维全自… |
| 128 | 2 | PRE | PRE3-entity-count-aggregate | 实体出现次数三层聚合… |
| 129 | 2 | PRE | PRE5-schema-migrate | Schema 版本迁移 |
| 130 | 2 | PRJ | PRJ3-changelog-maintain | CHANGELOG维护——编写和维护CHANGELOG文档，记… |
| 131 | 2 | PRJ | PRJ8-law-update | 安全更新 wiki 本地法律（LAW.md）——定义… |
| 132 | 2 | QLT | QLT7-list-page-gap | 列表页成员缺口检测 |
| 133 | 2 | QLT | QLT9-editorial-quality-gate | 编辑质量治理/废话检测 |
| 134 | 2 | QUO | QUO11-poem-prophecy | 诗词谶语与应验标注 |
| 135 | 2 | QUO | QUO21-pn-sentence-alignment-check | PN块句子对齐检测 |
| 136 | 2 | QUO | QUO3-add-section | 补主题节 |
| 137 | 2 | QUO | QUO4-enrich-original-quote | 总结式 PN 升级为原文引文 |
| 138 | 2 | QUO | QUO5-poem-annotate | 诗词注析 |
| 139 | 2 | QUO | QUO9-empty-bracket-repair | 空括号引文修复 |
| 140 | 2 | RCH | RCH4-multi-perspective | 多视角深化（他人视角 + 作… |
| 141 | 2 | RCH | RCH8-chapter-overview | 章节概览表建设 |
| 142 | 2 | RFT | RFT1-deduplicate | 去重合并 |
| 143 | 2 | RFT | RFT2-restructure-sections | 章节重组 |
| 144 | 2 | RFT | RFT3-segment-paragraphs | 章节长段落语义切分 |
| 145 | 2 | RHT | RHT1-idiom-annotation | 成语/修辞标注 |
| 146 | 2 | SCN | SCN10-category-exhaustive-discover | 分类穷举式词条发现 |
| 147 | 2 | SCN | SCN11-corpus-coverage-quantify | 语料覆盖率量化 |
| 148 | 2 | SCN | SCN12-volume-scan-discover | 逐卷系统扫描补全词条 |
| 149 | 2 | SCN | SCN13-theme-batch-discover | 主题域穷举式批量发现 |
| 150 | 2 | SCN | SCN18-hidden-gem-discovery | 隐藏宝藏内容发现 |
| 151 | 2 | SCN | SCN26-entity-insight-generate | 实体关联洞察生成 |
| 152 | 2 | SCN | SCN27-type-pilot-build | 类型 Pilot 批量建页 |
| 153 | 2 | SCN | SCN30-chapter-entity-scan | 从章节正文发现缺页实… |
| 154 | 2 | SCN | SCN5-person-coverage-scan | 人物未收录内容普查 |
| 155 | 2 | SCN | SCN6-source-quality-gate | 入队前数据源质量门 |
| 156 | 1 | AFF | AFF2-reference-affiliation-infer | 参考文献 affiliation 五层推断 |
| 157 | 1 | AFF | AFF3-affiliation-error-repair | affiliation 字段错误模式修复 |
| 158 | 1 | BLK | BLK1-wiki-import | 外部百科导入 |
| 159 | 1 | BLK | BLK8-reference-batch-create | 参考文献批量建页 |
| 160 | 1 | BLK | BLK9-book-paper-tag-classify | 参考文献书/论文标签批… |
| 161 | 1 | CHK | CHK10-content-truthfulness-sampling | 维基内容真实性随机抽… |
| 162 | 1 | CHK | CHK12-chapter-integrity-check | Phase 4 章节导入后执行章节完… |
| 163 | 1 | CHK | CHK13-deploy-verify | wiki 部署验证（D01–D07）：章节完整性、配… |
| 164 | 1 | CHK | CHK2-reference-page-checklist | 参考文献词条质量核查 |
| 165 | 1 | CHK | CHK3-content-boundary-audit | 内容边界/原创范围审计 |
| 166 | 1 | CHK | CHK4-exhaustive-coverage-verify | 穷举覆盖验证 |
| 167 | 1 | CHK | CHK8-citation-validity | 引用合法性核验 |
| 168 | 1 | CHK | CHK9-edit-trail-verify | 编辑足迹核验 |
| 169 | 1 | COR | COR1-text-integrity-lint | 标注文本完整性验证——确… |
| 170 | 1 | COR | COR8-annotation-symbol-lint | 标注符号合规检查——确保… |
| 171 | 1 | COR | COR9-offline-citation-integrity | 离线引文真实性检测 |
| 172 | 1 | CRR | CRR3-entity-boundary-repair | 实体边界错误综合反思 |
| 173 | 1 | DSG | DSG1-hero-svg-design | 为 wiki 首页 Hero 区域设计并实现… |
| 174 | 1 | DSG | DSG2-apply-theme | 应用 Wiki 主题配色 |
| 175 | 1 | EVV | EVV4-taxonomy-decompose | 类型分类体系审计与分… |
| 176 | 1 | EVV | EVV7-type-fission-reflect | 大型 type 裂变反思 |
| 177 | 1 | FIX | FIX1-restore-lost-section | 恢复丢失节 |
| 178 | 1 | FIX | FIX13-office-table-duplicate-scan | 官职历任表重复/伪标题… |
| 179 | 1 | FIX | FIX14-bibtex-wikilink-repair | BibTeX 块内 Wikilink 污染修复 |
| 180 | 1 | FIX | FIX17-citation-type-audit | 参考文献 citation_type 字段审计修复 |
| 181 | 1 | FIX | FIX18-citation-content-audit | 引文语义级精确审计 |
| 182 | 1 | FIX | FIX2-restore-citation-body | 恢复空洞引文节内容 |
| 183 | 1 | FIX | FIX20-systematic-fix-loop | 批量系统性修复闭环 |
| 184 | 1 | FIX | FIX21-formula-qa | 公式/数学排版 QA |
| 185 | 1 | FIX | FIX3-revert-expand-loss | 恢复 expand 操作导致的内容丢… |
| 186 | 1 | FIX | FIX4-fix-timeline-entry | 修复年表条目错误归属 |
| 187 | 1 | FIX | FIX9-quote-attribution-audit | 引文溯源与归因审计 |
| 188 | 1 | FLD | FLD2-reclassify | 修正类型 |
| 189 | 1 | FLD | FLD3-add-tags | 补标签 |
| 190 | 1 | FLD | FLD5-single-char-disambig | 单字页面消歧义改名 |
| 191 | 1 | FLD | FLD6-character-relation-standardize | 人物关系字段标准化 |
| 192 | 1 | FLD | FLD7-domain-field-backfill | 领域语义字段批量回填 |
| 193 | 1 | FLD | FLD8-office-table-name-audit | 官职历任表人名审计 |
| 194 | 1 | FLD | FLD9-query-field-normalize | QRY2 前置字段批量归一化 |
| 195 | 1 | HKP | HKP23-place-map | 地名地图截图 |
| 196 | 1 | HKP | HKP24-war-map | 战役地图截图 |
| 197 | 1 | HKP | HKP3-add-quote | 补引文（内务版） |
| 198 | 1 | HKP | HKP38-soft-delete | 页面软删除 |
| 199 | 1 | HKP | HKP41-deferred-items-tracking | 待审查清单跨轮追踪 |
| 200 | 1 | HKP | HKP47-frontmatter-validation | Frontmatter 字段校验 |
| 201 | 1 | HKP | HKP48-evaluation-dedup-cache | 评估结果去重缓存 |
| 202 | 1 | IMG | IMG11-image-caption-qa | 对 wiki 页面的 ::: image 块执行六类检… |
| 203 | 1 | IMG | IMG2-gen-image-prompt | 生成配图提示词 |
| 204 | 1 | IMG | IMG3-add-war-map | 添加战役地图 |
| 205 | 1 | IMG | IMG6-extract-corpus-portrait | 从书稿提取人物肖像注… |
| 206 | 1 | KLG | KLG1-granularity-standardize | 知识颗粒度标准化——设计SKU（Standard Knowledge Unit）… |
| 207 | 1 | KLG | KLG2-coverage-gap-analysis | 知识覆盖度缺口分析——评… |
| 208 | 1 | KLG | KLG4-accuracy-evaluate | 正确性评估——设计评估指… |
| 209 | 1 | KLG | KLG5-table-reflective-extract | 表格数据反思迭代提取——… |
| 210 | 1 | KLG | KLG7-content-gap-analysis | 内容缺口智能分析 |
| 211 | 1 | LNK | LNK10-add-redirect | 建重定向页 |
| 212 | 1 | LNK | LNK12-wikilink-integrity | 单词内部 wikilink 检测与修复 |
| 213 | 1 | LNK | LNK14-union-audit | REDIRECT 合并完整性审计 |
| 214 | 1 | LNK | LNK15-alias-namespace-dedup | 别名命名空间去重 |
| 215 | 1 | LNK | LNK17-inline-disambig-note | 行内消歧注注入 |
| 216 | 1 | LNK | LNK19-backlinks-rebuild | 重建反向链接索引 |
| 217 | 1 | LNK | LNK5-high-freq-redirect | 高频断链别名建 REDIRECT |
| 218 | 1 | LNK | LNK6-corpus-volume-wikify | 语料卷页专项 Wikify |
| 219 | 1 | LNK | LNK7-book-title-wikilink | 章节书名/论文名 Wikilink 标注 |
| 220 | 1 | LNT | LNT10-footnote-position-lint | 脚注位置与配对检查 |
| 221 | 1 | LNT | LNT13-annotation-symbol-cleanup | 标注符号清理 |
| 222 | 1 | LNT | LNT14-empty-wikilink-lint | 空 Wikilink 检查与修复 |
| 223 | 1 | LNT | LNT17-alias-conflict-lint | alias 冲突检测与修复——扫描所… |
| 224 | 1 | LNT | LNT5-table-format-lint | Markdown 表格列对齐格式化 |
| 225 | 1 | LNT | LNT6-lint-list-spacing | 列表标记空格修复 |
| 226 | 1 | LNT | LNT7-quote-break-repair | 段首引号碎片修复 |
| 227 | 1 | LNT | LNT9-partial-wikilink-lint | 英文单词内部 wikilink 检查 |
| 228 | 1 | NEW | NEW11-person-group-overview | 人物群体总结页 |
| 229 | 1 | NEW | NEW12-character-taxonomy | 人物多维度精细分类树 |
| 230 | 1 | NEW | NEW13-fictional-tech-page | 虚构科技词条构建 |
| 231 | 1 | NEW | NEW15-dream-round-proposal | 梦境轮次：基因自提案 |
| 232 | 1 | NEW | NEW16-office-page-build | 官职历任者词条构建 |
| 233 | 1 | NEW | NEW18-year-page | 历史年份词条批量构建 |
| 234 | 1 | NEW | NEW20-idiom-page | 成语/典故词条专项构建 |
| 235 | 1 | NEW | NEW21-reign-era-page | 年号词条批量建页 |
| 236 | 1 | NEW | NEW22-historical-quote-page | 历史名句词条构建 |
| 237 | 1 | NEW | NEW24-organization-page-build | AI机构词条建设 |
| 238 | 1 | NEW | NEW25-concept-page-build | 技术概念词条标准化建… |
| 239 | 1 | NEW | NEW26-year-page-build | AI史年份词条建设 |
| 240 | 1 | NEW | NEW28-country-page-build | 国家索引页建设 |
| 241 | 1 | NEW | NEW30-field-batch-populate | 实体字段批量参数化回… |
| 242 | 1 | NEW | NEW31-science-reality-bridge | 科学现实桥接 |
| 243 | 1 | NEW | NEW32-social-fabric-synthesis | 社会风貌综合页面构建 |
| 244 | 1 | NEW | NEW33-regime-page-build | 政权页面构建 |
| 245 | 1 | NEW | NEW34-static-category-build | 静态分类索引页 |
| 246 | 1 | NEW | NEW36-seed-showcase-build | 首批精品样板页打造 |
| 247 | 1 | NEW | NEW8-quote-page | 独立金句词条页 |
| 248 | 1 | NEW | NEW9-era-page | 纪元页面构建 |
| 249 | 1 | ONT | ONT2-bottom-up-taxonomy | Bottom-Up概念分类树构建——从实例… |
| 250 | 1 | PRE | PRE10-dialogue-visual-format | 对话/引文视觉格式标准… |
| 251 | 1 | PRE | PRE12-normalize-pandoc-spans | Pandoc span 规范化 |
| 252 | 1 | PRE | PRE17-pdf-dual-extract | PDF 双路径提取 |
| 253 | 1 | PRE | PRE4-temporal-anchor | 叙事年份锚定（叙事年→公… |
| 254 | 1 | PRE | PRE8-chapter-semantic-sectioning | 章节语义分节 |
| 255 | 1 | PRE | PRE9M-multi-file-format-qa | 多文件格式一致性扫描——… |
| 256 | 1 | PRJ | PRJ1-issue-track | Issue管理——建立7类Issue分类体系（bug/feature/enhancement/refactor/docs/research/other），跟… |
| 257 | 1 | PRJ | PRJ2-git-version-control | Git版本管理规范——实施原子… |
| 258 | 1 | PRJ | PRJ5-skill-engineering | Skill工程化——将工作经验提炼… |
| 259 | 1 | QLT | QLT11-editorial-fluff-detection | 废话三类检测 |
| 260 | 1 | QLT | QLT12-random-sample-diagnosis | 随机抽样诊断 |
| 261 | 1 | QLT | QLT4-stub-triage | 存根优先级排序 |
| 262 | 1 | QRY | QRY1-group-by-query-refactor | 统计页 group_by query 改造 |
| 263 | 1 | QRY | QRY2-query-page-create | 新建 Query 聚合页 |
| 264 | 1 | QUO | QUO12-poly-genres-annotate | 多文体韵文差异化注析 |
| 265 | 1 | QUO | QUO13-gloss-citation | 传统注疏引文标注 |
| 266 | 1 | QUO | QUO14-textual-criticism | 引文版本来源标注 |
| 267 | 1 | QUO | QUO15-poet-signature | 诗人风格与人物性格映… |
| 268 | 1 | QUO | QUO16-cross-volume-pn-arc | 跨卷PN引文弧线规划 |
| 269 | 1 | QUO | QUO17-full-prose-citation | 整篇散文/诏令全文引用 |
| 270 | 1 | QUO | QUO18-foreshadowing-track | 伏笔/互见发现标注 |
| 271 | 1 | QUO | QUO19-genre-deep-annotation | 特殊文体深度解析 |
| 272 | 1 | QUO | QUO20-entity-citation-search | 实体引文检索 |
| 273 | 1 | QUO | QUO8-citation-relevance-audit | 引文相关性逐页审查 |
| 274 | 1 | RCH | RCH3-add-explanation | 新增通俗解释节 |
| 275 | 1 | RCH | RCH5-thematic-synthesis | 对主题的每个维度分别… |
| 276 | 1 | RCH | RCH6-reference-page-enrich | 参考文献词条标准化升… |
| 277 | 1 | RCH | RCH7-reading-guide-build | 进阶阅读指南体系构建 |
| 278 | 1 | REL | REL1-event-relation-discover | 事件关系发现——识别已提… |
| 279 | 1 | REL | REL4-spo-triple-extract | 原子事实SPO抽取——从古籍文… |
| 280 | 1 | RFT | RFT4-chapter-cross-link | 章节互见法增强 |
| 281 | 1 | RFT | RFT6-concept-taxonomy-decompose | RFT6 已迁移 |
| 282 | 1 | RFT | RFT7-year-page-dedup | 年份页三层冗余清理 |
| 283 | 1 | RSN | RSN1-birth-death-infer | 人物生卒年推断——基于古… |
| 284 | 1 | RSN | RSN3-contradiction-detect | 矛盾/反常检测——批量扫描… |
| 285 | 1 | SCN | SCN17-broken-link-domain-filter | 断链领域分类过滤 |
| 286 | 1 | SCN | SCN20-chapter-scan-progress | 逐章扫描进度追踪 |
| 287 | 1 | SCN | SCN22-entity-scan-pipeline | 多类型实体全量扫描管… |
| 288 | 1 | SCN | SCN24-coverage-scan | 语料覆盖扫描 |
| 289 | 1 | SCN | SCN3-scene-scan | 叙事关键场景扫描 |
| 290 | 1 | SCN | SCN4-skill-discover | 方法论发现 |
| 291 | 1 | SCN | SCN8-thematic-catalog | 主题分组语义扫描 |
| 292 | 1 | SKL | SKL1-skill-page-build | 程序型规则页生成 |
| 293 | 1 | STC | STC1-verse-block-detect | 语义区块与韵文检测——识… |
| 294 | 0 | APP | APP1-syntax-highlight-render | 语法高亮渲染——将标注文… |
| 295 | 0 | APP | APP2-kb-gamify | 知识库游戏化——将知识库… |
| 296 | 0 | APP | APP3-personalized-reader | 个性化阅读配置——为阅读… |
| 297 | 0 | APP | APP4-semantic-explorer | 语义搜索探索——基于知识… |
| 298 | 0 | BLK | BLK7-ext-person-import | 外延引用人物建页 |
| 299 | 0 | CMT | CMT1-commit | 请使用 ADM4-commit.md |
| 300 | 0 | COR | COR2-multi-version-collation | 多版本互校——对照多个权… |
| 301 | 0 | COR | COR3-table-collation | 表格校勘——年表/世家类章… |
| 302 | 0 | COR | COR4-phonetic-annotate | 正音与拼音标注——为古籍… |
| 303 | 0 | COR | COR5-orthography-convert | 繁简体/异体字处理——古籍… |
| 304 | 0 | COR | COR6-punctuation-collation | 句读和标点校勘——古籍断… |
| 305 | 0 | COR | COR7-classical-translate | 文言白话翻译——将古籍文… |
| 306 | 0 | CRR | CRR1-chapter-entity-reflection | 按章实体标注反思 |
| 307 | 0 | CRR | CRR2-cross-type-entity-migration | 跨类型实体迁移 |
| 308 | 0 | CRR | CRR4-type-internal-multround-reflection | 按类型多轮反思纠错 |
| 309 | 0 | EVT | EVT2-table-event-process | 十表专用事件处理——从古… |
| 310 | 0 | EVT | EVT3-event-date-review | 事件年代审查——Agent驱动的年… |
| 311 | 0 | EVT | EVT4-verb-predicate-extract | 动词标注/谓词提取——从古… |
| 312 | 0 | EVV | EVV2-skeleton-synthesize | 骨架合成与更新 |
| 313 | 0 | FIX | FIX22-git-lost-found-extract | Git 丢失 blob 救援 |
| 314 | 0 | FIX | FIX23-bracket-removal-repair | 【】括号去除修复 |
| 315 | 0 | FIX | FIX25-section-position-repair | 古籍分节位置修复 |
| 316 | 0 | FLD | FLD4-books-field | 补出场书册字段 |
| 317 | 0 | HKP | HKP49-cleanup-orphan-files | 孤立文件清理 |
| 318 | 0 | IMG | IMG12-favicon-generate | 从 Wiki 品牌色生成 Favicon |
| 319 | 0 | IMG | IMG5-fetch-book-cover | 书封图片获取注入 |
| 320 | 0 | IMG | IMG7-batch-fetch-portrait | Wikimedia 人物肖像批量获取 |
| 321 | 0 | IMG | IMG9-historical-map | 历史地图裁切 |
| 322 | 0 | KLG | KLG3-token-cost-optimize | Token成本优化——分析LLM成本结构，… |
| 323 | 0 | KLG | KLG6-confidence-calibrate | 置信度函数标定——设计通… |
| 324 | 0 | LNK | LNK18-create-missing-redirects | 缺失页面重定向创建 |
| 325 | 0 | LNK | LNK4-disambig-link-fix | 消歧义驱动的断链修复 |
| 326 | 0 | LNT | LNT16-bucket-structure-lint | pages/history 分桶结构检查与修复 |
| 327 | 0 | LNT | LNT4-html-quality-lint | HTML 质量检查 |
| 328 | 0 | LNT | LNT8-classical-format-lint | 古籍格式专项检查 |
| 329 | 0 | MEA | MEA1-coverage-statistics | Wiki 内容覆盖度统计 |
| 330 | 0 | MEA | MEA4-knowledge-k-metric | Wiki 知识量 K 值快照计算 |
| 331 | 0 | NER | NER2-render-publish | 实体标注渲染与发布——将… |
| 332 | 0 | NER | NER3-time-entity-disambig | 时间实体消歧——将古籍中… |
| 333 | 0 | NER | NER4-place-classify | 地名二级分类——为古籍地… |
| 334 | 0 | NER | NER5-official-classify | 官职二级分类——为古籍官… |
| 335 | 0 | NER | NER6-person-classify | 人物二级分类——为古籍人… |
| 336 | 0 | NER | NER7-state-classify | 邦国二级分类——为古籍中… |
| 337 | 0 | NEW | NEW35-fictional-chronology-build | 虚构纪元年表构建 |
| 338 | 0 | NEW | NEW5-poem-batch-create | 批量诗词页面建页 |
| 339 | 0 | ONT | ONT4-type-system-reclassify | 类型体系扩展与批量迁… |
| 340 | 0 | ONT | ONT5-type-evolution | 类型体系演进 |
| 341 | 0 | PRE | PRE11-entity-annotation-pipeline | 实体标注五阶段流水线 |
| 342 | 0 | PRE | PRE19-epub-to-txt | epub 语料文本提取 |
| 343 | 0 | PRE | PRE23-build-place-coords | 构建地名坐标数据 |
| 344 | 0 | PRJ | PRJ4-file-org-standardize | 文件组织规范——定义和维… |
| 345 | 0 | PRJ | PRJ6-cost-time-track | 成本与时间统计——统计Token消… |
| 346 | 0 | QLT | QLT10-quality-assessment-7d | 7 维质量评分 |
| 347 | 0 | QRY | QRY3-query-block-lint | query 块完整性与语法检查 |
| 348 | 0 | QUO | QUO24-pn-accuracy-audit | PN 引文准确性审计 |
| 349 | 0 | REL | REL2-entity-relation-build | 实体关系构建——构建非人… |
| 350 | 0 | REL | REL3-person-relation-build | 人物关系构建——从古籍中… |
| 351 | 0 | REL | REL5-war-event-identify | 战争事件专项识别——从古… |
| 352 | 0 | RFT | RFT10-dedup-wiki-pages | 页面去重合并 |
| 353 | 0 | RFT | RFT9-narrative-restructure | 段落/叙事逻辑深度重组 |
| 354 | 0 | RSN | RSN2-surname-reason | 姓氏推理——先秦人物姓/氏… |
| 355 | 0 | RSN | RSN4-source-trace | 史源溯源推理——追溯史料… |
| 356 | 0 | RSN | RSN5-fact-credibility | 事实可信度评估——运用七… |
| 357 | 0 | SAF | SAF1-project-safety-settings | 新项目安全配置 |
| 358 | 0 | SCN | SCN21-idiom-discover | 语料成语系统性发现 |
| 359 | 0 | SCN | SCN25-scene-discover | 名场面事件发现 |
| 360 | 0 | SCN | SCN9-external-wiki-gap | 外部 Wiki 对比缺口分析 |
| 361 | 0 | STC | STC2-commentary-align | 注释对齐标注——将古籍注… |
| 362 | 0 | STC | STC3-discourse-relation | 篇章语义关系分析——识别… |
| 363 | 0 | STC | STC4-pos-tag | 词法分析/POS标注——为古籍文… |
| 364 | 0 | STC | STC5-text-metrics | 文本统计——计算古籍文本… |
| 365 | 0 | STC | STC6-table-semantic-analyze | 表格结构语义分析——解析… |
| 366 | 0 | STC | STC7-domain-glossary | 领域词表构建——从古籍中… |
| 367 | 0 | STC | STC8-anaphora-resolve | 指代消解——解析古籍中的… |

