# gene/ — 基因库

> 共 364 个活跃基因（统计于 2026-06-04 · general: 247, classical-chinese: 70, literary-fiction: 20, academic-text: 12, memex-admin: 6, all-wikis: 4, memex: 1, sci-fi: 1, cjk-only: 1, wiki: 1, corpus: 1）；另有 3 个废弃基因：CMT1、RFT6、ONT5
>
> 查询废弃基因：`grep -rl "deprecated" skills/gene/*.md --include="*.md" | grep -v _README`（当前 3 个：CMT1、RFT6、ONT5）
> 更新统计：每次新增/废弃基因后同步修改本行数字与废弃列表。

原子任务库，收录来自所有 wiki 项目（ai-history、honglou、tongjian、three-body、shiji-kb）的标准化基因定义。

> **引用数**：统计每个基因在全项目 `.md` / `.py` / `.sh` 中被引用的文件数量（排除基因自身、元文件 `_README`/`_CHANGELOG`/`_USAGE`、根目录 `CHANGELOG.md`、`skills/gene/summary/` 汇总文件）。由 `wiki/scripts/gen_gene_usage.py` 自动生成 `_USAGE.md` 后汇总。统计日期：2026-06-04。需更新时执行 `python3 wiki/scripts/gen_gene_usage.py` 即可。

## 设计原则

1. **通用性**：每个动作文件描述的是跨项目通用的逻辑，不含项目特定配置
2. **完备性**：即使本项目不适用的动作也收录（`applicable: false`），方便迁移参考
3. **前缀约定**：均为三字母缩写，取自英文动词/名词的首辅音字母
4. **local 覆盖**：各 wiki 可在 `local/gene/` 下放置同名文件覆盖共享基因，`gene_lookup.sh` 按 `local/gene/ > skills/gene/local/ > skills/gene/` 三级优先级查找。覆盖文件须在 frontmatter 声明 `overrides` 和 `override_reason` 字段
5. **LOCAL 基因命名**：wiki 独有、不升格为通用的新基因使用 `LOCAL-<wiki名><两位序号>-<描述>.md` 格式（如 `LOCAL-aima03-hybrid-pn-verify.md`），避免与共享基因的三字母前缀冲突
6. **序号不复用**：部分前缀的序号不连贯，系原动作改名所致。已占用的序号不再复用，避免跨项目引用时出现含义错位

## 前缀体系

| 前缀 | 全称 | 文件数 | 引用数 | 说明 |
|------|------|--------|--------|------|
| [ADM](#adm--memex-治理) | **Adm**in | 6 | 22 | memex 治理（RFC 评审/实施/review/定期提交/串行执行/提交核验） |
| [AFF](#aff--机构关联管理) | **Aff**iliation | 4 | 6 | 机构关联管理 |
| [APP](#app--应用构造) | **App**lication | 5 | 1 | 应用构造（渲染、游戏化、语义搜索、首页策展） |
| [BLK](#blk--批量操作) | **B**u**lk** | 10 | 17 | 批量操作（BLK1-10） |
| [CHK](#chk--质检清单) | **Ch**ec**k**list | 14 | 41 | 质检清单（内容质量、基因组合规、wiki 合规、新页集成、引用合法性、编辑足迹、真实性抽样、首页部署、章节完整性、部署验证、零PN检测） |
| [COR](#cor--语料校勘) | **Cor**pus | 10 | 19 | 语料校勘（古籍文本校正、句读、翻译、引文真实性等） |
| [DSG](#dsg--设计) | **D**e**si**g**n** | 2 | 0 | 设计（Hero SVG 设计、主题配色应用） |
| [EVT](#evt--事件提取) | **Ev**en**t** | 4 | 2 | 事件提取（事件识别、年代审查、动词标注等） |
| [EVV](#evv--进化反思) | **Ev**ol**v**e | 8 | 16 | 进化反思（schema 反思、骨架合成、字段演化、分类体系分解规划、pilot 反思、type 裂变反思、类型体系演进） |
| [FIX](#fix--错误修复p0-最高优先级) | **Fix** | 25 | 86 | 错误修复（FIX1-27，含间隙） |
| [FLD](#fld--字段标签维护) | **F**ie**ld** | 9 | 14 | 字段/标签维护 |
| [HKP](#hkp--内务运维) | **H**ouse**K**ee**P**ing | 24 | 62 | 内务运维 |
| [IMG](#img--配图) | **Im**a**g**e | 13 | 16 | 配图（IMG1-12） |
| [KLG](#klg--知识库管驭) | **K**now**L**ed**G**e | 7 | 12 | 知识库管驭（颗粒度、覆盖度、成本、质量） |
| [LNK](#lnk--链接管理) | **L**i**n**K | 19 | 37 | 链接管理 |
| [LNT](#lnt--格式检查) | **L**i**n**t** | 18 | 34 | 格式检查（段落/标点/frontmatter/HTML/表格/列表标记/引号碎片/古籍/脚注/OCR/空 wikilink/区块格式/分桶结构/alias冲突） |
| [MEA](#mea--度量统计) | **Mea**sure | 4 | 9 | 度量统计（覆盖度、内容深度、PN 缺口优先级、知识量K值） |
| [MTD](#mtd--方法论) | **M**e**th**o**d** | 3 | 8 | 方法论（MTD1-4） |
| [NER](#ner--实体消歧与分类) | **N**amed **E**ntity **R**ecognition | 7 | 2 | 实体消歧与分类（人名消歧、地名/官职分类等） |
| [NEW](#new--新建内容) | **N**ew/**E**nrich/**W**rite | 29 | 54 | 新建页面（不含 enrich 类）|
| [ONT](#ont--本体构造) | **Ont**ology | 5 | 5 | 本体构造（分类树、OWL/RDF本体升格、兜底分类、分类迁移、类型演进） |
| [PRJ](#prj--项目管理) | **Pr**o**j**ect | 8 | 9 | 项目管理（Issue、Git、CHANGELOG、成本统计、dist 构建） |
| [PRE](#pre--预处理) | **Pre**processing | 24 | 77 | 数据库构建等原子预处理步骤（PRE1-23） |
| [QLT](#qlt--质量审计) | **Qua****l**i**t**y | 8 | 25 | 质量审计 |
| [QRY](#qry--语义查询) | **Qu**e**r**y | 3 | 0 | 语义查询（QRY1 统计页改造；QRY2 新建聚合页；QRY3 块语法检查） |
| [QUO](#quo--引文标注) | **Quo**tation | 24 | 79 | 引文标注（QUO1-24） |
| [RCH](#rch--深化丰富) | **e**n**R**i**ch** | 9 | 25 | 深化丰富（从 NEW 迁出） |
| [RSN](#rsn--逻辑推理) | **Rea**so**n**ing | 5 | 8 | 逻辑推理（生卒年推断、矛盾检测、可信度评估） |
| [REL](#rel--关系构建) | **Rel**ation | 5 | 2 | 关系构建（事件/人物/实体关系、SPO三元组） |
| [CRR](#crr--实体审查纠错) | Co**r****r**ect | 5 | 17 | 实体审查纠错 |
| [RFT](#rft--重构整理) | **R**e**f**ac**t**or | 8 | 23 | 重构整理 |
| [RHT](#rht--修辞标注) | **R**he**t**oric | 1 | 2 | 修辞标注 |
| [RUL](#rul--规则积累) | **R**u**l**e | 1 | 5 | 规则积累 |
| [SAF](#saf--项目安全) | **S****a****f**ety | 1 | 0 | 项目安全配置（deny 列表、Git 安全） |
| [SCN](#scn--扫描发现) | **Sc**a**n** | 29 | 90 | 扫描发现（SCN1-29） |
| [SKL](#skl--技能) | **S**K**i**l**l** | 1 | 0 | 技能（SKL1 技能页面构建） |
| [SRH](#srh--搜索索引构建) | **S**ea**r**c**h** | 1 | 8 | 搜索索引构建（SRH1-build-fts-index） |
| [STC](#stc--结构分析) | S**t**ru**c**ture | 8 | 1 | 结构分析（篇章关系、词法、指代消解等） |

## 前缀功能分组

35 个前缀按职能归入 7 组，方便快速定位合适的基因。

### A · 内容建设
新建词条、批量扩充、深化富化、配图。

| 前缀 | 职能 |
|------|------|
| [NEW](#new--新建内容) | 新建页面（通用/古籍/文学/学术） |
| [BLK](#blk--批量操作) | 批量建页与批量操作 |
| [RCH](#rch--深化丰富) | 深化丰富已有页面 |
| [IMG](#img--配图) | 配图（人物肖像、地图、书封） |

### B · 引文与语料
原文引用、校勘、标注与语料预处理。

| 前缀 | 职能 |
|------|------|
| [QUO](#quo--引文标注) | 引文标注（blockquote / PN 引注） |
| [COR](#cor--语料校勘) | 语料校勘（古籍文本校正、句读、翻译） |
| [PRE](#pre--预处理) | 语料预处理（OCR 修复、PN 编号、格式规范化） |
| [RHT](#rht--修辞标注) | 修辞标注（成语、文体识别） |

### C · 知识抽取
从原文提取结构化知识（实体、事件、关系）。

| 前缀 | 职能 |
|------|------|
| [NER](#ner--实体消歧与分类) | 实体消歧与分类 |
| [EVT](#evt--事件提取) | 事件提取与标注 |
| [REL](#rel--关系构建) | 关系构建（人物/实体/SPO 三元组） |
| [STC](#stc--结构分析) | 结构分析（篇章关系、词法、指代） |
| [RSN](#rsn--逻辑推理) | 逻辑推理（生卒年、矛盾检测、可信度） |
| [CRR](#crr--实体审查纠错) | 实体审查纠错 |
| [AFF](#aff--机构关联管理) | 机构关联管理 |

### D · 质量提升
发现问题、格式检查、错误修复、质量审计，以及页面结构重组与 schema 演化。

| 前缀 | 职能 |
|------|------|
| [FIX](#fix--错误修复p0-最高优先级) | 错误修复（P0 最高优先级） |
| [QLT](#qlt--质量审计) | 质量审计（抽查、升档、废话检测） |
| [CHK](#chk--质检清单) | 质检清单（CHK1-4 内容质量；CHK5 基因组合规；CHK6 wiki页面全量合规；CHK7 新页面集成；CHK8 引用合法性；CHK9 编辑足迹核验；CHK10 内容真实性抽样；CHK11 首页部署核验；CHK12 章节完整性检查；CHK13 部署验证） |
| [LNT](#lnt--格式检查) | 格式检查（段落/标点/HTML/表格/脚注） |
| [RFT](#rft--重构整理) | 重构整理（去重、重排、类型体系演进） |
| [QRY](#qry--语义查询) | 语义查询（::: query 动态查询块重构与注入） |
| [EVV](#evv--进化反思) | 进化反思（schema 反思、骨架合成、字段演化、分类体系分解规划、type 裂变反思、类型体系演进） |

### E · 链接与导航
管理 wiki 内部链接网络，发现待建词条。

| 前缀 | 职能 |
|------|------|
| [LNK](#lnk--链接管理) | 链接管理（建红链、修断链、别名、消歧义） |
| [SCN](#scn--扫描发现) | 扫描发现（词条缺口、覆盖度、质量门控） |

### F · 元数据与度量
字段维护、统计度量、知识图谱结构。

| 前缀 | 职能 |
|------|------|
| [FLD](#fld--字段标签维护) | 字段/标签维护（type、tags、description 等） |
| [MEA](#mea--度量统计) | 度量统计（覆盖度、PN 缺口、K 值） |
| [KLG](#klg--知识库管驭) | 知识库管驭（颗粒度、成本、准确性） |
| [ONT](#ont--本体构造) | 本体构造（分类树、OWL/RDF） |

### G · 系统工程
wiki 日常运维、重构、项目管理与治理。

| 前缀 | 职能 |
|------|------|
| [HKP](#hkp--内务运维) | 内务运维（格式巡检、队列管理、发布） |
| [PRJ](#prj--项目管理) | 项目管理（Issue、Git、CHANGELOG、成本） |
| [APP](#app--应用构造) | 应用构造（渲染、游戏化、语义搜索、首页策展） |
| [SRH](#srh--搜索索引构建) | 搜索索引构建 |
| [SKL](#skl--技能) | 技能（SKL1 技能页面构建） |
| [ADM](#adm--memex-治理) | memex 治理（RFC 评审/实施/review） |
| [SAF](#saf--项目安全) | 项目安全配置 |
| [MTD](#mtd--方法论) | 方法论（skill 工程、页面图式） |
| [RUL](#rul--规则积累) | 规则积累 |
| [DSG](#dsg--设计) | 设计（Hero SVG 设计、主题配色应用） |

## scope 字段

每个基因的 `scope` 字段声明该动作适用的文档类型：

| 值 | 说明 | 适用项目 |
|------|------|---------|
| `general` | 通用，适用于所有 wiki 项目 | 所有项目 |
| `classical-chinese` | 古籍文本处理专用 | shiji-kb, tongjian |
| `literary-fiction` | 文学虚构类作品 | honglou, three-body |
| `sci-fi` | 科幻类作品 | three-body |
| `academic-text` | 学术/教科书类 | ai-history |
| `memex-admin` | memex 治理专用 | memex |
| `all-wikis` | 适用所有 wiki（含跨 wiki 工具）| 所有项目 |
| `cjk-only` | 仅限 CJK 字符集 wiki | 所有 CJK 项目 |
| `wiki` | Wiki 页面内容专项检查 | 所有 wiki |
| `corpus` | 语料文本专项处理（BIRTH 预处理阶段）| 所有项目 |

## 动作索引

### ADM · memex 治理

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [ADM1-rfc-evaluate](ADM1-rfc-evaluate.md) | 20 | 4 | RFC 五维评分与接受/拒绝决策，回复 issue | memex-admin | [aima] |
| [ADM2-rfc-implement](ADM2-rfc-implement.md) | 30 | 2 | 忠实实施已接受 RFC（脚本+基因），调用 ADM3 pre-commit review | memex-admin | [aima] |
| [ADM3-rfc-review](ADM3-rfc-review.md) | 20 | 2 | RFC 实施 review（pre-commit 输出结论/post-commit 写 Implementation 节+关闭 issue） | memex-admin | [aima] |
| [ADM4-commit](ADM4-commit.md) | 15 | 12 | 定期提交 Wiki 变更（每17轮自动触发，通过 skill_commit.sh 打包页面/butler日志/基因表达日志，不自动 push） | general | [] |
| [ADM5-serial-exec](ADM5-serial-exec.md) | 15 | 2 | 通用串行执行器（按 sequence 字段顺序执行子任务，单线程） | general | [memex] |
| [ADM6-rfc-submission-audit](ADM6-rfc-submission-audit.md) | 15 | 1 | 核验各 wiki ref/rfc/ 下 RFC 文件是否已提交为 GitHub issue | memex-admin | [aima] |

### AFF · 机构关联管理

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [AFF1-person-affiliation-backfill](AFF1-person-affiliation-backfill.md) | 200 | 2 | 人物词条 affiliation 字段批量回填（wikilink 提取 + 职业语境过滤） | academic-text | [shiji-kb] |
| [AFF2-reference-affiliation-infer](AFF2-reference-affiliation-infer.md) | 80 | 1 | 参考文献 affiliation 五层推断（时间线感知） | academic-text | [shiji-kb] |
| [AFF3-affiliation-error-repair](AFF3-affiliation-error-repair.md) | 30 | 1 | affiliation 字段四类错误修复 | academic-text | [shiji-kb] |
| [AFF4-org-semantic-query-inject](AFF4-org-semantic-query-inject.md) | 20 | 2 | 机构页双向 ::: query 注入（发表文献 + 曾有成员） | academic-text | [shiji-kb] |

### APP · 应用构造

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [APP1-syntax-highlight-render](APP1-syntax-highlight-render.md) | 40 | 0 | 语法高亮渲染——实体着色 + PN锚点 + 交互阅读 | general | [shiji-kb] |
| [APP2-kb-gamify](APP2-kb-gamify.md) | 120 | 0 | 知识库游戏化——SKU→技能卡，事件→剧情 | general | [shiji-kb] |
| [APP3-personalized-reader](APP3-personalized-reader.md) | 30 | 0 | 个性化阅读——繁简/拼音/高亮/编号配置 | general | [shiji-kb] |
| [APP4-semantic-explorer](APP4-semantic-explorer.md) | 100 | 0 | 语义搜索探索——NL→SPARQL + 关系网络 | general | [shiji-kb] |
| [APP5-homepage-featured-curation](APP5-homepage-featured-curation.md) | 10 | 1 | 首页精选卡片管理（featured 标记策展） | general | [shiji-kb] |

### BLK · 批量操作

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [BLK1-wiki-import](BLK1-wiki-import.md) | 50 | 1 | 从 Wikipedia 批量导入 | general | [honglou] |
| [BLK2-wikify-chapters](BLK2-wikify-chapters.md) | 500 | 3 | 章节原文全量链接化（three-body） | sci-fi | [three-body] |
| [BLK3-wikilink-pass](BLK3-wikilink-pass.md) | 50 | 3 | 增量自动链接化（字典匹配） | general | [honglou] |
| [BLK4-semantic-wikilink-pass](BLK4-semantic-wikilink-pass.md) | 80 | 2 | 语义实体链接化（LLM 逐句判断，含无页面实体） | general | [shiji-kb] |
| [BLK5-batch-from-datasource](BLK5-batch-from-datasource.md) | 200 | 2 | 从结构化数据源批量建页 | general | [shiji-kb] |
| [BLK6-external-link-migrate](BLK6-external-link-migrate.md) | 100 | 2 | 外部链接批量迁移为 wikilink（HTML→wiki 迁移） | general | [shiji-kb] |
| [BLK7-ext-person-import](BLK7-ext-person-import.md) | 60 | 0 | 外延引用人物建页（历史诗人/典故作者） | general | [honglou] |
| [BLK8-reference-batch-create](BLK8-reference-batch-create.md) | 500 | 1 | 参考文献批量建页（refman.py 三步命令） | academic-text | [shiji-kb] |
| [BLK9-book-paper-tag-classify](BLK9-book-paper-tag-classify.md) | 50 | 1 | 参考文献书/论文标签批量分类 | academic-text | [shiji-kb] |
| [BLK10-bulk-person-init](BLK10-bulk-person-init.md) | 100 | 2 | 人名对照表驱动批量人物初始化（stub 级） | general | [shiji-kb] |

### CHK · 质检清单

**① 内容质量审计**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [CHK1-person-page-checklist](CHK1-person-page-checklist.md) | 20 | 7 | 人物词条升档后质量核查（生平年表/人物关系/本书引用 PN 等） | general | [shiji-kb] |
| [CHK2-reference-page-checklist](CHK2-reference-page-checklist.md) | 15 | 2 | 参考文献词条升档后 8 项核查 | academic-text | [shiji-kb] |
| [CHK3-content-boundary-audit](CHK3-content-boundary-audit.md) | 25 | 3 | 内容边界/原创范围审计（书内原文/书外补充/洞察分析三类；句子级颗粒度，段落末尾兜底） | general | [shiji-kb] |
| [CHK4-exhaustive-coverage-verify](CHK4-exhaustive-coverage-verify.md) | 20 | 4 | 穷举覆盖验证（枚举语料中所有实例，逐一核对 wiki 页面） | general | [shiji-kb] |
| [CHK10-content-truthfulness-sampling](CHK10-content-truthfulness-sampling.md) | 15 | 1 | 内容真实性随机抽样核验（加权采样 + LLM 初判 + 人工复审；4类标签；hallucination 率统计） | general | [aima] |
| [CHK14-zero-pn-detect](CHK14-zero-pn-detect.md) | 10 | 0 | 零 PN 引注页面扫描（非章节/非前置/非列表类页面中，检出无任何 PN 引注的页面，按类型分组输出处理建议） | wiki | [investor] |

**② 合规与发布门控**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [CHK5-genome-compliance](CHK5-genome-compliance.md) | 20 | 3 | 基因组合规检查（gene/skill/law/spec/SKILL_W*.md；目录结构 D1–D5、gene frontmatter G1–G6、内容时效 S1–S5） | general | [aima] |
| [CHK6-wiki-page-compliance](CHK6-wiki-page-compliance.md) | 21 | 5 | Wiki 页面全量合规检查（结构 N1–N7 + 内容 C1–C9，共 16 项，/comply skill 入口） | general | [aima] |
| [CHK7-new-page-system-check](CHK7-new-page-system-check.md) | 30 | 5 | 新页面系统集成核验（渲染、插件、历史、Recent Changes 端到端 checklist，Phase 8-A Pilot 专用） | general | [memex] |
| [CHK11-homepage-deploy-check](CHK11-homepage-deploy-check.md) | 20 | 4 | 首页/部署可访问性标准化核验（L1–L6 六层检查体系；L1–L5 可 curl 自动化，L6 人工浏览器确认；BIRTH Phase 9-E 专用） | memex-admin | [aima] |
| [CHK12-chapter-integrity-check](CHK12-chapter-integrity-check.md) | 3 | 1 | Phase 4 章节导入后完整性检查（C01–C07：注册/type/label/book_seq/frontmatter/语料覆盖；支持 --fix 自动修复 pages.json） | all-wikis | [ggs] |
| [CHK13-deploy-verify](CHK13-deploy-verify.md) | 5 | 1 | 部署验证核验（域名/TLS/HTTP 状态/内容特征/静态资源，替代 Phase 4-D 人工检查） | all-wikis | [ggs] |

**③ 引用与编辑足迹**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [CHK8-citation-validity](CHK8-citation-validity.md) | 25 | 4 | 引用合法性五维核验（PN 格式/章节存在性/引文内容匹配/句子完整性/主题词相关性；EVV5 批量调用或独立使用） | general | [memex] |
| [CHK9-edit-trail-verify](CHK9-edit-trail-verify.md) | 8 | 1 | 编辑足迹核验（history/recent 足迹 T1/T2；出口质量门 E6，commit 前自动触发，仅报告不修复） | general | [memex] |

### COR · 语料校勘

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [COR1-text-integrity-lint](COR1-text-integrity-lint.md) | 30 | 2 | 标注完整性验证——去除标注符号后与底本逐字相同 | classical-chinese | [shiji-kb] |
| [COR2-multi-version-collation](COR2-multi-version-collation.md) | 50 | 1 | 多版本互校——对照多个权威版本确定定本 | classical-chinese | [shiji-kb] |
| [COR3-table-collation](COR3-table-collation.md) | 50 | 1 | 表格校勘——年表/世家类表格结构校勘 | classical-chinese | [shiji-kb] |
| [COR4-phonetic-annotate](COR4-phonetic-annotate.md) | 30 | 1 | 正音与拼音标注——特殊读音字词 \<ruby\> 标注 | classical-chinese | [shiji-kb] |
| [COR5-orthography-convert](COR5-orthography-convert.md) | 40 | 1 | 繁简体/异体字处理——建立规范化映射表 | classical-chinese | [shiji-kb] |
| [COR6-punctuation-collation](COR6-punctuation-collation.md) | 50 | 1 | 句读和标点校勘——AI断句 + 标点规范化 | classical-chinese | [shiji-kb] |
| [COR7-classical-translate](COR7-classical-translate.md) | 60 | 1 | 文言白话翻译——按 PN 段落翻译 | classical-chinese | [shiji-kb] |
| [COR8-annotation-symbol-lint](COR8-annotation-symbol-lint.md) | 20 | 2 | 标注符号合规检查——标点/标注/Markdown 分离 | classical-chinese | [shiji-kb] |
| [COR9-offline-citation-integrity](COR9-offline-citation-integrity.md) | 50 | 4 | 离线引文真实性检测（blockquote/引号文字与干净原文字符串验证，输出疑似幻觉引文） | classical-chinese | [shiji-kb] |
| [COR10-ocr-character-repair](COR10-ocr-character-repair.md) | 15 | 扫描 PDF 上下文感知 OCR 形近字/漏字/多字修复，diff 报告 + 置信度评分 | general | [] |

### EVV · 进化反思

EVV 是 wiki 结构的元层治理动作，专注于对页面 schema 和骨架的持续演化反思，无需等待固定的 W9 轮次。按功能分三级：**EVV1** 是只读诊断（反思报告，不改文件），发现高频节模式和字段缺口；**EVV2** 从高质量页面合成骨架模板，写入 `local/template/<type>-skeleton.md`；**EVV3** 审计字段演化（新兴字段、废弃字段、命名漂移），提出修订方案并更新 CLAUDE.md。三者形成 `反思 → 合成 → 演化` 的闭环，区别于 MTD3（W9 轮从单个高质量词条提炼图式）和 RFT（重排已有页面内容）。

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [EVV1-page-schema-reflection](EVV1-page-schema-reflection.md) | 30 | 4 | 类型 schema 反思（frontmatter 覆盖率 + 节结构分布，只输出报告不改文件） | general | [memex] |
| [EVV2-skeleton-synthesize](EVV2-skeleton-synthesize.md) | 45 | 1 | 从高质量页面合成骨架模板，写入 local/template/<type>-skeleton.md | general | [memex] |
| [EVV3-schema-field-evolve](EVV3-schema-field-evolve.md) | 40 | 3 | Frontmatter 字段演化审计（新兴/废弃/命名漂移，输出修订方案） | general | [memex] |
| [EVV4-taxonomy-decompose](EVV4-taxonomy-decompose.md) | 60 | 2 | 类型分类体系审计与分解规划（聚类分析 + CSV 输出，原 RFT6） | general | [memex] |
| [EVV5-type-pilot-reflect](EVV5-type-pilot-reflect.md) | 50 | 4 | Pilot 页反思：读取 15 个 pilot 页，更新类型模板 memory（EVV3 触发） | general | [memex] |
| [EVV6-type-template-meta-reflect](EVV6-type-template-meta-reflect.md) | 70 | 2 | 模板元反思：跨类型整合，生成统一骨架约定（EVV5 触发） | general | [memex] |
| [EVV7-type-fission-reflect](EVV7-type-fission-reflect.md) | 80 | 0 | 大型 type 裂变反思（内部异质性分析→拆分子 type→模板设计→批量迁移） | general | [wiki] |
| [EVV8-type-evolution](EVV8-type-evolution.md) | 20 | 5 | 类型体系演进式治理（重复检测、类型新增、迁移执行） | general | [three-body] |

### EVT · 事件提取

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [EVT1-event-extract](EVT1-event-extract.md) | 80 | 2 | 事件识别与提取——Schema驱动的事件要素抽取 | classical-chinese | [shiji-kb] |
| [EVT2-table-event-process](EVT2-table-event-process.md) | 40 | 0 | 十表专用事件处理——年表章节事件提取 | classical-chinese | [shiji-kb] |
| [EVT3-event-date-review](EVT3-event-date-review.md) | 40 | 0 | 事件年代审查——Agent多轮反思纠错 | classical-chinese | [shiji-kb] |
| [EVT4-verb-predicate-extract](EVT4-verb-predicate-extract.md) | 50 | 0 | 动词标注/谓词提取——动作/行为/状态标注 | classical-chinese | [shiji-kb] |

### FIX · 错误修复（P0 最高优先级）

FIX 是最高优先级的修复动作，在质量扫描或 Butler 监控发现问题后立即触发。按紧急程度和修复代价分五类，依次执行：

- **① 内容恢复** — 数据丢失类问题，须发现后当轮处理。涵盖节/引文/expand 损失恢复、修订历史回填、Git blob 救援
- **② 格式修复** — PN/公式/括号/结构验证等机械性问题，通常批量处理
- **③ Wikilink 修复** — Wikilink 合并/污染/误链等链接相关问题
- **④ 内容专项修复** — 年表/队列/表格/分节等特定内容修复
- **⑤ 语义与分类修复** — 需较高 LLM 推理代价，排在语义迭代阶段执行。涵盖类型审计、引文归因、类型体系演进

三者共享一个入口：**FIX5**（audit-repair-queue）扫描内容损失并填充 repair 队列，供其余 FIX 消费。

**① 内容恢复**（须在发现后当轮处理）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [FIX1-restore-lost-section](FIX1-restore-lost-section.md) | 2 | 2 | 从历史版本恢复丢失节 | general | [shiji-kb] |
| [FIX2-restore-citation-body](FIX2-restore-citation-body.md) | 3 | 2 | 恢复空洞引文节内容 | general | [shiji-kb] |
| [FIX3-revert-expand-loss](FIX3-revert-expand-loss.md) | 3 | 2 | 恢复 expand 导致的内容丢失 | general | [shiji-kb] |
| [FIX12-backfill-revision-history](FIX12-backfill-revision-history.md) | 25 | 6 | 批量回填修订历史（git log 解析 + 去重） | general | [shiji-kb] |
| [FIX22-git-lost-found-extract](FIX22-git-lost-found-extract.md) | 8 | 1 | Git 丢失 blob 救援（lost-found 提取分类） | general | [shiji-kb] |
| [FIX27-mtime-incremental-backfill](FIX27-mtime-incremental-backfill.md) | 15 | 0 | 基于文件 mtime 增量回填修订历史（与 FIX12 git log 模式互补） | general | [shiji-kb] |

**② 格式修复**（PN/公式/括号/结构验证）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [FIX10-pn-format-repair](FIX10-pn-format-repair.md) | 30 | 9 | PN 格式错误批量修复（顿号合并/斜线/全形斜线/括号内空格四类） | general | [shiji-kb] |
| [FIX21-formula-qa](FIX21-formula-qa.md) | 15 | 2 | 公式/数学排版 QA | general | [shiji-kb] |
| [FIX23-bracket-removal-repair](FIX23-bracket-removal-repair.md) | 15 | 1 | 【】括号去除修复（中文方括号清除） | general | [shiji-kb] |
| [FIX24-pn-structure-verify](FIX24-pn-structure-verify.md) | 15 | 4 | PN 段落结构验证与自动修复（跳跃编号/孤儿 PN/多段同号） | general | [aima] |
| [FIX26-pn-index-repair](FIX26-pn-index-repair.md) | 12 | 3 | PN 索引一致性修复（修复后执行 build_pn_source.py 重建索引） | general | [aima] |

**③ Wikilink 修复**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [FIX11-compound-wikilink-merge](FIX11-compound-wikilink-merge.md) | 40 | 3 | 复合词 Wikilink 合并修复（迭代 5 轮） | general | [shiji-kb] |
| [FIX14-bibtex-wikilink-repair](FIX14-bibtex-wikilink-repair.md) | 10 | 2 | BibTeX 块内 Wikilink 污染修复 | academic-text | [shiji-kb] |
| [FIX15-frontmatter-wikilink-repair](FIX15-frontmatter-wikilink-repair.md) | 10 | 3 | Frontmatter 纯文本字段 Wikilink 污染修复 | general | [shiji-kb] |
| [FIX16-wikilink-false-positive-purge](FIX16-wikilink-false-positive-purge.md) | 30 | 3 | 自动链接化误链批量清除（三道防线：黑名单/CJK 边界/英文边界） | general | [shiji-kb] |

**④ 内容专项修复**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [FIX4-fix-timeline-entry](FIX4-fix-timeline-entry.md) | 2 | 2 | 修复年表错误归属（shiji 专用） | classical-chinese | [shiji-kb] |
| [FIX5-audit-repair-queue](FIX5-audit-repair-queue.md) | 1 | 4 | 扫描内容损失，填充 repair 队列 | general | [shiji-kb] |
| [FIX13-office-table-duplicate-scan](FIX13-office-table-duplicate-scan.md) | 35 | 3 | 官职历任表重复/伪标题诊断（6 种误提取模式） | classical-chinese | [shiji-kb] |
| [FIX25-section-position-repair](FIX25-section-position-repair.md) | 15 | 1 | 古籍分节位置修复 | classical-chinese | [shiji-kb] |

**⑤ 语义与分类修复**（语义迭代阶段执行）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [FIX6-cot-text-repair](FIX6-cot-text-repair.md) | 40 | 6 | 链式推理文字检测与修复（AI wiki 专用） | general | [shiji-kb] |
| [FIX8-type-field-audit](FIX8-type-field-audit.md) | 30 | 6 | 页面类型字段系统性审计（特征词扫描检测误分类） | general | [shiji-kb] |
| [FIX9-quote-attribution-audit](FIX9-quote-attribution-audit.md) | 40 | 4 | 引文溯源与归因审计（PN 定位/归因/幻觉三层校验） | general | [shiji-kb] |
| [FIX17-citation-type-audit](FIX17-citation-type-audit.md) | 25 | 2 | 参考文献 citation_type 字段审计修复 | general | [shiji-kb] |
| [FIX18-citation-content-audit](FIX18-citation-content-audit.md) | 30 | 2 | 引文语义级精确审计 | general | [shiji-kb] |
| [FIX20-systematic-fix-loop](FIX20-systematic-fix-loop.md) | 40 | 3 | 批量系统性修复闭环 | general | [shiji-kb] |

### FLD · 字段/标签维护

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [FLD1-update-description](FLD1-update-description.md) | 5 | 7 | 填写 description 字段 | general | [shiji-kb] |
| [FLD2-reclassify](FLD2-reclassify.md) | 5 | 1 | 修正 type 字段 | general | [shiji-kb] |
| [FLD3-add-tags](FLD3-add-tags.md) | 5 | 1 | 补 tags 标签 | general | [shiji-kb] |
| [FLD4-books-field](FLD4-books-field.md) | 5 | 0 | 补出场书册字段（books） | literary-fiction | [three-body] |
| [FLD5-single-char-disambig](FLD5-single-char-disambig.md) | 10 | 1 | 单字页面消歧义改名（字→字\_(类别)） | general | [shiji-kb] |
| [FLD6-character-relation-standardize](FLD6-character-relation-standardize.md) | 30 | 1 | 人物关系字段标准化（father/spouse/employer wikilink） | literary-fiction | [three-body] |
| [FLD7-domain-field-backfill](FLD7-domain-field-backfill.md) | 30 | 2 | 领域语义字段批量回填（cat/event_type/dynasty 关键词推断） | general | [shiji-kb] |
| [FLD8-office-table-name-audit](FLD8-office-table-name-audit.md) | 40 | 1 | 官职历任表人名六维度周期审计 | classical-chinese | [shiji-kb] |
| [FLD9-query-field-normalize](FLD9-query-field-normalize.md) | 25 | 0 | QRY2 前置字段批量归一化（覆盖率 ≥ 30% 门控，避免 query 块渲染空表格；通用版 FLD7） | general | [] |

### HKP · 内务运维

HKP 是贯穿 wiki 全生命周期的日常运维动作，按阶段分五类。

**① 探测与调度**（每轮开始执行）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [HKP62-housekeeping-scan](HKP62-housekeeping-scan.md) | 60 | 7 | 全库健康扫描（死链/孤立文件/frontmatter 合规/分桶一致性） | general | [shiji-kb] |
| [HKP39-butler-task-diversity](HKP39-butler-task-diversity.md) | 15 | 2 | Butler 任务类型冷却（防止同类任务占满执行槽） | general | [shiji-kb] |
| [HKP41-deferred-items-tracking](HKP41-deferred-items-tracking.md) | 10 | 2 | 待审查清单跨轮追踪 | general | [shiji-kb] |

**② 格式与字段修复**（内容写入后立即运行）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [HKP13-format-check](HKP13-format-check.md) | 5 | 4 | 基础格式修复 | general | [shiji-kb] |
| [HKP22-page-format-check](HKP22-page-format-check.md) | 5 | 4 | 基础格式巡检 | general | [shiji-kb] |
| [HKP14-pn-placement-fix](HKP14-pn-placement-fix.md) | 15 | 2 | PN 位置修复（移入 blockquote） | general | [shiji-kb] |
| [HKP31-fix-dash-density](HKP31-fix-dash-density.md) | 20 | 12 | 破折号滥用修复（标点替换 + 分段） | general | [shiji-kb] |
| [HKP35-orphan-pn-merge](HKP35-orphan-pn-merge.md) | 15 | 2 | 孤独 PN 行合并（blockquote 内独立行 PN 归并） | general | [shiji-kb] |
| [HKP47-frontmatter-validation](HKP47-frontmatter-validation.md) | 15 | 3 | Frontmatter 字段校验（类型/值域/必填三级检测 + 自动修复） | general | [shiji-kb] |
| [HKP40-batch-fix-3phase](HKP40-batch-fix-3phase.md) | 20 | 2 | 批量质量问题三阶段修复（自动→TSV 审查→延迟） | general | [shiji-kb] |

**③ 内容深化**（按优先级排入队列）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [HKP2-enrich-stub](HKP2-enrich-stub.md) | 40 | 2 | 存根补内容（内务版） | general | [shiji-kb] |
| [HKP3-add-quote](HKP3-add-quote.md) | 20 | 1 | 补引文（内务版） | general | [shiji-kb] |
| [HKP7-add-section](HKP7-add-section.md) | 20 | 2 | 补必要节 | general | [three-body] |
| [HKP20-list-update](HKP20-list-update.md) | 30 | 3 | 列表页同步更新 | general | [shiji-kb] |
| [HKP23-place-map](HKP23-place-map.md) | 10 | 1 | 地名地图截图 | classical-chinese | [shiji-kb] |
| [HKP24-war-map](HKP24-war-map.md) | 10 | 1 | 战役地图截图 | classical-chinese | [shiji-kb] |
| [HKP34-high-citation-enrich](HKP34-high-citation-enrich.md) | 300 | 2 | 高引用页面并发深化（top-N 批量升级） | general | [three-body] |

**④ 系统治理**（多实例并行保障）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [HKP33-queue-cleanup](HKP33-queue-cleanup.md) | 30 | 2 | 队列过期条目清理（多实例并行后） | general | [shiji-kb] |
| [HKP38-soft-delete](HKP38-soft-delete.md) | 5 | 1 | 页面软删除（type=deleted 或转 REDIRECT） | general | [shiji-kb] |
| [HKP44-multi-instance-lock](HKP44-multi-instance-lock.md) | 50 | 2 | 多实例页面级锁管理 | general | [shiji-kb] |
| [HKP45-stale-lock-cleanup](HKP45-stale-lock-cleanup.md) | 20 | 2 | 孤立锁清理与补录 | general | [shiji-kb] |
| [HKP48-evaluation-dedup-cache](HKP48-evaluation-dedup-cache.md) | 30 | 1 | 评估结果跨实例去重缓存 | general | [shiji-kb] |
| [HKP49-cleanup-orphan-files](HKP49-cleanup-orphan-files.md) | 8 | 0 | 孤立文件清理（文件名 vs frontmatter id 不一致检测） | general | [shiji-kb] |

**⑤ 发布**（里程碑节点执行）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [HKP27-publish](HKP27-publish.md) | 20 | 2 | 发布 Wiki | general | [shiji-kb] |

### IMG · 配图

**① 人物肖像**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [IMG6-extract-corpus-portrait](IMG6-extract-corpus-portrait.md) | 20 | 1 | 从书稿提取人物肖像注入（corpus 图片标记→person 词条 image 字段） | general | [shiji-kb] |
| [IMG7-batch-fetch-portrait](IMG7-batch-fetch-portrait.md) | 3 | 0 | Wikimedia 人物肖像批量获取（英文名→Wikipedia API→image 字段） | general | [ai-history, general] |
| [IMG8-batch-image-quality](IMG8-batch-image-quality.md) | 15 | 2 | 批量插图质量修复 | general | [shiji-kb] |
| [IMG10-find-fig-by-context](IMG10-find-fig-by-context.md) | 15 | 2 | 基于图注+上下文从 chapter 文件寻找配图（只为直接相关页面配图） | academic-text | [aima] |

**② 书籍封面**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [IMG2-fetch-book-cover](IMG2-fetch-book-cover.md) | 2 | 2 | 获取书籍封面 | general | [shiji-kb] |
| [IMG5-fetch-book-cover](IMG5-fetch-book-cover.md) | 5 | 0 | 书封图片获取注入（Open Library/Google Books，supersedes IMG2-fetch-book-cover） | general | [ai-history, general] |

**③ 地图与 SVG**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [IMG3-add-war-map](IMG3-add-war-map.md) | 5 | 1 | 战役地图截图 | classical-chinese | [shiji-kb] |
| [IMG4-design-svg](IMG4-design-svg.md) | 5 | 2 | 为页面设计 SVG 配图 | general | [shiji-kb] |
| [IMG9-historical-map](IMG9-historical-map.md) | 15 | 0 | 从历史地图集裁切地图截图（place/state 页面） | classical-chinese | [shiji-kb] |

**④ 通用配图与 QA**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [IMG1-fetch-image](IMG1-fetch-image.md) | 5 | 4 | Wikimedia 获取图片（featured 专用） | general | [shiji-kb] |
| [IMG2-gen-image-prompt](IMG2-gen-image-prompt.md) | 3 | 1 | 生成 AI 生图提示词 | general | [shiji-kb] |
| [IMG11-image-caption-qa](IMG11-image-caption-qa.md) | 5 | 1 | 插图 caption 完整性 QA（冒号数/caption 存在性/图片文件存在；集成至 /comply） | all-wikis | [aima] |
| [IMG12-favicon-generate](IMG12-favicon-generate.md) | 15 | 0 | 从 Wiki 品牌色生成多尺寸 Favicon（SVG/ICO/Apple Touch） | general | [wiki] |

### KLG · 知识库管驭

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [KLG1-granularity-standardize](KLG1-granularity-standardize.md) | 80 | 1 | 知识颗粒度标准化——SKU设计 | general | [shiji-kb] |
| [KLG2-coverage-gap-analysis](KLG2-coverage-gap-analysis.md) | 60 | 2 | 覆盖度缺口分析——实体/事件/关系覆盖率 | general | [shiji-kb] |
| [KLG3-token-cost-optimize](KLG3-token-cost-optimize.md) | 30 | 0 | Token成本优化——提示词/缓存/批量 | general | [shiji-kb] |
| [KLG4-accuracy-evaluate](KLG4-accuracy-evaluate.md) | 50 | 4 | 正确性评估——抽样/指标/质量报告 | general | [shiji-kb] |
| [KLG5-table-reflective-extract](KLG5-table-reflective-extract.md) | 50 | 1 | 表格数据反思迭代提取——多轮收敛 | general | [shiji-kb] |
| [KLG6-confidence-calibrate](KLG6-confidence-calibrate.md) | 30 | 2 | 置信度函数标定——综合多重信号分配可信度 | general | [shiji-kb] |
| [KLG7-content-gap-analysis](KLG7-content-gap-analysis.md) | 10 | 2 | 内容缺口智能分析（TF-IDF 段落→页面匹配） | general | [three-body] |

### MEA · 度量统计

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [MEA1-coverage-statistics](MEA1-coverage-statistics.md) | 15 | 1 | 内容覆盖度统计（页面/质量/字段填充率/内容深度） | general | [shiji-kb] |
| [MEA2-pn-coverage-mapping](MEA2-pn-coverage-mapping.md) | 8 | 4 | PN 全覆盖映射表（pn_coverage/pn_uncovered/page_pn_stats） | general | [three-body] |
| [MEA3-pn-gap-priority](MEA3-pn-gap-priority.md) | 20 | 4 | PN 缺口优先级分析（关键词指纹匹配，assign/create_new 两类建议） | general | [three-body] |
| [MEA4-knowledge-k-metric](MEA4-knowledge-k-metric.md) | 5 | 0 | Wiki 知识量 K 值快照（N×Q̄×D，跨版本成熟度比较） | general | [ai-history, general] |

### LNK · 链接管理

LNK 管理 wiki 内部链接网络的完整生命周期，按操作类型分四类。

**① 建链**（新建各类链接）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNK1-stub](LNK1-stub.md) | 40 | 4 | 建最小存根 | general | [shiji-kb] |
| [LNK3-add-alias](LNK3-add-alias.md) | 5 | 3 | 加别名到 aliases 字段 | general | [shiji-kb] |
| [LNK8-add-related](LNK8-add-related.md) | 10 | 2 | 补相关词条节 | general | [shiji-kb] |
| [LNK9-cross-link](LNK9-cross-link.md) | 10 | 2 | 互链关联页面 | general | [shiji-kb] |
| [LNK10-add-redirect](LNK10-add-redirect.md) | 5 | 1 | 建重定向页 | general | [shiji-kb] |
| [LNK11-see-also](LNK11-see-also.md) | 5 | 3 | 详细参见增补 | general | [shiji-kb] |
| [LNK18-create-missing-redirects](LNK18-create-missing-redirects.md) | 5 | 0 | 缺失页面批量创建 redirect（JSON 映射驱动） | general | [shiji-kb] |
| [LNK19-backlinks-rebuild](LNK19-backlinks-rebuild.md) | 10 | 运行 build_backlinks.py 重建反向链接索引 | general | [] |

**② 修链**（修复断链与边界问题）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNK2-fix-links](LNK2-fix-links.md) | 10 | 4 | 修复 broken wikilinks | general | [shiji-kb] |
| [LNK4-disambig-link-fix](LNK4-disambig-link-fix.md) | 15 | 0 | 消歧义驱动的断链修复（同词多义场景） | general | [shiji-kb] |
| [LNK5-high-freq-redirect](LNK5-high-freq-redirect.md) | 10 | 1 | 高频断链别名建 REDIRECT 页（≥8 次触发） | general | [shiji-kb] |
| [LNK12-wikilink-integrity](LNK12-wikilink-integrity.md) | 30 | 2 | 单词内部 wikilink 检测与修复 | general | [shiji-kb] |
| [LNK13-wikilink-bonding](LNK13-wikilink-bonding.md) | 30 | 2 | Wikilink 词边界审计修复（[[A]]的B→[[A的B]]） | general | [shiji-kb] |
| [LNK16-cross-project-skill-port](LNK16-cross-project-skill-port.md) | 20 | 3 | 跨项目技能移植（差异分析 + local/覆盖文件生成） | general | [shiji-kb] |

**③ 内容专项链接**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNK6-corpus-volume-wikify](LNK6-corpus-volume-wikify.md) | 30 | 1 | 语料卷页专项 Wikify（Append-Only 约束） | general | [shiji-kb] |
| [LNK7-book-title-wikilink](LNK7-book-title-wikilink.md) | 20 | 1 | 书名/论文名 wikilink 标注 | general | [shiji-kb] |

**④ 链接审计**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNK14-union-audit](LNK14-union-audit.md) | 30 | 3 | REDIRECT 合并完整性审计 | general | [shiji-kb] |
| [LNK15-alias-namespace-dedup](LNK15-alias-namespace-dedup.md) | 25 | 3 | 别名命名空间去重 | general | [shiji-kb] |
| [LNK17-inline-disambig-note](LNK17-inline-disambig-note.md) | 20 | 1 | 行内消歧注注入（同名异人首次出现旁注"按：..."） | general | [shiji-kb] |

### LNT · 格式检查

LNT 对 wiki 页面和语料做格式合规性检查，按检查对象分三类。

**① 段落、标点与列表**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNT1-paragraph-format-lint](LNT1-paragraph-format-lint.md) | 20 | 3 | 段落格式质量检查（引号完整性/平行结构/过度分段） | general | [shiji-kb] |
| [LNT2-punctuation-format-lint](LNT2-punctuation-format-lint.md) | 15 | 4 | 标点格式质量检查（全角/半角/引号配对/间距） | general | [shiji-kb] |
| [LNT5-table-format-lint](LNT5-table-format-lint.md) | 5 | 2 | Markdown 表格格式检查（CJK 宽字符感知对齐） | general | [shiji-kb] |
| [LNT6-lint-list-spacing](LNT6-lint-list-spacing.md) | 5 | 2 | epub→Pandoc 列表标记后缺失空格修复（数字序号/节号/实心点） | general | [aima] |
| [LNT7-quote-break-repair](LNT7-quote-break-repair.md) | 10 | 2 | 段首引号碎片修复（」/』开头段落合并回上一段） | general | [honglou] |
| [LNT9-partial-wikilink-lint](LNT9-partial-wikilink-lint.md) | 10 | 2 | 英文单词内部 wikilink 检查（GR[[OSS]]BERG 类问题） | general | [ai-history] |
| [LNT3-frontmatter-integrity](LNT3-frontmatter-integrity.md) | 10 | 3 | Frontmatter 结构完整性检查（技能/基因定义文件） | general | [shiji-kb] |

**② 脚注、OCR 与 HTML**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNT4-html-quality-lint](LNT4-html-quality-lint.md) | 8 | 1 | HTML 质量检查（结构/编码/标题/资源引用） | general | [shiji-kb] |
| [LNT10-footnote-position-lint](LNT10-footnote-position-lint.md) | 12 | 2 | 脚注位置与配对检查（epub散落脚注→章末；[^N]配对验证） | general | [aima, shiji-kb] |
| [LNT11-footnote-completeness](LNT11-footnote-completeness.md) | 10 | 5 | 脚注完整性验证（TXT 路径脚注标记总数 vs MD 脚注定义数对比） | general | [aima] |
| [LNT12-non-latin-ocr](LNT12-non-latin-ocr.md) | 15 | 4 | 非拉丁字符 OCR 核验（CJK/数学/特殊符号误识别检测） | general | [aima] |
| [LNT14-empty-wikilink-lint](LNT14-empty-wikilink-lint.md) | 4 | 1 | 空 wikilink 检查与修复（`[[]]` 空链及 `[[]][[词条]]` 粘连两类；支持分桶目录） | general | [memex] |
| [LNT15-block-format-lint](LNT15-block-format-lint.md) | 5 | 2 | `:::` 区块格式统一 lint（检查并自动修复区块周围空行和空格规范问题） | general | [ggs] |
| [LNT16-bucket-structure-lint](LNT16-bucket-structure-lint.md) | 10 | 0 | pages/history 分桶结构检查与修复（检出根目录直放文件，用 page_bucket() 移入正确分桶并重建 registry；BIRTH/GROW 每 Phase 开始时执行） | general | [] |
| [LNT17-alias-conflict-lint](LNT17-alias-conflict-lint.md) | 5 | 1 | alias 冲突检测与修复（扫描所有页面 frontmatter alias 冲突，支持 auto-fix 和人工决策） | general | [] |

**③ 古籍与标注符号**（classical-chinese 专项）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [LNT8-classical-format-lint](LNT8-classical-format-lint.md) | 25 | 1 | 古籍格式专项检查（赞文/标题编号/分节位置/段落编号完整性） | classical-chinese | [shiji-kb] |
| [LNT13-annotation-symbol-cleanup](LNT13-annotation-symbol-cleanup.md) | 30 | 2 | 标注符号清理（KG 泄漏的〖◆〗〖;〗⟦⟧等还原为干净文本/wikilink） | classical-chinese | [shiji-kb] |

### MTD · 方法论

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [MTD1-create-skill](MTD1-create-skill.md) | 120 | 2 | 创建方法论 skill 类型页 | general | [shiji-kb] |
| [MTD3-page-schema-template](MTD3-page-schema-template.md) | 45 | 3 | 页面细分类型图式反思与模板积累（W9 触发） | general | [shiji-kb] |
| [MTD4-practice-distill](MTD4-practice-distill.md) | 20 | 3 | 实践知识持续沉淀 | general | [shiji-kb] |

### NER · 实体消歧与分类

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [NER1-person-disambig](NER1-person-disambig.md) | 80 | 2 | 人名消歧——同名异人/异名同人映射 | classical-chinese | [shiji-kb] |
| [NER2-render-publish](NER2-render-publish.md) | 30 | 0 | 实体标注渲染与发布——HTML可视化 + GitHub Pages | classical-chinese | [shiji-kb] |
| [NER3-time-entity-disambig](NER3-time-entity-disambig.md) | 50 | 0 | 时间实体消歧——纪年→公元年映射 | classical-chinese | [shiji-kb] |
| [NER4-place-classify](NER4-place-classify.md) | 30 | 0 | 地名二级分类——水域/山脉/郡/县等14类 | classical-chinese | [shiji-kb] |
| [NER5-official-classify](NER5-official-classify.md) | 30 | 0 | 官职二级分类——三公/九卿/军职等21类 | classical-chinese | [shiji-kb] |
| [NER6-person-classify](NER6-person-classify.md) | 40 | 0 | 人物二级分类——帝王/将相/谋臣等16类 + alias合并 | classical-chinese | [shiji-kb] |
| [NER7-state-classify](NER7-state-classify.md) | 20 | 0 | 邦国二级分类——诸侯国/王国/帝国等11类 | classical-chinese | [shiji-kb] |

### NEW · 新建内容

NEW 覆盖所有新建页面场景，通常由 SCN 发现队列驱动触发。按内容类型分四类：**通用词条建页**（NEW1 基本页；NEW14 分类索引；NEW26 年份索引；NEW27 技术时间线；NEW28 国家索引；NEW34 静态分类；NEW30 字段批量回填；NEW36 精品样板页）适用于所有 wiki，在 SCN 发现后排队执行；**古籍专项建页**（NEW16 官职历任；NEW17 君主列表；NEW18/21 年份/年号；NEW19 同名消歧；NEW20 成语典故；NEW22 历史名句；NEW33 政权）配合 NER/COR/RSN 系列输出，在实体分类完成后触发；**文学虚构建页**（NEW5 诗词；NEW8 金句；NEW9 纪元；NEW12 人物分类树；NEW13 虚构科技；NEW31/32/35 科学桥接/社会风貌/虚构年表）为 honglou 和 three-body 专用；**学术类建页**（NEW24 机构；NEW25 概念）为 ai-history 专用。NEW10/11 本体与人物群体建页是 NER 完成后的升格步骤；NEW15 自提案是 Butler W5 反思阶段的自演进机制。

**① 通用词条建页**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [NEW1-create-page](NEW1-create-page.md) | 100 | 20 | 新建 basic/standard 页面 | general | [shiji-kb] |
| [NEW14-category-index-build](NEW14-category-index-build.md) | 25 | 3 | 分类索引页构建（≥10 词条触发，::: query 动态聚合） | general | [shiji-kb] |
| [NEW15-dream-round-proposal](NEW15-dream-round-proposal.md) | 60 | 1 | 梦境轮次自提案（每 3 次 W5 反思触发，基因自发现） | general | [shiji-kb] |
| [NEW26-year-page-build](NEW26-year-page-build.md) | 25 | 1 | 年份索引页建页（四类 ::: query） | general | [shiji-kb] |
| [NEW27-timeline-page-build](NEW27-timeline-page-build.md) | 30 | 2 | 技术领域时间线页建页（≥8 词条且跨≥3 年代触发） | general | [shiji-kb] |
| [NEW28-country-page-build](NEW28-country-page-build.md) | 15 | 1 | 国家索引页建页（人物+机构双 query 块） | general | [shiji-kb] |
| [NEW30-field-batch-populate](NEW30-field-batch-populate.md) | 30 | 1 | 实体字段批量参数化回填 | general | [three-body] |
| [NEW34-static-category-build](NEW34-static-category-build.md) | 6 | 1 | 静态分类索引页生成（每类型一页，按 ID 排序） | general | [three-body] |
| [NEW36-seed-showcase-build](NEW36-seed-showcase-build.md) | 60 | 0 | 首批 10–15 页 quality:featured 精品样板奠基 | general | [所有新建 wiki BIRTH 阶段] |

**② 本体与群体升格**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [NEW10-entity-ontology-build](NEW10-entity-ontology-build.md) | 100 | 2 | 实体分类本体构建（迭代反思法，10 轮精度收敛） | general | [shiji-kb] |
| [NEW11-person-group-overview](NEW11-person-group-overview.md) | 80 | 1 | 人物群体总结页（同类型≥5 页时建 type=overview） | general | [shiji-kb] |

**③ 古籍专项建页**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [NEW16-office-page-build](NEW16-office-page-build.md) | 150 | 1 | 官职历任者页构建（五正则模式提取 + is_valid_name 六维过滤） | classical-chinese | [shiji-kb] |
| [NEW17-ruler-list-page](NEW17-ruler-list-page.md) | 200 | 2 | 君主列表综述页（政权完整君主列表 + 传承关系树） | classical-chinese | [shiji-kb] |
| [NEW18-year-page](NEW18-year-page.md) | 80 | 1 | 历史年份页（三重纪年干支/年号/西元） | classical-chinese | [shiji-kb] |
| [NEW19-homonym-disambig](NEW19-homonym-disambig.md) | 60 | 4 | 同名实体消歧义处理（主体策略 + 全加后缀策略，行内注格式） | classical-chinese | [shiji-kb] |
| [NEW20-idiom-page](NEW20-idiom-page.md) | 60 | 1 | 历史典故成语词条（verify_idiom_in_corpus 双路验证） | classical-chinese | [shiji-kb] |
| [NEW21-reign-era-page](NEW21-reign-era-page.md) | 60 | 1 | 年号词条建页 | classical-chinese | [shiji-kb] |
| [NEW22-historical-quote-page](NEW22-historical-quote-page.md) | 50 | 1 | 历史名句词条（type=名句，PN 精确定位 + 臣光曰专项） | classical-chinese | [shiji-kb] |
| [NEW33-regime-page-build](NEW33-regime-page-build.md) | 25 | 1 | 政权页面构建 | classical-chinese | [shiji-kb] |

**④ 文学虚构建页**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [NEW5-poem-batch-create](NEW5-poem-batch-create.md) | 150 | 0 | 批量诗词专属页面建页（含全文） | literary-fiction | [shiji-kb] |
| [NEW8-quote-page](NEW8-quote-page.md) | 60 | 2 | 独立金句词条页（type=quote，含 PN 定位） | general | [three-body] |
| [NEW9-era-page](NEW9-era-page.md) | 40 | 1 | 虚构宇宙纪元页（type=era） | sci-fi | [three-body] |
| [NEW12-character-taxonomy](NEW12-character-taxonomy.md) | 100 | 1 | 人物多维度精细分类树（粗粒度 tag 精化升级） | literary-fiction | [three-body] |
| [NEW13-fictional-tech-page](NEW13-fictional-tech-page.md) | 35 | 1 | 虚构科技词条三层模板（原理/叙事功能/宇宙学意义） | sci-fi | [three-body] |
| [NEW31-science-reality-bridge](NEW31-science-reality-bridge.md) | 25 | 1 | 科学现实桥接（三体系列与现实科技对照） | sci-fi | [three-body] |
| [NEW32-social-fabric-synthesis](NEW32-social-fabric-synthesis.md) | 30 | 1 | 社会风貌综合页面构建 | literary-fiction | [three-body] |
| [NEW35-fictional-chronology-build](NEW35-fictional-chronology-build.md) | 120 | 0 | 虚构纪元年表构建（跨章事件时间轴） | literary-fiction | [three-body] |

**⑤ 学术类建页**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [NEW24-organization-page-build](NEW24-organization-page-build.md) | 60 | 1 | 机构词条建页（时间线/主题/双锚点三种叙事策略） | academic-text | [shiji-kb] |
| [NEW25-concept-page-build](NEW25-concept-page-build.md) | 40 | 1 | 概念词条建页（algorithm/paradigm/test 三类导语，发展历程时间表） | academic-text | [shiji-kb] |

### ONT · 本体构造

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [ONT1-entity-to-class](ONT1-entity-to-class.md) | 60 | 3 | 实体→本体升格——分类树→OWL/RDF TTL | general | [shiji-kb] |
| [ONT2-bottom-up-taxonomy](ONT2-bottom-up-taxonomy.md) | 80 | 2 | Bottom-Up概念分类树——实例→归纳→拆分/合并 | general | [shiji-kb] |
| [ONT3-type-classify](ONT3-type-classify.md) | 10 | 0 | 兜底类型判定（fallback 类型归类） | general | [memex] |
| [ONT4-type-system-reclassify](ONT4-type-system-reclassify.md) | 50 | 2 | 类型系统扩展与批量迁移 | general | [shiji-kb] |
| [ONT5-type-evolution](ONT5-type-evolution.md) | 0 | 0 | 类型体系演进（已废弃，由 EVV8 取代） | general | [memex] |

### PRJ · 项目管理

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [PRJ1-issue-track](PRJ1-issue-track.md) | 20 | 1 | Issue管理——7类分类 + 需求/问题跟踪 | general | [shiji-kb] |
| [PRJ2-git-version-control](PRJ2-git-version-control.md) | 10 | 1 | Git版本管理——原子提交 + 规范message | general | [shiji-kb] |
| [PRJ3-changelog-maintain](PRJ3-changelog-maintain.md) | 15 | 2 | CHANGELOG维护——版本变更 + 里程碑 | general | [shiji-kb] |
| [PRJ4-file-org-standardize](PRJ4-file-org-standardize.md) | 15 | 0 | 文件组织规范——目录结构 + 分类决策树 | general | [shiji-kb] |
| [PRJ5-skill-engineering](PRJ5-skill-engineering.md) | 30 | 1 | Skill工程化——经验提炼 + 质量检查 | general | [shiji-kb] |
| [PRJ6-cost-time-track](PRJ6-cost-time-track.md) | 10 | 0 | 成本与时间统计——Token/工时/效率报告 | general | [shiji-kb] |
| [PRJ7-build-dist](PRJ7-build-dist.md) | 10 | 3 | 发布 dist 构建（memex 引擎打包发布） | memex-admin | [memex] |
| [PRJ8-law-update](PRJ8-law-update.md) | 10 | 1 | 安全更新 LAW.md（触发条件/允许操作/宪法合规检查/提交规范） | general | [aima] |

### PRE · 预处理

PRE 是 butler 正式启动前的数据库构建准备步骤，按处理对象分四类。

> **PN 检索链路**：PRE7（PN 编号）→ PRE20（构建 pn-source.json）→ `corpus_search` / `ln2pn` / `pn_verify` 等工具均从 `data/pn-source.json` 查 PN，不再扫描 wiki 页面。

**① 文本基础处理**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [PRE1-build-sentence-index](PRE1-build-sentence-index.md) | 5 | 6 | 句子库构建 | general | [shiji-kb] |
| [PRE2-split-long-paragraph](PRE2-split-long-paragraph.md) | 3 | 9 | 超长段落语义拆分 | general | [shiji-kb] |
| [PRE6-corpus-linebreak-repair](PRE6-corpus-linebreak-repair.md) | 15 | 9 | PDF OCR 书稿伪换行修复 | general | [shiji-kb] |
| [PRE7-chapter-pn-assign](PRE7-chapter-pn-assign.md) | 40 | 7 | 章节段落 PN 编号全量标注 | general | [shiji-kb] |
| [PRE20-build-pn-source](PRE20-build-pn-source.md) | 3 | 4 | PN 统一检索源构建（pn-source.json，PRE7 后执行） | general | [aima] |
| [PRE9-corpus-ocr-qa](PRE9-corpus-ocr-qa.md) | 40 | 6 | 语料 OCR 质量保证 | general | [shiji-kb] |
| [PRE21-corpus-final-format-qa](PRE21-corpus-final-format-qa.md) | 5 | 2 | 语料终稿 9 维格式质检（标题空格/编码/括号配对/中英边界/断行/数字/工具残留/序号跳跃/标题层级；只报告，人工修正） | all-wikis | [ggs] |
| [PRE22-corpus-pre-lint](PRE22-corpus-pre-lint.md) | 5 | 4 | 语料预处理前 7 维格式扫描（编码/空行/断行/括号/标记/工具残留/图片） | general | [aima] |
| [PRE23-build-place-coords](PRE23-build-place-coords.md) | 5 | 0 | 从 pages/ coords 字段构建 place_coords.json（路线/地图插件数据源） | general | [memex] |
| [PRE9M-multi-file-format-qa](PRE9M-multi-file-format-qa.md) | 40 | 1 | 多文件语料集合格式一致性扫描（命名/层级/编码/分段/双语对齐一致性检查） | corpus | [] |

**② 结构化标注**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [PRE3-entity-count-aggregate](PRE3-entity-count-aggregate.md) | 30 | 3 | 实体出现次数三层聚合（canonical 合并/去重/粒度统一） | general | [shiji-kb] |
| [PRE4-temporal-anchor](PRE4-temporal-anchor.md) | 50 | 1 | 叙事年份→公元年映射（五层消歧策略） | classical-chinese | [shiji-kb] |
| [PRE8-chapter-semantic-sectioning](PRE8-chapter-semantic-sectioning.md) | 50 | 2 | 章节语义分节 | classical-chinese | [shiji-kb] |
| [PRE10-dialogue-visual-format](PRE10-dialogue-visual-format.md) | 20 | 2 | 对话/引文视觉格式标准化 | literary-fiction | [three-body] |
| [PRE11-entity-annotation-pipeline](PRE11-entity-annotation-pipeline.md) | 200 | 0 | 实体标注五阶段流水线（含 18 类 Token 标注） | classical-chinese | [shiji-kb] |

**③ 格式规范化**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [PRE5-schema-migrate](PRE5-schema-migrate.md) | 40 | 2 | Wiki 规范版本迁移（frontmatter/type/格式系统性升级） | general | [shiji-kb] |
| [PRE12-normalize-pandoc-spans](PRE12-normalize-pandoc-spans.md) | 10 | 2 | epub→Pandoc {.class} span 语法转 CommonMark（11 种转换规则） | general | [aima] |
| [PRE13-normalize-fig-blocks](PRE13-normalize-fig-blocks.md) | 8 | 3 | {.fig-num} 图注转 :::image 语义块（含图号/标题结构化） | general | [aima] |
| [PRE14-normalize-table-blocks](PRE14-normalize-table-blocks.md) | 10 | 3 | grid/pipe table 转 :::table 语义块（含 caption 检测） | general | [aima] |

**④ 图片与 PDF**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [PRE15-image-qa](PRE15-image-qa.md) | 20 | 3 | 语料图片质量检查（分辨率/可读性/重复/缺失四类） | general | [aima] |
| [PRE16-image-table-transcription](PRE16-image-table-transcription.md) | 30 | 4 | 图片即表格转录（OCR + 结构化提取） | general | [aima] |
| [PRE17-pdf-dual-extract](PRE17-pdf-dual-extract.md) | 20 | PDF 双路径提取（TXT 真值基准 + ppx 结构化 MD） | general | [] |
| [PRE18-heading-structure-rebuild](PRE18-heading-structure-rebuild.md) | 25 | ppx 扁平标题层级重建（对照目录映射为 4 级结构） | general | [] |
| [PRE19-epub-to-txt](PRE19-epub-to-txt.md) | 5 | epub 语料文本提取（spine 顺序 XHTML → corpus/raw.txt，无需 OCR） | general | [] |

### QLT · 质量审计

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [QLT1-quality-audit](QLT1-quality-audit.md) | 100 | 5 | 随机质量抽查 | general | [shiji-kb] |
| [QLT4-stub-triage](QLT4-stub-triage.md) | 30 | 2 | 存根优先级排序 | general | [shiji-kb] |
| [QLT6-size-loss-detection](QLT6-size-loss-detection.md) | 3 | 5 | 字数损失危机检测（每次 edit 后强制执行，三级阈值） | general | [shiji-kb] |
| [QLT7-list-page-gap](QLT7-list-page-gap.md) | 20 | 4 | 列表页成员缺口检测 | general | [shiji-kb] |
| [QLT9-editorial-quality-gate](QLT9-editorial-quality-gate.md) | 15 | 3 | 编辑质量治理/废话检测 | general | [shiji-kb] |
| [QLT10-quality-assessment-7d](QLT10-quality-assessment-7d.md) | 7 | 1 | 7 维质量评分（完整/引用/多角度/叙事/互联/分析/数据） | general | [three-body] |
| [QLT11-editorial-fluff-detection](QLT11-editorial-fluff-detection.md) | 5 | 2 | 废话三类检测（T1复读/T2评价语/T3阐释性提升） | general | [three-body] |
| [QLT12-random-sample-diagnosis](QLT12-random-sample-diagnosis.md) | 20 | 3 | 随机抽样诊断（随机5页×8项清单，问题写入队列，本轮不直接修复） | general | [shiji-kb] |

### QRY · 语义查询

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [QRY1-group-by-query-refactor](QRY1-group-by-query-refactor.md) | 20 | 0 | 统计页 group_by query 改造（静态列表→动态 ::: query） | general | [shiji-kb] |
| [QRY2-query-page-create](QRY2-query-page-create.md) | 30 | 1 | 新建 Query 聚合页（type=list，::: query 块为主体；需先执行 FLD9 检查字段覆盖率，建后执行 QRY3 检查） | general | [] |
| [QRY3-query-block-lint](QRY3-query-block-lint.md) | 15 | 0 | query 块完整性与语法检查（Q1 缺空格/Q2 未关闭/Q3 未知字段/Q4 空结果预测/Q5 非法 display/Q6 字段列表/Q7 YAML 错误/Q8 NOT NULL 格式） | general | [] |

### QUO · 引文标注

QUO 覆盖从基础引文补充到深度文学注析的全范围引用标注，按操作性质分四类。

**① 补引文**（新增引文内容）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [QUO1-add-quote](QUO1-add-quote.md) | 20 | 4 | 补原文 blockquote 引文块 | general | [shiji-kb] |
| [QUO2-add-pn-citations](QUO2-add-pn-citations.md) | 15 | 4 | 补行内 PN 引注 | general | [shiji-kb] |
| [QUO3-add-section](QUO3-add-section.md) | 30 | 1 | 补以引文为主体的新节 | general | [shiji-kb] |
| [QUO4-enrich-original-quote](QUO4-enrich-original-quote.md) | 30 | 2 | 总结式 PN 升级为 blockquote | general | [honglou] |
| [QUO9-empty-bracket-repair](QUO9-empty-bracket-repair.md) | 10 | 2 | 批量建页空括号引文修复 | general | [shiji-kb] |

**② 引文核验与修复**（质量检查）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [QUO6-pn-verify](QUO6-pn-verify.md) | 15 | 6 | 核验 PN 引注正确性 | general | [shiji-kb] |
| [QUO7-pn-format-lint](QUO7-pn-format-lint.md) | 10 | 10 | PN 引注格式全库巡检 | general | [three-body] |
| [QUO8-citation-relevance-audit](QUO8-citation-relevance-audit.md) | 30 | 5 | 引文相关性逐页审查与替换 | general | [shiji-kb] |
| [QUO10-cross-chapter-pn-verify](QUO10-cross-chapter-pn-verify.md) | 20 | 9 | 跨章 PN 与引文语义一致性核验 | general | [shiji-kb] |
| [QUO21-pn-sentence-alignment-check](QUO21-pn-sentence-alignment-check.md) | 30 | 6 | PN 块句子对齐检测（修正摘录首句而非含实体名句的系统性错误） | classical-chinese | [shiji-kb] |
| [QUO22-assertion-pn-density-fix](QUO22-assertion-pn-density-fix.md) | 40 | 7 | 断言 PN 密度修复（叙述句/PN 比>5 的页面为关键断言追加行内 PN 引注） | classical-chinese | [shiji-kb] |
| [QUO23-inline-pn-assertion-verify](QUO23-inline-pn-assertion-verify.md) | 35 | 行内 PN 断言语义核验（正文断言关键词在 pn-source 对应段落中的覆盖率检测） | general | [] |
| [QUO24-pn-accuracy-audit](QUO24-pn-accuracy-audit.md) | 30 | PN 引文准确性审计（全库 blockquote 相似度审计，发现漂移问题） | general | [] |

**③ 文学/诗词专项**（literary-fiction）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [QUO5-poem-annotate](QUO5-poem-annotate.md) | 25 | 2 | 诗词逐句注析（honglou 专用） | literary-fiction | [three-body] |
| [QUO11-poem-prophecy](QUO11-poem-prophecy.md) | 25 | 2 | 诗词谶语与应验标注（伏笔跨章关联） | literary-fiction | [three-body] |
| [QUO12-poly-genres-annotate](QUO12-poly-genres-annotate.md) | 30 | 1 | 多文体韵文差异化注析（曲/谜/对联/诔文/联句） | literary-fiction | [three-body] |
| [QUO13-gloss-citation](QUO13-gloss-citation.md) | 20 | 1 | 传统注疏引文标注（脂批/集注/朱批） | literary-fiction | [three-body] |
| [QUO14-textual-criticism](QUO14-textual-criticism.md) | 15 | 2 | 引文版本来源标注（多版本差异处理） | literary-fiction | [three-body] |
| [QUO15-poet-signature](QUO15-poet-signature.md) | 25 | 1 | 诗人风格与人物性格映射（人物↔诗词互见） | literary-fiction | [three-body] |
| [QUO18-foreshadowing-track](QUO18-foreshadowing-track.md) | 30 | 2 | 伏笔/互见发现标注 | general | [three-body] |
| [QUO19-genre-deep-annotation](QUO19-genre-deep-annotation.md) | 25 | 1 | 特殊文体深度解析 | literary-fiction | [three-body] |

**④ 跨章深度标注**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [QUO16-cross-volume-pn-arc](QUO16-cross-volume-pn-arc.md) | 35 | 1 | 跨卷 PN 引文弧线规划（起→转→结叙事弧） | general | [shiji-kb] |
| [QUO17-full-prose-citation](QUO17-full-prose-citation.md) | 25 | 1 | 整篇散文/诏令全文引用（不截断，嵌套 blockquote+PN 标注） | general | [shiji-kb] |
| [QUO20-entity-citation-search](QUO20-entity-citation-search.md) | 30 | 2 | 基于实体标注的结构化引文检索 | classical-chinese | [shiji-kb] |

### RCH · 深化丰富

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [RCH1-enrich-content](RCH1-enrich-content.md) | 50 | 11 | 追加内容到已有页面 | general | [shiji-kb] |
| [RCH2-enrich-grade](RCH2-enrich-grade.md) | 30 | 3 | 质量升档（禁止纯标签升级） | general | [shiji-kb] |
| [RCH3-add-explanation](RCH3-add-explanation.md) | 40 | 0 | 补充解释性段落（概念/背景） | general | [ai-history, external] |
| [RCH4-multi-perspective](RCH4-multi-perspective.md) | 50 | 1 | 多视角深化：他人视角 + 作者笔法双节 | general | [honglou] |
| [RCH5-thematic-synthesis](RCH5-thematic-synthesis.md) | 120 | 1 | 跨章主题综合页（纪元生活指南/制度变迁等） | general | [three-body] |
| [RCH6-reference-page-enrich](RCH6-reference-page-enrich.md) | 40 | 1 | 参考文献词条标准化升档（七步工作流） | academic-text | [shiji-kb] |
| [RCH7-reading-guide-build](RCH7-reading-guide-build.md) | 80 | 2 | 进阶阅读指南体系（方向子页 + 枢纽页，PN 顺序排序） | general | [shiji-kb] |
| [RCH8-chapter-overview](RCH8-chapter-overview.md) | 60 | 3 | 章节概览表建设——篇章类型/时段/主角/核心主题/关键事件/段落数/字数等元数据 | classical-chinese | [shiji-kb] |
| [RCH9-historical-evaluation-section](RCH9-historical-evaluation-section.md) | 40 | 3 | 历代评价四段式节（史官视角/同代定论/后世争议/历史影响，适用古籍知识库） | classical-chinese | [shiji-kb] |

### RSN · 逻辑推理

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [RSN1-birth-death-infer](RSN1-birth-death-infer.md) | 60 | 1 | 人物生卒年推断——年龄/在位/亲属三层约束 | classical-chinese | [shiji-kb] |
| [RSN2-surname-reason](RSN2-surname-reason.md) | 50 | 0 | 姓氏推理——先秦姓/氏区分 + 多轮迭代 R1-R7 | classical-chinese | [shiji-kb] |
| [RSN3-contradiction-detect](RSN3-contradiction-detect.md) | 40 | 3 | 矛盾/反常检测——跨篇章矛盾 + 常识违反 | classical-chinese | [shiji-kb] |
| [RSN4-source-trace](RSN4-source-trace.md) | 50 | 1 | 史源溯源推理——信息传播链 + 可靠性评估 | classical-chinese | [shiji-kb] |
| [RSN5-fact-credibility](RSN5-fact-credibility.md) | 80 | 3 | 事实可信度评估——七大多学科推理方法 | classical-chinese | [shiji-kb] |

### REL · 关系构建

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [REL1-event-relation-discover](REL1-event-relation-discover.md) | 60 | 1 | 事件关系发现——9种关系类型(因果/先后等) | classical-chinese | [shiji-kb] |
| [REL2-entity-relation-build](REL2-entity-relation-build.md) | 50 | 0 | 实体关系构建——非人物实体关联 + SPO三元组 | classical-chinese | [shiji-kb] |
| [REL3-person-relation-build](REL3-person-relation-build.md) | 80 | 0 | 人物关系构建——共现→家族→政治三层递进 | classical-chinese | [shiji-kb] |
| [REL4-spo-triple-extract](REL4-spo-triple-extract.md) | 100 | 1 | 原子事实SPO抽取——S-P-O全汉字知识图谱事实层 | classical-chinese | [shiji-kb] |
| [REL5-war-event-identify](REL5-war-event-identify.md) | 40 | 0 | 战争事件专项识别——战争知识子图 | classical-chinese | [shiji-kb] |

### CRR · 实体审查纠错

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [CRR1-chapter-entity-reflection](CRR1-chapter-entity-reflection.md) | 50 | 4 | 按章实体标注反思（五步协议 + 134 条规律库） | classical-chinese | [shiji-kb] |
| [CRR2-cross-type-entity-migration](CRR2-cross-type-entity-migration.md) | 35 | 2 | 跨类型实体迁移（always/context/exclude 三分词表 + 两阶段执行） | classical-chinese | [shiji-kb] |
| [CRR3-entity-boundary-repair](CRR3-entity-boundary-repair.md) | 40 | 3 | 实体边界错误修复（主动搜索诸 X/群 X 等已知模式） | classical-chinese | [shiji-kb] |
| [CRR4-type-internal-multround-reflection](CRR4-type-internal-multround-reflection.md) | 60 | 3 | 按类型多轮反思纠错（R2 未分类驱动 + R7 白名单审计 + L1-L5 分层诊断） | classical-chinese | [shiji-kb] |
| [CRR5-entity-taxonomy-audit](CRR5-entity-taxonomy-audit.md) | 20 | 5 | 实体分类体系反思审计 | general | [shiji-kb] |

### RFT · 重构整理

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [RFT1-deduplicate](RFT1-deduplicate.md) | 50 | 3 | 去重合并页面 | general | [shiji-kb] |
| [RFT2-restructure-sections](RFT2-restructure-sections.md) | 40 | 3 | 章节重组（重排 H2 节序） | general | [honglou] |
| [RFT3-segment-paragraphs](RFT3-segment-paragraphs.md) | 200 | 3 | 章节长段落语义切分（不增删字符） | general | [shiji-kb] |
| [RFT4-chapter-cross-link](RFT4-chapter-cross-link.md) | 30 | 2 | 章节互见法增强（追加跨章叙事关联节） | general | [shiji-kb] |
| [ONT4-type-system-reclassify](ONT4-type-system-reclassify.md) | 50 | 4 | 类型体系扩展与批量迁移（concept→theory/system/method 等） | general | [shiji-kb] |
| ~~RFT6-concept-taxonomy-decompose~~ | — | 已迁移至 EVV4 | — | — |
| [RFT7-year-page-dedup](RFT7-year-page-dedup.md) | 30 | 2 | 年份页三层冗余清理（born/event/reference 重叠去重→聚合视图） | general | [shiji-kb] |
| [RFT9-narrative-restructure](RFT9-narrative-restructure.md) | 50 | 1 | 段落/叙事逻辑深度重组（去除重复叙事、修正段落顺序） | general | [shiji-kb] |
| [RFT10-dedup-wiki-pages](RFT10-dedup-wiki-pages.md) | 10 | 1 | 页面去重合并（质量评分 + 文件名自动检测） | general | [shiji-kb] |

### RHT · 修辞标注

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [RHT1-idiom-annotation](RHT1-idiom-annotation.md) | 30 | 2 | 成语/修辞标注（识别成语→消歧义为现代通行说法→标注修辞类型） | classical-chinese | [shiji-kb] |

### RUL · 规则积累

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [RUL1-annotation-error-to-rule](RUL1-annotation-error-to-rule.md) | 15 | 5 | 标注错误→规则反向积累（修正错误→分析模式→更新规则→应用到其他章节） | general | [shiji-kb] |

### SAF · 项目安全

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SAF1-project-safety-settings](SAF1-project-safety-settings.md) | 5 | 0 | 新项目安全配置（deny 列表 / Git 安全 / 文件保护） | general | [shiji-kb] |

### SKL · 技能

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SKL1-skill-page-build](SKL1-skill-page-build.md) | 150 | 0 | 技能页面构建（封装 type=skill 页面生成流程，含 frontmatter/H2 节/实例列表） | general | [memex] |

### SRH · 搜索索引构建

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SRH1-build-fts-index](SRH1-build-fts-index.md) | 5 | 8 | 全文索引构建（章节页面 → fts-index.json） | general | [honglou, tongjian, shiji-kb] |

### SCN · 扫描发现

SCN 是知识库发现与覆盖度评估的核心动作组，通常在 Butler 调度的探索阶段（W1/W5）最先执行，产出队列后再由 NEW/RCH/FIX 消费。按功能分五类：**系统性词条发现**（SCN1 通用发现入口；SCN2/12/22 从章节/卷册/全量维度的语料扫描；SCN10 按分类穷举；SCN13 主题域批量发现；SCN21 成语系统发现）产出待建词条队列；**覆盖度量化**（SCN5 人物覆盖普查；SCN7 红链频率排行；SCN9 外部 wiki 对比缺口；SCN11 语料覆盖率量化；SCN24 整体覆盖扫描）衡量 wiki 完整度；**质量门控**（SCN6 入队前数据源过滤；SCN14 旗舰页七维评分矩阵；SCN17 断链领域分类过滤；SCN19 零修订页面检测）在发现→建页流程中把关；**叙事场景发现**（SCN3 叙事记忆场景扫描；SCN8 主题分组语义扫描；SCN18 隐藏宝藏发现；SCN20 逐章进度追踪；SCN25 名场面事件发现）专用于文学虚构类 wiki；**战略分析**（SCN4 方法论发现；SCN16 跨项目差异分析；SCN23 新 wiki 实体类型勘探）用于规划和新项目启动。

**① 系统性词条发现**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SCN1-discover](SCN1-discover.md) | 50 | 15 | 运行发现工具，填充 queue | general | [shiji-kb] |
| [SCN2-chapter-scan](SCN2-chapter-scan.md) | 120 | 6 | 精读单章，系统发现遗漏实体 | general | [shiji-kb] |
| [SCN10-category-exhaustive-discover](SCN10-category-exhaustive-discover.md) | 80 | 2 | 分类穷举式词条发现（类别维度而非频率维度） | general | [shiji-kb] |
| [SCN12-volume-scan-discover](SCN12-volume-scan-discover.md) | 50 | 3 | 逐卷系统扫描补全词条（结构驱动，batch_scan 逆序扫描 + 进度追踪） | general | [shiji-kb] |
| [SCN13-theme-batch-discover](SCN13-theme-batch-discover.md) | 100 | 3 | 主题域穷举式批量发现（领域专家词汇表，≥2 命中入队） | general | [shiji-kb] |
| [SCN21-idiom-discover](SCN21-idiom-discover.md) | 120 | 1 | 语料成语系统性发现（二字/四字/典故三层扫描） | general | [shiji-kb] |
| [SCN22-entity-scan-pipeline](SCN22-entity-scan-pipeline.md) | 200 | 2 | 多类型实体全量扫描管线（批量 Agent 并发，覆盖率追踪） | general | [shiji-kb] |
| [SCN29-pn-reflect-discover](SCN29-pn-reflect-discover.md) | 50 | 5 | PN 颗粒度反思发现——逐段语义阅读发现应链未链实体及 mislink；覆盖单字名/官职/别名等机械匹配盲区；每 PN 停顿 5 秒防遗漏 | general | [tongjian] |

**② 覆盖度量化**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SCN5-person-coverage-scan](SCN5-person-coverage-scan.md) | 30 | 3 | 人物词条完成后的未收录内容普查（依赖 PRE1） | general | [shiji-kb] |
| [SCN7-wanted-pages-scan](SCN7-wanted-pages-scan.md) | 30 | 3 | 全库红链频率扫描，生成 WantedPages 排行 | general | [shiji-kb] |
| [SCN9-external-wiki-gap](SCN9-external-wiki-gap.md) | 60 | 1 | 外部 Wiki 对比缺口分析（Wikipedia/粉丝 wiki） | general | [three-body] |
| [SCN11-corpus-coverage-quantify](SCN11-corpus-coverage-quantify.md) | 30 | 3 | 语料覆盖率量化（语料实体 vs wiki 页面缺口分析） | general | [shiji-kb] |
| [SCN24-coverage-scan](SCN24-coverage-scan.md) | 200 | 2 | 全量语料覆盖扫描（系统对比语料实体与 wiki 页面缺口） | general | [three-body] |

**③ 质量门控**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SCN6-source-quality-gate](SCN6-source-quality-gate.md) | 5 | 3 | 入队前数据源质量门（过滤虚假/歧义候选） | general | [shiji-kb] |
| [SCN14-premium-quality-matrix](SCN14-premium-quality-matrix.md) | 50 | 4 | 旗舰页 P1-P7 七维评分矩阵 | general | [shiji-kb] |
| [SCN17-broken-link-domain-filter](SCN17-broken-link-domain-filter.md) | 15 | 2 | 断链领域分类过滤 | general | [shiji-kb] |
| [SCN19-zero-revision-discovery](SCN19-zero-revision-discovery.md) | 10 | 4 | 零修订页面检测 | general | [shiji-kb] |

**④ 叙事场景发现**（文学虚构类专用）

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SCN3-scene-scan](SCN3-scene-scan.md) | 50 | 2 | 叙事记忆驱动的关键场景发现 | literary-fiction | [three-body] |
| [SCN8-thematic-catalog](SCN8-thematic-catalog.md) | 80 | 2 | 主题分组语义扫描（discover 耗尽时的应急手段） | general | [three-body] |
| [SCN18-hidden-gem-discovery](SCN18-hidden-gem-discovery.md) | 20 | 3 | 隐藏宝藏内容发现 | literary-fiction | [three-body] |
| [SCN20-chapter-scan-progress](SCN20-chapter-scan-progress.md) | 10 | 1 | 逐章扫描进度追踪（status/next/scan/advance/record 闭环） | general | [three-body] |
| [SCN25-scene-discover](SCN25-scene-discover.md) | 150 | 1 | 名场面事件发现（叙事高密度段落结构化提取） | literary-fiction | [three-body] |

**⑤ 战略分析与新 wiki 启动**

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [SCN4-skill-discover](SCN4-skill-discover.md) | 60 | 2 | 从行为发现方法论候选（honglou） | general | [shiji-kb] |
| [SCN16-cross-project-diff](SCN16-cross-project-diff.md) | 30 | 4 | 跨项目全维度差异分析 | general | [honglou] |
| [SCN23-entity-type-survey](SCN23-entity-type-survey.md) | 90 | 2 | 知识结构摸底：实体类型勘探（新 wiki 类型体系首次推导，输出 type-survey.md） | general | [aima] |
| [SCN26-entity-insight-generate](SCN26-entity-insight-generate.md) | 30 | 2 | 实体关联洞察生成（主动提假设、检索证据，写入 insight_queue.md） | classical-chinese | [shiji-kb] |
| [SCN27-type-pilot-build](SCN27-type-pilot-build.md) | 80 | 3 | 类型 Pilot 选页与建页（Phase 8-A：挑选 15 个候选页，逐页执行 add_page，触发 EVV5） | general | [memex] |
| [SCN28-wanted-discover](SCN28-wanted-discover.md) | 40 | 6 | 红链与高频词条发现：Phase 1 broken wikilink 扫描 + Phase 2 语料频率补充，经 SCN6 质量门后写入 queue.md（SCN1 的具体实现） | general | [all] |

### STC · 结构分析

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [STC1-verse-block-detect](STC1-verse-block-detect.md) | 40 | 1 | 语义区块与韵文检测——太史公曰/赞/策论/韵文 | classical-chinese | [shiji-kb] |
| [STC2-commentary-align](STC2-commentary-align.md) | 60 | 0 | 注释对齐标注——三家注与原文逐句对齐 | classical-chinese | [shiji-kb] |
| [STC3-discourse-relation](STC3-discourse-relation.md) | 80 | 0 | 篇章语义关系——句间/段间因果/并列/递进等 | classical-chinese | [shiji-kb] |
| [STC4-pos-tag](STC4-pos-tag.md) | 60 | 0 | 词法分析/POS标注——字级词性标注 | classical-chinese | [shiji-kb] |
| [STC5-text-metrics](STC5-text-metrics.md) | 15 | 0 | 文本统计——字数/句长/词频/实体密度 | classical-chinese | [shiji-kb] |
| [STC6-table-semantic-analyze](STC6-table-semantic-analyze.md) | 60 | 0 | 表格维度语义分析——年表行列关系挖掘 | classical-chinese | [shiji-kb] |
| [STC7-domain-glossary](STC7-domain-glossary.md) | 40 | 0 | 领域词表构建——19类专项词表提取 | classical-chinese | [shiji-kb] |
| [STC8-anaphora-resolve](STC8-anaphora-resolve.md) | 50 | 0 | 指代消解——人称代词/身份指代链 | classical-chinese | [shiji-kb] |

### DSG · 设计

| 文件 | WU | 引用数 | 说明 | scope | sources |
|------|-----|--------|-------|-------|---------|
| [DSG1-hero-svg-design](DSG1-hero-svg-design.md) | 40 | 0 | 为 wiki 首页设计主题专属 SVG Hero 背景 | memex | [memex] |
| [DSG2-apply-theme](DSG2-apply-theme.md) | 10 | 0 | 应用 Wiki 主题配色（从 wiki/themes/ 选择并应用配色方案到 docs/wiki/local/local.css） | general | [memex] |

每个动作的 scope 值见上表，值为 general / classical-chinese / literary-fiction / sci-fi / academic-text / memex-admin / all-wikis / cjk-only / wiki / corpus 之一。

> **废弃文件**：`FIX6-fix-emdash.md` 已废弃，功能合并入 `HKP31-fix-dash-density`。

