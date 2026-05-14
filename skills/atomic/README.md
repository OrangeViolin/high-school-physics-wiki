# atomic/ — 原子任务定义库

原子任务库，收录来自所有 wiki 项目（ai-history、honglou、tongjian、three-body、shiji-kb）的标准化原子动作定义。

## 设计原则

1. **通用性**：每个动作文件描述的是跨项目通用的逻辑，不含项目特定配置
2. **完备性**：即使本项目不适用的动作也收录（`applicable: false`），方便迁移参考
3. **前缀约定**：均为三字母缩写，取自英文动词/名词的首辅音字母
4. **local 覆盖**：本项目的特殊设定放在 `local/` 子目录

## 前缀体系

| 前缀 | 全称 | 文件数 | 说明 |
|------|------|--------|------|
| AFF | **Aff**iliation | 4 | 机构关联管理 |
| APP | **App**lication | 4 | 应用构造（渲染、游戏化、语义搜索） |
| BLK | **B**u**lk** | 10 | 批量操作（BLK1-10） |
| CHK | **Ch**ec**k**list | 4 | 质检清单 |
| COR | **Cor**pus | 8 | 语料校勘（古籍文本校正、句读、翻译等） |
| EVT | **Ev**en**t** | 4 | 事件提取（事件识别、年代审查、动词标注等） |
| FIX | **Fix** | 21 | 错误修复（FIX1-21） |
| FLD | **F**ie**ld** | 8 | 字段/标签维护 |
| HKP | **H**ouse**K**ee**P**ing | 23 | 内务运维 |
| IMG | **Im**a**g**e | 9 | 配图（IMG1-8） |
| KLG | **K**now**L**ed**G**e | 6 | 知识库管驭（颗粒度、覆盖度、成本、质量） |
| LNK | **L**i**n**K | 17 | 链接管理 |
| MTD | **M**e**th**o**d** | 3 | 方法论（MTD1-4） |
| NER | **N**amed **E**ntity **R**ecognition | 7 | 实体消歧与分类（人名消歧、地名/官职分类等） |
| NEW | **N**ew/**E**nrich/**W**rite | 26 | 新建页面（不含 enrich 类）|
| ONT | **Ont**ology | 2 | 本体构造（分类树、OWL/RDF本体升格） |
| PRJ | **Pr**o**j**ect | 6 | 项目管理（Issue、Git、CHANGELOG、成本统计） |
| PRE | **Pre**processing | 11 | 数据库构建等原子预处理步骤（PRE1-11） |
| QLT | **Qua****l**i**t**y | 9 | 质量审计 |
| QUO | **Quo**tation | 19 | 引文标注（QUO1-19） |
| RCH | **e**n**R**i**ch** | 7 | 深化丰富（从 NEW 迁出） |
| RSN | **Rea**so**n**ing | 5 | 逻辑推理（生卒年推断、矛盾检测、可信度评估） |
| REL | **Rel**ation | 5 | 关系构建（事件/人物/实体关系、SPO三元组） |
| CRR | Co**r****r**ect | 5 | 实体审查纠错 |
| RFT | **R**e**f**ac**t**or | 9 | 重构整理 |
| RHT | **R**he**t**oric | 1 | 修辞标注 |
| RUL | **R**u**l**e | 1 | 规则积累 |
| SCN | **Sc**a**n** | 19 | 扫描发现（SCN1-19） |
| STC | S**t**ru**c**ture | 8 | 结构分析（篇章关系、词法、指代消解等） |

## scope 字段

每个原子动作的 `scope` 字段声明该动作适用的文档类型：

| 值 | 说明 | 适用项目 |
|------|------|---------|
| `general` | 通用，适用于所有 wiki 项目 | 所有项目 |
| `classical-chinese` | 古籍文本处理专用 | shiji-kb, tongjian |
| `literary-fiction` | 文学虚构类作品 | honglou, three-body |
| `sci-fi` | 科幻类作品 | three-body |
| `academic-text` | 学术/教科书类 | ai-history |

## 动作索引

### AFF · 机构关联管理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| AFF1-person-affiliation-backfill | 200 | 人物词条 affiliation 字段批量回填（wikilink 提取 + 职业语境过滤） | ✅ |
| AFF2-reference-affiliation-infer | 80 | 参考文献 affiliation 五层推断（时间线感知） | ✅ |
| AFF3-affiliation-error-repair | 30 | affiliation 字段四类错误修复 | ✅ |
| AFF4-org-semantic-query-inject | 20 | 机构页双向 ::: query 注入（发表文献 + 曾有成员） | ✅ |

### APP · 应用构造

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| APP1-syntax-highlight-render | 40 | 语法高亮渲染——实体着色 + PN锚点 + 交互阅读 | general |
| APP2-kb-gamify | 120 | 知识库游戏化——SKU→技能卡，事件→剧情 | general |
| APP3-personalized-reader | 30 | 个性化阅读——繁简/拼音/高亮/编号配置 | general |
| APP4-semantic-explorer | 100 | 语义搜索探索——NL→SPARQL + 关系网络 | general |

### BLK · 批量操作

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| BLK1-wiki-import | 50 | 从 Wikipedia 批量导入 | ⚠️ |
| BLK2-wikify-chapters | 500 | 章节原文全量链接化（three-body） | ❌ |
| BLK3-wikilink-pass | 50 | 增量自动链接化（字典匹配） | ✅ |
| BLK4-semantic-wikilink-pass | 80 | 语义实体链接化（LLM 逐句判断，含无页面实体） | ✅ |
| BLK5-batch-from-datasource | 200 | 从结构化数据源批量建页 | ❌ |
| BLK6-external-link-migrate | 100 | 外部链接批量迁移为 wikilink（HTML→wiki 迁移） | ❌ |
| BLK7-ext-person-import | 60 | 外延引用人物建页（历史诗人/典故作者） | ✅ |
| BLK8-reference-batch-create | 500 | 参考文献批量建页（refman.py 三步命令） | ✅ |
| BLK9-book-paper-tag-classify | 50 | 参考文献书/论文标签批量分类 | ✅ |
| BLK10-bulk-person-init | 100 | 人名对照表驱动批量人物初始化（stub 级） | ✅ |

### CHK · 质检清单

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| CHK1-person-page-checklist | 20 | 人物词条升档后质量核查（生平年表/人物关系/本书引用 PN 等） | ✅ |
| CHK2-reference-page-checklist | 15 | 参考文献词条升档后 8 项核查 | ✅ |
| CHK3-content-boundary-audit | 25 | 内容边界/原创范围审计（书内原文/书外补充/洞察分析三类） | ✅ |
| CHK4-exhaustive-coverage-verify | 20 | 穷举覆盖验证（枚举语料中所有实例，逐一核对 wiki 页面） | ✅ |

### COR · 语料校勘

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| COR1-text-integrity-lint | 30 | 标注完整性验证——去除标注符号后与底本逐字相同 | classical-chinese |
| COR2-multi-version-collation | 50 | 多版本互校——对照多个权威版本确定定本 | classical-chinese |
| COR3-table-collation | 50 | 表格校勘——年表/世家类表格结构校勘 | classical-chinese |
| COR4-phonetic-annotate | 30 | 正音与拼音标注——特殊读音字词 \<ruby\> 标注 | classical-chinese |
| COR5-orthography-convert | 40 | 繁简体/异体字处理——建立规范化映射表 | classical-chinese |
| COR6-punctuation-collation | 50 | 句读和标点校勘——AI断句 + 标点规范化 | classical-chinese |
| COR7-classical-translate | 60 | 文言白话翻译——按 PN 段落翻译 | classical-chinese |
| COR8-annotation-symbol-lint | 20 | 标注符号合规检查——标点/标注/Markdown 分离 | classical-chinese |

### EVT · 事件提取

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| EVT1-event-extract | 80 | 事件识别与提取——Schema驱动的事件要素抽取 | classical-chinese |
| EVT2-table-event-process | 40 | 十表专用事件处理——年表章节事件提取 | classical-chinese |
| EVT3-event-date-review | 40 | 事件年代审查——Agent多轮反思纠错 | classical-chinese |
| EVT4-verb-predicate-extract | 50 | 动词标注/谓词提取——动作/行为/状态标注 | classical-chinese |

### FIX · 错误修复（P0 最高优先级）

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| FIX1-restore-lost-section | 2 | 从历史版本恢复丢失节 | ✅ |
| FIX2-restore-citation-body | 3 | 恢复空洞引文节内容 | ✅ |
| FIX3-revert-expand-loss | 3 | 恢复 expand 导致的内容丢失 | ✅ |
| FIX4-fix-timeline-entry | 2 | 修复年表错误归属（shiji 专用） | ❌ |
| FIX5-audit-repair-queue | 1 | 扫描内容损失，填充 repair 队列 | ✅ |
| FIX6-cot-text-repair | 40 | 链式推理文字检测与修复（AI wiki 专用） | ✅ |
| FIX8-type-field-audit | 30 | 页面类型字段系统性审计（特征词扫描检测误分类） | ✅ |
| FIX9-quote-attribution-audit | 40 | 引文溯源与归因审计（PN 定位/归因/幻觉三层校验） | ✅ |
| FIX10-pn-format-repair | 30 | PN 格式错误批量修复（顿号合并/斜线/全形斜线/括号内空格四类） | ✅ |
| FIX11-compound-wikilink-merge | 40 | 复合词 Wikilink 合并修复（迭代 5 轮） | ✅ |
| FIX12-backfill-revision-history | 25 | 批量回填修订历史（git log 解析 + 去重） | ✅ |
| FIX13-office-table-duplicate-scan | 35 | 官职历任表重复/伪标题诊断（6 种误提取模式） | ✅ |
| FIX14-bibtex-wikilink-repair | 10 | BibTeX 块内 Wikilink 污染修复 | ✅ |
| FIX15-frontmatter-wikilink-repair | 10 | Frontmatter 纯文本字段 Wikilink 污染修复 | ✅ |
| FIX16-wikilink-false-positive-purge | 30 | 自动链接化误链批量清除（三道防线：黑名单/CJK 边界/英文边界） | ✅ |
| FIX17-citation-type-audit | 25 | 参考文献 citation_type 字段审计修复 | ✅ |
| FIX18-citation-content-audit | 30 | 引文语义级精确审计 | ✅ |
| FIX19-type-evolution | 20 | 类型体系演进式治理 | ✅ |
| FIX20-systematic-fix-loop | 40 | 批量系统性修复闭环 | ✅ |
| FIX21-formula-qa | 15 | 公式/数学排版 QA | ✅ |

### FLD · 字段/标签维护

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| FLD1-update-description | 5 | 填写 description 字段 | ✅ |
| FLD2-reclassify | 5 | 修正 type 字段 | ✅ |
| FLD3-add-tags | 5 | 补 tags 标签 | ✅ |
| FLD4-books-field | 5 | 补出场书册字段（books） | ❌ |
| FLD5-single-char-disambig | 10 | 单字页面消歧义改名（字→字\_(类别)） | ✅ |
| FLD6-character-relation-standardize | 30 | 人物关系字段标准化（father/spouse/employer wikilink） | ✅ |
| FLD7-domain-field-backfill | 30 | 领域语义字段批量回填（cat/event_type/dynasty 关键词推断） | ✅ |
| FLD8-office-table-name-audit | 40 | 官职历任表人名六维度周期审计 | ✅ |

### HKP · 内务运维

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| HKP2-enrich-stub | 40 | 存根补内容（内务版） | ✅ |
| HKP3-add-quote | 20 | 补引文（内务版） | ✅ |
| HKP7-add-section | 20 | 补必要节 | ✅ |
| HKP13-format-check | 5 | 基础格式修复 | ✅ |
| HKP14-pn-placement-fix | 15 | PN 位置修复（移入 blockquote） | ✅ |
| HKP20-list-update | 30 | 列表页同步更新 | ✅ |
| HKP22-page-format-check | 5 | 基础格式巡检 | ✅ |
| HKP23-place-map | 10 | 地名地图截图 | ❌ |
| HKP24-war-map | 10 | 战役地图截图 | ❌ |
| HKP27-publish | 20 | 发布 Wiki | ✅ |
| HKP31-fix-dash-density | 20 | 破折号滥用修复（标点替换 + 分段） | ✅ |
| HKP33-queue-cleanup | 30 | 队列过期条目清理（多实例并行后） | ✅ |
| HKP34-high-citation-enrich | 300 | 高引用页面并发深化（top-N 批量升级） | ✅ |
| HKP35-orphan-pn-merge | 15 | 孤独 PN 行合并（blockquote 内独立行 PN 归并） | ✅ |
| HKP38-soft-delete | 5 | 页面软删除（type=deleted 或转 REDIRECT） | ✅ |
| HKP39-butler-task-diversity | 15 | Butler 任务类型冷却（防止同类任务占满执行槽） | ✅ |
| HKP40-batch-fix-3phase | 20 | 批量质量问题三阶段修复（自动→TSV 审查→延迟） | ✅ |
| HKP41-deferred-items-tracking | 10 | 待审查清单跨轮追踪 | ✅ |
| HKP44-multi-instance-lock | 50 | 多实例页面级锁管理 | ❌ |
| HKP45-stale-lock-cleanup | 20 | 孤立锁清理与补录 | ❌ |
| HKP47-frontmatter-validation | 15 | Frontmatter 字段校验（类型/值域/必填三级检测 + 自动修复） | ✅ |
| HKP48-evaluation-dedup-cache | 30 | 评估结果跨实例去重缓存 | ❌ |
| HKP61-homepage-featured-curation | 10 | 首页精选卡片管理 | ✅ |

### IMG · 配图

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| IMG1-fetch-image | 5 | Wikimedia 获取图片（featured 专用） | ⚠️ |
| IMG2-fetch-book-cover | 2 | 获取书籍封面 | ✅ |
| IMG2-gen-image-prompt | 3 | 生成 AI 生图提示词 | ⚠️ |
| IMG3-add-war-map | 5 | 战役地图截图 | ❌ |
| IMG4-design-svg | 5 | 为页面设计 SVG 配图 | ✅ |
| IMG5-fetch-book-cover | 5 | 书封图片获取注入（Open Library/Google Books，supersedes IMG2-fetch-book-cover） | ✅ |
| IMG6-extract-corpus-portrait | 20 | 从书稿提取人物肖像注入（corpus 图片标记→person 词条 image 字段） | ✅ |
| IMG7-batch-fetch-portrait | 3 | Wikimedia 人物肖像批量获取（英文名→Wikipedia API→image 字段） | ✅ |
| IMG8-batch-image-quality | 15 | 批量插图质量修复 | ✅ |

### KLG · 知识库管驭

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| KLG1-granularity-standardize | 80 | 知识颗粒度标准化——SKU设计 | general |
| KLG2-coverage-gap-analysis | 60 | 覆盖度缺口分析——实体/事件/关系覆盖率 | general |
| KLG3-token-cost-optimize | 30 | Token成本优化——提示词/缓存/批量 | general |
| KLG4-accuracy-evaluate | 50 | 正确性评估——抽样/指标/质量报告 | general |
| KLG5-table-reflective-extract | 50 | 表格数据反思迭代提取——多轮收敛 | general |
| KLG6-confidence-calibrate | 30 | 置信度函数标定——综合多重信号分配可信度 | general |

### LNK · 链接管理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| LNK1-stub | 40 | 建最小存根 | ✅ |
| LNK2-fix-links | 10 | 修复 broken wikilinks | ✅ |
| LNK3-add-alias | 5 | 加别名到 aliases 字段 | ✅ |
| LNK4-disambig-link-fix | 15 | 消歧义驱动的断链修复（同词多义场景） | ✅ |
| LNK5-high-freq-redirect | 10 | 高频断链别名建 REDIRECT 页（≥8 次触发） | ✅ |
| LNK6-corpus-volume-wikify | 30 | 语料卷页专项 Wikify（Append-Only 约束） | ✅ |
| LNK7-book-title-wikilink | 20 | 书名/论文名 wikilink 标注 | ✅ |
| LNK8-add-related | 10 | 补相关词条节 | ✅ |
| LNK9-cross-link | 10 | 互链关联页面 | ✅ |
| LNK10-add-redirect | 5 | 建重定向页 | ✅ |
| LNK11-see-also | 5 | 详细参见增补 | ✅ |
| LNK12-wikilink-integrity | 30 | 单词内部 wikilink 检测与修复 | ✅ |
| LNK13-wikilink-bonding | 30 | Wikilink 词边界审计修复（[[A]]的B→[[A的B]]） | ✅ |
| LNK14-union-audit | 30 | REDIRECT 合并完整性审计 | ✅ |
| LNK15-alias-namespace-dedup | 25 | 别名命名空间去重 | ✅ |
| LNK16-cross-project-skill-port | 20 | 跨项目技能移植（差异分析 + local/覆盖文件生成） | ✅ |
| LNK17-inline-disambig-note | 20 | 行内消歧注注入（同名异人首次出现旁注"按：..."） | ✅ |

### MTD · 方法论

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| MTD1-create-skill | 120 | 创建方法论 skill 类型页 | ❌ |
| MTD3-page-schema-template | 45 | 页面细分类型图式反思与模板积累（W9 触发） | ✅ |
| MTD4-practice-distill | 20 | 实践知识持续沉淀 | ✅ |

### NER · 实体消歧与分类

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| NER1-person-disambig | 80 | 人名消歧——同名异人/异名同人映射 | classical-chinese |
| NER2-render-publish | 30 | 实体标注渲染与发布——HTML可视化 + GitHub Pages | classical-chinese |
| NER3-time-entity-disambig | 50 | 时间实体消歧——纪年→公元年映射 | classical-chinese |
| NER4-place-classify | 30 | 地名二级分类——水域/山脉/郡/县等14类 | classical-chinese |
| NER5-official-classify | 30 | 官职二级分类——三公/九卿/军职等21类 | classical-chinese |
| NER6-person-classify | 40 | 人物二级分类——帝王/将相/谋臣等16类 + alias合并 | classical-chinese |
| NER7-state-classify | 20 | 邦国二级分类——诸侯国/王国/帝国等11类 | classical-chinese |

### NEW · 新建内容

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| NEW1-create-page | 100 | 新建 basic/standard 页面 | ✅ |
| NEW5-poem-batch-create | 150 | 批量诗词专属页面建页（含全文） | ❌ |
| NEW8-quote-page | 60 | 独立金句词条页（type=quote，含 PN 定位） | ✅ |
| NEW9-era-page | 40 | 虚构宇宙纪元页（type=era） | ❌ |
| NEW10-entity-ontology-build | 100 | 实体分类本体构建（迭代反思法，10 轮精度收敛） | ✅ |
| NEW11-person-group-overview | 80 | 人物群体总结页（同类型≥5 页时建 type=overview） | ✅ |
| NEW12-character-taxonomy | 100 | 人物多维度精细分类树（粗粒度 tag 精化升级） | ✅ |
| NEW13-fictional-tech-page | 35 | 虚构科技词条三层模板（原理/叙事功能/宇宙学意义） | ❌ |
| NEW14-category-index-build | 25 | 分类索引页构建（≥10 词条触发，::: query 动态聚合） | ✅ |
| NEW15-dream-round-proposal | 60 | 梦境轮次自提案（每 3 次 W5 反思触发，原子动作自发现） | ✅ |
| NEW16-office-page-build | 150 | 官职历任者页构建（五正则模式提取 + is_valid_name 六维过滤） | ✅ |
| NEW17-ruler-list-page | 200 | 君主列表综述页（政权完整君主列表 + 传承关系树） | ✅ |
| NEW18-year-page | 80 | 历史年份页（三重纪年干支/年号/西元） | ❌ |
| NEW19-homonym-disambig | 60 | 同名实体消歧义处理（主体策略 + 全加后缀策略，行内注格式） | ✅ |
| NEW20-idiom-page | 60 | 历史典故成语词条（verify_idiom_in_corpus 双路验证） | ✅ |
| NEW21-reign-era-page | 60 | 年号词条建页 | ❌ |
| NEW22-historical-quote-page | 50 | 历史名句词条（type=名句，PN 精确定位 + 臣光曰专项） | ✅ |
| NEW24-organization-page-build | 60 | 机构词条建页（时间线/主题/双锚点三种叙事策略） | ✅ |
| NEW25-concept-page-build | 40 | 概念词条建页（algorithm/paradigm/test 三类导语，发展历程时间表） | ✅ |
| NEW26-year-page-build | 25 | 年份索引页建页（四类 ::: query） | ✅ |
| NEW27-timeline-page-build | 30 | 技术领域时间线页建页（≥8 词条且跨≥3 年代触发） | ✅ |
| NEW28-country-page-build | 15 | 国家索引页建页（人物+机构双 query 块） | ✅ |
| NEW30-field-batch-populate | 30 | 实体字段批量参数化回填 | ✅ |
| NEW31-science-reality-bridge | 25 | 科学现实桥接（三体系列与现实科技对照） | ✅ |
| NEW32-social-fabric-synthesis | 30 | 社会风貌综合页面构建 | ✅ |
| NEW33-regime-page-build | 25 | 政权页面构建 | ✅ |

### ONT · 本体构造

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| ONT1-entity-to-class | 60 | 实体→本体升格——分类树→OWL/RDF TTL | classical-chinese |
| ONT2-bottom-up-taxonomy | 80 | Bottom-Up概念分类树——实例→归纳→拆分/合并 | classical-chinese |

### PRJ · 项目管理

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| PRJ1-issue-track | 20 | Issue管理——7类分类 + 需求/问题跟踪 | general |
| PRJ2-git-version-control | 10 | Git版本管理——原子提交 + 规范message | general |
| PRJ3-changelog-maintain | 15 | CHANGELOG维护——版本变更 + 里程碑 | general |
| PRJ4-file-org-standardize | 15 | 文件组织规范——目录结构 + 分类决策树 | general |
| PRJ5-skill-engineering | 30 | Skill工程化——经验提炼 + 质量检查 | general |
| PRJ6-cost-time-track | 10 | 成本与时间统计——Token/工时/效率报告 | general |

### PRE · 预处理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| PRE1-build-sentence-index | 5 | 句子库构建 | ✅ |
| PRE2-split-long-paragraph | 3 | 超长段落语义拆分 | ✅ |
| PRE3-entity-count-aggregate | 30 | 实体出现次数三层聚合（canonical 合并/去重/粒度统一） | ✅ |
| PRE3-entity-count-aggregate | 30 | 实体出现次数三层聚合（canonical 合并/去重/粒度统一） | ✅ |
| PRE4-temporal-anchor | 50 | 叙事年份→公元年映射（五层消歧策略） | ✅ |
| PRE5-schema-migrate | 40 | Wiki 规范版本迁移（frontmatter/type/格式系统性升级） | ✅ |
| PRE6-corpus-linebreak-repair | 15 | PDF OCR 书稿伪换行修复 | ✅ |
| PRE7-chapter-pn-assign | 40 | 章节段落 PN 编号全量标注 | ✅ |
| PRE8-chapter-semantic-sectioning | 50 | 章节语义分节 | ✅ |
| PRE9-corpus-ocr-qa | 40 | 语料 OCR 质量保证 | ✅ |
| PRE10-dialogue-visual-format | 20 | 对话/引文视觉格式标准化 | ✅ |
| PRE11-entity-annotation-pipeline | 200 | 实体标注五阶段流水线（含 18 类 Token 标注） | ❌ |

### QLT · 质量审计

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| QLT1-quality-audit | 100 | 随机质量抽查 | ✅ |
| QLT2-housekeeping-scan | 60 | 全库健康扫描 | ✅ |
| QLT3-coverage-scan | 200 | 语料覆盖扫描 | ✅ |
| QLT4-stub-triage | 30 | 存根优先级排序 | ✅ |
| QLT5-scene-discover | 150 | 名场面事件发现 | ❌ |
| QLT6-size-loss-detection | 3 | 字数损失危机检测（每次 edit 后强制执行，三级阈值） | ✅ |
| QLT7-list-page-gap | 20 | 列表页成员缺口检测 | ✅ |
| QLT8-knowledge-k-metric | 5 | Wiki 知识量 K 值快照（N×Q̄×D，跨版本成熟度比较） | ✅ |
| QLT9-editorial-quality-gate | 15 | 编辑质量治理/废话检测 | ✅ |

### QUO · 引文标注

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| QUO1-add-quote | 20 | 补原文 blockquote 引文块 | ✅ |
| QUO2-add-pn-citations | 15 | 补行内 PN 引注 | ✅ |
| QUO3-add-section | 30 | 补以引文为主体的新节 | ✅ |
| QUO4-enrich-original-quote | 30 | 总结式 PN 升级为 blockquote | ✅ |
| QUO5-poem-annotate | 25 | 诗词逐句注析（honglou 专用） | ❌ |
| QUO6-pn-verify | 15 | 核验 PN 引注正确性 | ✅ |
| QUO7-pn-format-lint | 10 | PN 引注格式全库巡检 | ✅ |
| QUO8-citation-relevance-audit | 30 | 引文相关性逐页审查与替换 | ✅ |
| QUO9-empty-bracket-repair | 10 | 批量建页空括号引文修复 | ✅ |
| QUO10-cross-chapter-pn-verify | 20 | 跨章 PN 与引文语义一致性核验 | ✅ |
| QUO11-poem-prophecy | 25 | 诗词谶语与应验标注（伏笔跨章关联） | ❌ |
| QUO12-poly-genres-annotate | 30 | 多文体韵文差异化注析（曲/谜/对联/诔文/联句） | ❌ |
| QUO13-gloss-citation | 20 | 传统注疏引文标注（脂批/集注/朱批） | ❌ |
| QUO14-textual-criticism | 15 | 引文版本来源标注（多版本差异处理） | ✅ |
| QUO15-poet-signature | 25 | 诗人风格与人物性格映射（人物↔诗词互见） | ❌ |
| QUO16-cross-volume-pn-arc | 35 | 跨卷 PN 引文弧线规划（起→转→结叙事弧） | ✅ |
| QUO17-full-prose-citation | 25 | 整篇散文/诏令全文引用（不截断，嵌套 blockquote+PN 标注） | ✅ |
| QUO18-foreshadowing-track | 30 | 伏笔/互见发现标注 | ✅ |
| QUO19-genre-deep-annotation | 25 | 特殊文体深度解析 | ✅ |

### RCH · 深化丰富

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| RCH1-enrich-page | 50 | 追加内容到已有页面 | ✅ |
| RCH2-enrich-quality | 30 | 质量升档（禁止纯标签升级） | ✅ |
| RCH3-add-explanation | 40 | 补充解释性段落（概念/背景） | ✅ |
| RCH4-multi-perspective | 50 | 多视角深化：他人视角 + 作者笔法双节 | ✅ |
| RCH5-thematic-synthesis | 120 | 跨章主题综合页（纪元生活指南/制度变迁等） | ✅ |
| RCH6-reference-page-enrich | 40 | 参考文献词条标准化升档（七步工作流） | ✅ |
| RCH7-reading-guide-build | 80 | 进阶阅读指南体系（方向子页 + 枢纽页，PN 顺序排序） | ✅ |

### RSN · 逻辑推理

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| RSN1-birth-death-infer | 60 | 人物生卒年推断——年龄/在位/亲属三层约束 | classical-chinese |
| RSN2-surname-reason | 50 | 姓氏推理——先秦姓/氏区分 + 多轮迭代 R1-R7 | classical-chinese |
| RSN3-contradiction-detect | 40 | 矛盾/反常检测——跨篇章矛盾 + 常识违反 | classical-chinese |
| RSN4-source-trace | 50 | 史源溯源推理——信息传播链 + 可靠性评估 | classical-chinese |
| RSN5-fact-credibility | 80 | 事实可信度评估——七大多学科推理方法 | classical-chinese |

### REL · 关系构建

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| REL1-event-relation-discover | 60 | 事件关系发现——9种关系类型(因果/先后等) | classical-chinese |
| REL2-entity-relation-build | 50 | 实体关系构建——非人物实体关联 + SPO三元组 | classical-chinese |
| REL3-person-relation-build | 80 | 人物关系构建——共现→家族→政治三层递进 | classical-chinese |
| REL4-spo-triple-extract | 100 | 原子事实SPO抽取——S-P-O全汉字知识图谱事实层 | classical-chinese |
| REL5-war-event-identify | 40 | 战争事件专项识别——战争知识子图 | classical-chinese |

### CRR · 实体审查纠错

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| CRR1-chapter-entity-reflection | 50 | 按章实体标注反思（五步协议 + 134 条规律库） | ❌ |
| CRR2-cross-type-entity-migration | 35 | 跨类型实体迁移（always/context/exclude 三分词表 + 两阶段执行） | ❌ |
| CRR3-entity-boundary-repair | 40 | 实体边界错误修复（主动搜索诸 X/群 X 等已知模式） | ❌ |
| CRR4-type-internal-multround-reflection | 60 | 按类型多轮反思纠错（R2 未分类驱动 + R7 白名单审计 + L1-L5 分层诊断） | ❌ |
| CRR5-entity-taxonomy-audit | 20 | 实体分类体系反思审计 | ✅ |

### RFT · 重构整理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| RFT1-deduplicate | 50 | 去重合并页面 | ✅ |
| RFT2-restructure-sections | 40 | 章节重组（重排 H2 节序） | ✅ |
| RFT3-segment-paragraphs | 200 | 章节长段落语义切分（不增删字符） | ❌ |
| RFT4-chapter-cross-link | 30 | 章节互见法增强（追加跨章叙事关联节） | ❌ |
| RFT5-type-system-reclassify | 50 | 类型体系扩展与批量迁移（concept→theory/system/method 等） | ✅ |
| RFT6-concept-taxonomy-decompose | 60 | 概念词条分类体系审计与分解规划（聚类分析 + CSV 输出） | ✅ |
| RFT7-year-page-dedup | 30 | 年份页三层冗余清理（born/event/reference 重叠去重→聚合视图） | ✅ |
| RFT8-group-by-query-refactor | 20 | 统计页 group_by query 改造（静态列表→动态 ::: query） | ✅ |
| RFT9-narrative-restructure | 50 | 段落/叙事逻辑深度重组（去除重复叙事、修正段落顺序） | ✅ |

### RHT · 修辞标注

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| RHT1-idiom-annotation | 30 | 成语/修辞标注（识别成语→消歧义为现代通行说法→标注修辞类型） | ✅ |

### RUL · 规则积累

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| RUL1-annotation-error-to-rule | 15 | 标注错误→规则反向积累（修正错误→分析模式→更新规则→应用到其他章节） | ✅ |

### SCN · 扫描发现

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| SCN1-discover | 50 | 运行发现工具，填充 queue | ✅ |
| SCN2-chapter-scan | 120 | 精读单章，系统发现遗漏实体 | ✅ |
| SCN3-scene-scan | 50 | 叙事记忆驱动的关键场景发现 | ⚠️ |
| SCN4-skill-discover | 60 | 从行为发现方法论候选（honglou） | ❌ |
| SCN5-person-coverage-scan | 30 | 人物词条完成后的未收录内容普查（依赖 PRE1） | ✅ |
| SCN6-source-quality-gate | 5 | 入队前数据源质量门（过滤虚假/歧义候选） | ✅ |
| SCN7-wanted-pages-scan | 30 | 全库红链频率扫描，生成 WantedPages 排行 | ✅ |
| SCN8-thematic-catalog | 80 | 主题分组语义扫描（discover 耗尽时的应急手段） | ✅ |
| SCN9-external-wiki-gap | 60 | 外部 Wiki 对比缺口分析（Wikipedia/粉丝 wiki） | ✅ |
| SCN10-category-exhaustive-discover | 80 | 分类穷举式词条发现（类别维度而非频率维度） | ✅ |
| SCN11-corpus-coverage-quantify | 30 | 语料覆盖率量化（语料实体 vs wiki 页面缺口分析） | ✅ |
| SCN12-volume-scan-discover | 50 | 逐卷系统扫描补全词条（结构驱动，batch_scan 逆序扫描 + 进度追踪） | ✅ |
| SCN13-theme-batch-discover | 100 | 主题域穷举式批量发现（领域专家词汇表，≥2 命中入队） | ✅ |
| SCN14-premium-quality-matrix | 50 | 旗舰页 P1-P7 七维评分矩阵 | ✅ |
| SCN15-pn-accuracy-audit | 30 | PN 引文准确性审计（corpus 对齐验证） | ✅ |
| SCN16-cross-project-diff | 30 | 跨项目全维度差异分析 | ✅ |
| SCN17-broken-link-domain-filter | 15 | 断链领域分类过滤 | ✅ |
| SCN18-hidden-gem-discovery | 20 | 隐藏宝藏内容发现 | ✅ |
| SCN19-zero-revision-discovery | 10 | 零修订页面检测 | ✅ |

### STC · 结构分析

| 文件 | WU | 说明 | scope |
|------|-----|------|-------|
| STC1-verse-block-detect | 40 | 语义区块与韵文检测——太史公曰/赞/策论/韵文 | classical-chinese |
| STC2-commentary-align | 60 | 注释对齐标注——三家注与原文逐句对齐 | classical-chinese |
| STC3-discourse-relation | 80 | 篇章语义关系——句间/段间因果/并列/递进等 | classical-chinese |
| STC4-pos-tag | 60 | 词法分析/POS标注——字级词性标注 | classical-chinese |
| STC5-text-metrics | 15 | 文本统计——字数/句长/词频/实体密度 | classical-chinese |
| STC6-table-semantic-analyze | 60 | 表格维度语义分析——年表行列关系挖掘 | classical-chinese |
| STC7-domain-glossary | 40 | 领域词表构建——19类专项词表提取 | classical-chinese |
| STC8-anaphora-resolve | 50 | 指代消解——人称代词/身份指代链 | classical-chinese |

**图例**：✅ 适用 | ⚠️ 部分适用 | ❌ 不适用

> **废弃文件**：`FIX6-fix-emdash.md` 已废弃，功能合并入 `HKP31-fix-dash-density`。
