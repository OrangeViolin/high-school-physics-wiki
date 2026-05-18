# gene/ — 基因库

> 共 322 个活跃基因（统计于 2026-05-18 · general: 212, classical-chinese: 70, literary-fiction: 20, academic-text: 11, memex-admin: 4, sci-fi: 1, cjk-only: 1）；另有 3 个废弃基因（tags: [deprecated]）：FIX6、CHK5-norm-check、RFT6
>
> 查询废弃基因：`grep -rl "deprecated" skills/gene/*.md --include="*.md" | grep -v README`
> 更新统计：每次新增/废弃基因后同步修改本行数字与废弃列表。

原子任务库，收录来自所有 wiki 项目（ai-history、honglou、tongjian、three-body、shiji-kb）的标准化基因定义。

## 设计原则

1. **通用性**：每个动作文件描述的是跨项目通用的逻辑，不含项目特定配置
2. **完备性**：即使本项目不适用的动作也收录（`applicable: false`），方便迁移参考
3. **前缀约定**：均为三字母缩写，取自英文动词/名词的首辅音字母
4. **local 覆盖**：本项目的特殊设定放在 `local/` 子目录
5. **序号不复用**：部分前缀的序号不连贯，系原动作改名所致。已占用的序号不再复用，避免跨项目引用时出现含义错位

## 前缀体系

| 前缀 | 全称 | 文件数 | 说明 |
|------|------|--------|------|
| ADM | **Adm**in | 3 | memex 治理（RFC 评审/实施/review） |
| AFF | **Aff**iliation | 4 | 机构关联管理 |
| APP | **App**lication | 4 | 应用构造（渲染、游戏化、语义搜索） |
| BLK | **B**u**lk** | 10 | 批量操作（BLK1-10） |
| CHK | **Ch**ec**k**list | 6 | 质检清单 |
| COR | **Cor**pus | 9 | 语料校勘（古籍文本校正、句读、翻译等） |
| EVT | **Ev**en**t** | 4 | 事件提取（事件识别、年代审查、动词标注等） |
| EVV | **Ev**ol**v**e | 4 | 进化反思（schema 反思、骨架合成、字段演化、分类体系分解规划） |
| FIX | **Fix** | 23 | 错误修复（FIX1-25，含间隙） |
| FLD | **F**ie**ld** | 8 | 字段/标签维护 |
| HKP | **H**ouse**K**ee**P**ing | 25 | 内务运维 |
| IMG | **Im**a**g**e | 10 | 配图（IMG1-9） |
| KLG | **K**now**L**ed**G**e | 7 | 知识库管驭（颗粒度、覆盖度、成本、质量） |
| LNK | **L**i**n**K | 18 | 链接管理 |
| LNT | **L**i**n**t** | 13 | 格式检查（段落/标点/frontmatter/HTML/表格/列表标记/引号碎片/古籍/脚注/OCR） |
| MEA | **Mea**sure | 4 | 度量统计（覆盖度、内容深度、PN 缺口优先级、知识量K值） |
| MTD | **M**e**th**o**d** | 3 | 方法论（MTD1-4） |
| NER | **N**amed **E**ntity **R**ecognition | 7 | 实体消歧与分类（人名消歧、地名/官职分类等） |
| NEW | **N**ew/**E**nrich/**W**rite | 28 | 新建页面（不含 enrich 类）|
| ONT | **Ont**ology | 2 | 本体构造（分类树、OWL/RDF本体升格） |
| PRJ | **Pr**o**j**ect | 8 | 项目管理（Issue、Git、CHANGELOG、成本统计、dist 构建） |
| PRE | **Pre**processing | 18 | 数据库构建等原子预处理步骤（PRE1-18） |
| QLT | **Qua****l**i**t**y | 8 | 质量审计 |
| QUO | **Quo**tation | 22 | 引文标注（QUO1-22） |
| RCH | **e**n**R**i**ch** | 9 | 深化丰富（从 NEW 迁出） |
| RSN | **Rea**so**n**ing | 5 | 逻辑推理（生卒年推断、矛盾检测、可信度评估） |
| REL | **Rel**ation | 5 | 关系构建（事件/人物/实体关系、SPO三元组） |
| CRR | Co**r****r**ect | 5 | 实体审查纠错 |
| RFT | **R**e**f**ac**t**or | 9 | 重构整理 |
| RHT | **R**he**t**oric | 1 | 修辞标注 |
| RUL | **R**u**l**e | 1 | 规则积累 |
| SAF | **S****a****f**ety | 1 | 项目安全配置（deny 列表、Git 安全） |
| SCN | **Sc**a**n** | 26 | 扫描发现（SCN1-26） |
| SRH | **S**ea**r**c**h** | 1 | 搜索索引构建（SRH1-build-fts-index） |
| STC | S**t**ru**c**ture | 8 | 结构分析（篇章关系、词法、指代消解等） |

## 前缀功能分组

34 个前缀按职能归入 7 组，方便快速定位合适的基因。

### A · 内容建设
新建词条、批量扩充、深化富化、配图。

| 前缀 | 职能 |
|------|------|
| NEW | 新建页面（通用/古籍/文学/学术） |
| BLK | 批量建页与批量操作 |
| RCH | 深化丰富已有页面 |
| IMG | 配图（人物肖像、地图、书封） |

### B · 引文与语料
原文引用、校勘、标注与语料预处理。

| 前缀 | 职能 |
|------|------|
| QUO | 引文标注（blockquote / PN 引注） |
| COR | 语料校勘（古籍文本校正、句读、翻译） |
| PRE | 语料预处理（OCR 修复、PN 编号、格式规范化） |
| RHT | 修辞标注（成语、文体识别） |

### C · 知识抽取
从原文提取结构化知识（实体、事件、关系）。

| 前缀 | 职能 |
|------|------|
| NER | 实体消歧与分类 |
| EVT | 事件提取与标注 |
| REL | 关系构建（人物/实体/SPO 三元组） |
| STC | 结构分析（篇章关系、词法、指代） |
| RSN | 逻辑推理（生卒年、矛盾检测、可信度） |
| CRR | 实体审查纠错 |
| AFF | 机构关联管理 |

### D · 质量提升
发现问题、格式检查、错误修复、质量审计，以及页面结构重组与 schema 演化。

| 前缀 | 职能 |
|------|------|
| FIX | 错误修复（P0 最高优先级） |
| QLT | 质量审计（抽查、升档、废话检测） |
| CHK | 质检清单（CHK1-4 内容质量；CHK5 文字内容合规；CHK6 文档结构规范） |
| LNT | 格式检查（段落/标点/HTML/表格/脚注） |
| RFT | 重构整理（去重、重排、类型体系演进） |
| EVV | 进化反思（schema 反思、骨架合成、字段演化、分类体系分解规划） |

### E · 链接与导航
管理 wiki 内部链接网络，发现待建词条。

| 前缀 | 职能 |
|------|------|
| LNK | 链接管理（建红链、修断链、别名、消歧义） |
| SCN | 扫描发现（词条缺口、覆盖度、质量门控） |

### F · 元数据与度量
字段维护、统计度量、知识图谱结构。

| 前缀 | 职能 |
|------|------|
| FLD | 字段/标签维护（type、tags、description 等） |
| MEA | 度量统计（覆盖度、PN 缺口、K 值） |
| KLG | 知识库管驭（颗粒度、成本、准确性） |
| ONT | 本体构造（分类树、OWL/RDF） |

### G · 系统工程
wiki 日常运维、重构、项目管理与治理。

| 前缀 | 职能 |
|------|------|
| HKP | 内务运维（格式巡检、队列管理、发布） |
| PRJ | 项目管理（Issue、Git、CHANGELOG、成本） |
| APP | 应用构造（渲染、游戏化、语义搜索） |
| SRH | 搜索索引构建 |
| ADM | memex 治理（RFC 评审/实施/review） |
| SAF | 项目安全配置 |
| MTD | 方法论（skill 工程、页面图式） |
| RUL | 规则积累 |

## scope 字段

每个基因的 `scope` 字段声明该动作适用的文档类型：

| 值 | 说明 | 适用项目 |
|------|------|---------|
| `general` | 通用，适用于所有 wiki 项目 | 所有项目 |
| `classical-chinese` | 古籍文本处理专用 | shiji-kb, tongjian |
| `literary-fiction` | 文学虚构类作品 | honglou, three-body |
| `sci-fi` | 科幻类作品 | three-body |
| `academic-text` | 学术/教科书类 | ai-history |

## 动作索引

### ADM · memex 治理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| ADM1-rfc-evaluate | 20 | RFC 五维评分与接受/拒绝决策，回复 issue | memex-admin | [aima] |
| ADM2-rfc-implement | 30 | 忠实实施已接受 RFC（脚本+基因），调用 ADM3 pre-commit review | memex-admin | [aima] |
| ADM3-rfc-review | 20 | RFC 实施 review（pre-commit 输出结论/post-commit 写 Implementation 节+关闭 issue） | memex-admin | [aima] |

### AFF · 机构关联管理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| AFF1-person-affiliation-backfill | 200 | 人物词条 affiliation 字段批量回填（wikilink 提取 + 职业语境过滤） | academic-text | [shiji-kb] |
| AFF2-reference-affiliation-infer | 80 | 参考文献 affiliation 五层推断（时间线感知） | academic-text | [shiji-kb] |
| AFF3-affiliation-error-repair | 30 | affiliation 字段四类错误修复 | academic-text | [shiji-kb] |
| AFF4-org-semantic-query-inject | 20 | 机构页双向 ::: query 注入（发表文献 + 曾有成员） | academic-text | [shiji-kb] |

### APP · 应用构造

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| APP1-syntax-highlight-render | 40 | 语法高亮渲染——实体着色 + PN锚点 + 交互阅读 | general | [shiji-kb] |
| APP2-kb-gamify | 120 | 知识库游戏化——SKU→技能卡，事件→剧情 | general | [shiji-kb] |
| APP3-personalized-reader | 30 | 个性化阅读——繁简/拼音/高亮/编号配置 | general | [shiji-kb] |
| APP4-semantic-explorer | 100 | 语义搜索探索——NL→SPARQL + 关系网络 | general | [shiji-kb] |

### BLK · 批量操作

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| BLK1-wiki-import | 50 | 从 Wikipedia 批量导入 | general | [honglou] |
| BLK2-wikify-chapters | 500 | 章节原文全量链接化（three-body） | sci-fi | [three-body] |
| BLK3-wikilink-pass | 50 | 增量自动链接化（字典匹配） | general | [honglou] |
| BLK4-semantic-wikilink-pass | 80 | 语义实体链接化（LLM 逐句判断，含无页面实体） | general | [shiji-kb] |
| BLK5-batch-from-datasource | 200 | 从结构化数据源批量建页 | general | [shiji-kb] |
| BLK6-external-link-migrate | 100 | 外部链接批量迁移为 wikilink（HTML→wiki 迁移） | general | [shiji-kb] |
| BLK7-ext-person-import | 60 | 外延引用人物建页（历史诗人/典故作者） | general | [honglou] |
| BLK8-reference-batch-create | 500 | 参考文献批量建页（refman.py 三步命令） | academic-text | [shiji-kb] |
| BLK9-book-paper-tag-classify | 50 | 参考文献书/论文标签批量分类 | academic-text | [shiji-kb] |
| BLK10-bulk-person-init | 100 | 人名对照表驱动批量人物初始化（stub 级） | general | [shiji-kb] |

### CHK · 质检清单

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| CHK1-person-page-checklist | 20 | 人物词条升档后质量核查（生平年表/人物关系/本书引用 PN 等） | general | [shiji-kb] |
| CHK2-reference-page-checklist | 15 | 参考文献词条升档后 8 项核查 | academic-text | [shiji-kb] |
| CHK3-content-boundary-audit | 25 | 内容边界/原创范围审计（书内原文/书外补充/洞察分析三类） | general | [shiji-kb] |
| CHK4-exhaustive-coverage-verify | 20 | 穷举覆盖验证（枚举语料中所有实例，逐一核对 wiki 页面） | general | [shiji-kb] |
| CHK5-page-content-compliance | 20 | 项目文档与 gene 文件合规检查（目录结构、CLAUDE.md/LAW.md 约定陈述、gene frontmatter G1–G6） | general | [aima] |
| CHK6-norm-check | 20 | Wiki 页面全量合规检查（结构 N1–N6 + 内容 C1–C8，共 14 项，/comply skill 入口） | general | [aima] |

### COR · 语料校勘

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| COR1-text-integrity-lint | 30 | 标注完整性验证——去除标注符号后与底本逐字相同 | classical-chinese | [shiji-kb] |
| COR2-multi-version-collation | 50 | 多版本互校——对照多个权威版本确定定本 | classical-chinese | [shiji-kb] |
| COR3-table-collation | 50 | 表格校勘——年表/世家类表格结构校勘 | classical-chinese | [shiji-kb] |
| COR4-phonetic-annotate | 30 | 正音与拼音标注——特殊读音字词 \<ruby\> 标注 | classical-chinese | [shiji-kb] |
| COR5-orthography-convert | 40 | 繁简体/异体字处理——建立规范化映射表 | classical-chinese | [shiji-kb] |
| COR6-punctuation-collation | 50 | 句读和标点校勘——AI断句 + 标点规范化 | classical-chinese | [shiji-kb] |
| COR7-classical-translate | 60 | 文言白话翻译——按 PN 段落翻译 | classical-chinese | [shiji-kb] |
| COR8-annotation-symbol-lint | 20 | 标注符号合规检查——标点/标注/Markdown 分离 | classical-chinese | [shiji-kb] |
| COR9-offline-citation-integrity | 50 | 离线引文真实性检测（blockquote/引号文字与干净原文字符串验证，输出疑似幻觉引文） | classical-chinese | [shiji-kb] |

### EVV · 进化反思

EVV 是 wiki 结构的元层治理动作，专注于对页面 schema 和骨架的持续演化反思，无需等待固定的 W9 轮次。按功能分三级：**EVV1** 是只读诊断（反思报告，不改文件），发现高频节模式和字段缺口；**EVV2** 从高质量页面合成骨架模板，写入 `local/template/<type>-skeleton.md`；**EVV3** 审计字段演化（新兴字段、废弃字段、命名漂移），提出修订方案并更新 CLAUDE.md。三者形成 `反思 → 合成 → 演化` 的闭环，区别于 MTD3（W9 轮从单个高质量词条提炼图式）和 RFT（重排已有页面内容）。

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| EVV1-page-schema-reflection | 30 | 类型 schema 反思（frontmatter 覆盖率 + 节结构分布，只输出报告不改文件） | general | [memex] |
| EVV2-skeleton-synthesize | 45 | 从高质量页面合成骨架模板，写入 local/template/<type>-skeleton.md | general | [memex] |
| EVV3-schema-field-evolve | 40 | Frontmatter 字段演化审计（新兴/废弃/命名漂移，输出修订方案） | general | [memex] |
| EVV4-taxonomy-decompose | 60 | 类型分类体系审计与分解规划（聚类分析 + CSV 输出，原 RFT6） | general | [shiji-kb] |

### EVT · 事件提取

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| EVT1-event-extract | 80 | 事件识别与提取——Schema驱动的事件要素抽取 | classical-chinese | [shiji-kb] |
| EVT2-table-event-process | 40 | 十表专用事件处理——年表章节事件提取 | classical-chinese | [shiji-kb] |
| EVT3-event-date-review | 40 | 事件年代审查——Agent多轮反思纠错 | classical-chinese | [shiji-kb] |
| EVT4-verb-predicate-extract | 50 | 动词标注/谓词提取——动作/行为/状态标注 | classical-chinese | [shiji-kb] |

### FIX · 错误修复（P0 最高优先级）

FIX 是最高优先级的修复动作，在质量扫描或 Butler 监控发现问题后立即触发。按阶段分三类：**内容恢复**（FIX1–3 恢复丢失节/引文/expand 损失；FIX12 回填修订历史；FIX22 Git lost-found 救援）优先级最高，须在发现后当轮处理；**结构与格式修复**（FIX4/10/13/14/15/23/25 格式类错误；FIX11/16 wikilink 边界问题；FIX21 公式排版）通常批量处理；**语义与分类修复**（FIX5/8/9/17/18 类型字段/引文/归因审计；FIX19/20 类型体系演进与批量闭环；FIX6 链式推理文字检测）需要较高 LLM 推理代价，排在语义迭代阶段执行。FIX5 是扫描入口，负责发现并填充 repair 队列，供其余 FIX 消费。

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| FIX1-restore-lost-section | 2 | 从历史版本恢复丢失节 | general | [shiji-kb] |
| FIX2-restore-citation-body | 3 | 恢复空洞引文节内容 | general | [shiji-kb] |
| FIX3-revert-expand-loss | 3 | 恢复 expand 导致的内容丢失 | general | [shiji-kb] |
| FIX4-fix-timeline-entry | 2 | 修复年表错误归属（shiji 专用） | classical-chinese | [shiji-kb] |
| FIX5-audit-repair-queue | 1 | 扫描内容损失，填充 repair 队列 | general | [shiji-kb] |
| FIX6-cot-text-repair | 40 | 链式推理文字检测与修复（AI wiki 专用） | general | [shiji-kb] |
| FIX8-type-field-audit | 30 | 页面类型字段系统性审计（特征词扫描检测误分类） | general | [shiji-kb] |
| FIX9-quote-attribution-audit | 40 | 引文溯源与归因审计（PN 定位/归因/幻觉三层校验） | general | [shiji-kb] |
| FIX10-pn-format-repair | 30 | PN 格式错误批量修复（顿号合并/斜线/全形斜线/括号内空格四类） | general | [shiji-kb] |
| FIX11-compound-wikilink-merge | 40 | 复合词 Wikilink 合并修复（迭代 5 轮） | general | [shiji-kb] |
| FIX12-backfill-revision-history | 25 | 批量回填修订历史（git log 解析 + 去重） | general | [shiji-kb] |
| FIX13-office-table-duplicate-scan | 35 | 官职历任表重复/伪标题诊断（6 种误提取模式） | classical-chinese | [shiji-kb] |
| FIX14-bibtex-wikilink-repair | 10 | BibTeX 块内 Wikilink 污染修复 | academic-text | [shiji-kb] |
| FIX15-frontmatter-wikilink-repair | 10 | Frontmatter 纯文本字段 Wikilink 污染修复 | general | [shiji-kb] |
| FIX16-wikilink-false-positive-purge | 30 | 自动链接化误链批量清除（三道防线：黑名单/CJK 边界/英文边界） | general | [shiji-kb] |
| FIX17-citation-type-audit | 25 | 参考文献 citation_type 字段审计修复 | general | [shiji-kb] |
| FIX18-citation-content-audit | 30 | 引文语义级精确审计 | general | [shiji-kb] |
| FIX19-type-evolution | 20 | 类型体系演进式治理 | general | [three-body] |
| FIX20-systematic-fix-loop | 40 | 批量系统性修复闭环 | general | [shiji-kb] |
| FIX21-formula-qa | 15 | 公式/数学排版 QA | general | [shiji-kb] |
| FIX22-git-lost-found-extract | 8 | Git 丢失 blob 救援（lost-found 提取分类） | general | [shiji-kb] |
| FIX23-bracket-removal-repair | 15 | 【】括号去除修复（中文方括号清除） | general | [shiji-kb] |
| FIX25-section-position-repair | 15 | 古籍分节位置修复 | classical-chinese | [shiji-kb] |

### FLD · 字段/标签维护

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| FLD1-update-description | 5 | 填写 description 字段 | general | [shiji-kb] |
| FLD2-reclassify | 5 | 修正 type 字段 | general | [shiji-kb] |
| FLD3-add-tags | 5 | 补 tags 标签 | general | [shiji-kb] |
| FLD4-books-field | 5 | 补出场书册字段（books） | literary-fiction | [three-body] |
| FLD5-single-char-disambig | 10 | 单字页面消歧义改名（字→字\_(类别)） | general | [shiji-kb] |
| FLD6-character-relation-standardize | 30 | 人物关系字段标准化（father/spouse/employer wikilink） | literary-fiction | [three-body] |
| FLD7-domain-field-backfill | 30 | 领域语义字段批量回填（cat/event_type/dynasty 关键词推断） | general | [shiji-kb] |
| FLD8-office-table-name-audit | 40 | 官职历任表人名六维度周期审计 | classical-chinese | [shiji-kb] |

### HKP · 内务运维

HKP 是贯穿 wiki 全生命周期的日常运维动作，覆盖五个阶段：**探测与调度**（HKP62 全库健康扫描在每轮开始执行；HKP39 任务多样性冷却防止队列单一化；HKP41 跨轮待审追踪）；**格式与字段修复**（HKP13/22 格式巡检；HKP14/31/35 PN 位置/破折号/孤立 PN 合并；HKP47 frontmatter 校验；HKP40 批量三阶段修复）在内容写入后立即运行；**内容深化**（HKP2/3 补内容/引文；HKP7 补必要节；HKP20 列表同步；HKP23/24 地图截图；HKP34 高引用页面并发深化；HKP61 首页精选管理）按优先级排入队列；**系统治理**（HKP33 队列过期清理；HKP38 软删除；HKP44/45 多实例锁；HKP48 评估结果去重缓存；HKP49 孤立文件清理）保障多实例并行稳定；**发布**（HKP27 Wiki 发布）在里程碑节点执行。

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| HKP2-enrich-stub | 40 | 存根补内容（内务版） | general | [shiji-kb] |
| HKP3-add-quote | 20 | 补引文（内务版） | general | [shiji-kb] |
| HKP7-add-section | 20 | 补必要节 | general | [three-body] |
| HKP13-format-check | 5 | 基础格式修复 | general | [shiji-kb] |
| HKP14-pn-placement-fix | 15 | PN 位置修复（移入 blockquote） | general | [shiji-kb] |
| HKP20-list-update | 30 | 列表页同步更新 | general | [shiji-kb] |
| HKP22-page-format-check | 5 | 基础格式巡检 | general | [shiji-kb] |
| HKP23-place-map | 10 | 地名地图截图 | classical-chinese | [shiji-kb] |
| HKP24-war-map | 10 | 战役地图截图 | classical-chinese | [shiji-kb] |
| HKP27-publish | 20 | 发布 Wiki | general | [shiji-kb] |
| HKP31-fix-dash-density | 20 | 破折号滥用修复（标点替换 + 分段） | general | [shiji-kb] |
| HKP33-queue-cleanup | 30 | 队列过期条目清理（多实例并行后） | general | [shiji-kb] |
| HKP34-high-citation-enrich | 300 | 高引用页面并发深化（top-N 批量升级） | general | [three-body] |
| HKP35-orphan-pn-merge | 15 | 孤独 PN 行合并（blockquote 内独立行 PN 归并） | general | [shiji-kb] |
| HKP38-soft-delete | 5 | 页面软删除（type=deleted 或转 REDIRECT） | general | [shiji-kb] |
| HKP39-butler-task-diversity | 15 | Butler 任务类型冷却（防止同类任务占满执行槽） | general | [shiji-kb] |
| HKP40-batch-fix-3phase | 20 | 批量质量问题三阶段修复（自动→TSV 审查→延迟） | general | [shiji-kb] |
| HKP41-deferred-items-tracking | 10 | 待审查清单跨轮追踪 | general | [shiji-kb] |
| HKP44-multi-instance-lock | 50 | 多实例页面级锁管理 | general | [shiji-kb] |
| HKP45-stale-lock-cleanup | 20 | 孤立锁清理与补录 | general | [shiji-kb] |
| HKP47-frontmatter-validation | 15 | Frontmatter 字段校验（类型/值域/必填三级检测 + 自动修复） | general | [shiji-kb] |
| HKP48-evaluation-dedup-cache | 30 | 评估结果跨实例去重缓存 | general | [shiji-kb] |
| HKP49-cleanup-orphan-files | 8 | 孤立文件清理（文件名 vs frontmatter id 不一致检测） | general | [shiji-kb] |
| HKP61-homepage-featured-curation | 10 | 首页精选卡片管理 | general | [shiji-kb] |
| HKP62-housekeeping-scan | 60 | 全库健康扫描（死链/孤立文件/frontmatter 合规/分桶一致性） | general | [shiji-kb] |

### IMG · 配图

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| IMG1-fetch-image | 5 | Wikimedia 获取图片（featured 专用） | general | [shiji-kb] |
| IMG2-fetch-book-cover | 2 | 获取书籍封面 | general | [shiji-kb] |
| IMG2-gen-image-prompt | 3 | 生成 AI 生图提示词 | general | [shiji-kb] |
| IMG3-add-war-map | 5 | 战役地图截图 | classical-chinese | [shiji-kb] |
| IMG4-design-svg | 5 | 为页面设计 SVG 配图 | general | [shiji-kb] |
| IMG5-fetch-book-cover | 5 | 书封图片获取注入（Open Library/Google Books，supersedes IMG2-fetch-book-cover） | general | [ai-history, general] |
| IMG6-extract-corpus-portrait | 20 | 从书稿提取人物肖像注入（corpus 图片标记→person 词条 image 字段） | general | [shiji-kb] |
| IMG7-batch-fetch-portrait | 3 | Wikimedia 人物肖像批量获取（英文名→Wikipedia API→image 字段） | general | [ai-history, general] |
| IMG8-batch-image-quality | 15 | 批量插图质量修复 | general | [shiji-kb] |
| IMG9-historical-map | 15 | 从历史地图集裁切地图截图（place/state 页面） | classical-chinese | [shiji-kb] |

### KLG · 知识库管驭

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| KLG1-granularity-standardize | 80 | 知识颗粒度标准化——SKU设计 | general | [shiji-kb] |
| KLG2-coverage-gap-analysis | 60 | 覆盖度缺口分析——实体/事件/关系覆盖率 | general | [shiji-kb] |
| KLG3-token-cost-optimize | 30 | Token成本优化——提示词/缓存/批量 | general | [shiji-kb] |
| KLG4-accuracy-evaluate | 50 | 正确性评估——抽样/指标/质量报告 | general | [shiji-kb] |
| KLG5-table-reflective-extract | 50 | 表格数据反思迭代提取——多轮收敛 | general | [shiji-kb] |
| KLG6-confidence-calibrate | 30 | 置信度函数标定——综合多重信号分配可信度 | general | [shiji-kb] |
| KLG7-content-gap-analysis | 10 | 内容缺口智能分析（TF-IDF 段落→页面匹配） | general | [three-body] |

### MEA · 度量统计

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| MEA1-coverage-statistics | 15 | 内容覆盖度统计（页面/质量/字段填充率/内容深度） | general | [shiji-kb] |
| MEA2-pn-coverage-mapping | 8 | PN 全覆盖映射表（pn_coverage/pn_uncovered/page_pn_stats） | general | [three-body] |
| MEA3-pn-gap-priority | 20 | PN 缺口优先级分析（关键词指纹匹配，assign/create_new 两类建议） | general | [three-body] |
| MEA4-knowledge-k-metric | 5 | Wiki 知识量 K 值快照（N×Q̄×D，跨版本成熟度比较） | general | [ai-history, general] |

### LNK · 链接管理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| LNK1-stub | 40 | 建最小存根 | general | [shiji-kb] |
| LNK2-fix-links | 10 | 修复 broken wikilinks | general | [shiji-kb] |
| LNK3-add-alias | 5 | 加别名到 aliases 字段 | general | [shiji-kb] |
| LNK4-disambig-link-fix | 15 | 消歧义驱动的断链修复（同词多义场景） | general | [shiji-kb] |
| LNK5-high-freq-redirect | 10 | 高频断链别名建 REDIRECT 页（≥8 次触发） | general | [shiji-kb] |
| LNK6-corpus-volume-wikify | 30 | 语料卷页专项 Wikify（Append-Only 约束） | general | [shiji-kb] |
| LNK7-book-title-wikilink | 20 | 书名/论文名 wikilink 标注 | general | [shiji-kb] |
| LNK8-add-related | 10 | 补相关词条节 | general | [shiji-kb] |
| LNK9-cross-link | 10 | 互链关联页面 | general | [shiji-kb] |
| LNK10-add-redirect | 5 | 建重定向页 | general | [shiji-kb] |
| LNK11-see-also | 5 | 详细参见增补 | general | [shiji-kb] |
| LNK12-wikilink-integrity | 30 | 单词内部 wikilink 检测与修复 | general | [shiji-kb] |
| LNK13-wikilink-bonding | 30 | Wikilink 词边界审计修复（[[A]]的B→[[A的B]]） | general | [shiji-kb] |
| LNK14-union-audit | 30 | REDIRECT 合并完整性审计 | general | [shiji-kb] |
| LNK15-alias-namespace-dedup | 25 | 别名命名空间去重 | general | [shiji-kb] |
| LNK16-cross-project-skill-port | 20 | 跨项目技能移植（差异分析 + local/覆盖文件生成） | general | [shiji-kb] |
| LNK17-inline-disambig-note | 20 | 行内消歧注注入（同名异人首次出现旁注"按：..."） | general | [shiji-kb] |
| LNK18-create-missing-redirects | 5 | 缺失页面批量创建 redirect（JSON 映射驱动） | general | [shiji-kb] |

### LNT · 格式检查

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| LNT1-paragraph-format-lint | 20 | 段落格式质量检查（引号完整性/平行结构/过度分段） | general | [shiji-kb] |
| LNT2-punctuation-format-lint | 15 | 标点格式质量检查（全角/半角/引号配对/间距） | general | [shiji-kb] |
| LNT3-frontmatter-integrity | 10 | Frontmatter 结构完整性检查（技能/基因定义文件） | general | [shiji-kb] |
| LNT4-html-quality-lint | 8 | HTML 质量检查（结构/编码/标题/资源引用） | general | [shiji-kb] |
| LNT5-table-format-lint | 5 | Markdown 表格格式检查（CJK 宽字符感知对齐） | general | [shiji-kb] |
| LNT6-lint-list-spacing | 5 | epub→Pandoc 列表标记后缺失空格修复（数字序号/节号/实心点） | general | [aima] |
| LNT7-quote-break-repair | 10 | 段首引号碎片修复（」/』开头段落合并回上一段） | general | [honglou] |
| LNT8-classical-format-lint | 25 | 古籍格式专项检查（赞文/标题编号/分节位置/段落编号完整性） | classical-chinese | [shiji-kb] |
| LNT9-partial-wikilink-lint | 10 | 英文单词内部 wikilink 检查（GR[[OSS]]BERG 类问题） | general | [ai-history] |
| LNT10-footnote-position-lint | 12 | 脚注位置与配对检查（epub散落脚注→章末；[^N]配对验证） | general | [aima, shiji-kb] |
| LNT11-footnote-completeness | 10 | 脚注完整性验证（TXT 路径脚注标记总数 vs MD 脚注定义数对比） | general | [aima] |
| LNT12-non-latin-ocr | 15 | 非拉丁字符 OCR 核验（CJK/数学/特殊符号误识别检测） | general | [aima] |
| LNT13-annotation-symbol-cleanup | 30 | 标注符号清理（KG 泄漏的〖◆〗〖;〗⟦⟧等还原为干净文本/wikilink） | classical-chinese | [shiji-kb] |

### MTD · 方法论

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| MTD1-create-skill | 120 | 创建方法论 skill 类型页 | general | [shiji-kb] |
| MTD3-page-schema-template | 45 | 页面细分类型图式反思与模板积累（W9 触发） | general | [shiji-kb] |
| MTD4-practice-distill | 20 | 实践知识持续沉淀 | general | [shiji-kb] |

### NER · 实体消歧与分类

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| NER1-person-disambig | 80 | 人名消歧——同名异人/异名同人映射 | classical-chinese | [shiji-kb] |
| NER2-render-publish | 30 | 实体标注渲染与发布——HTML可视化 + GitHub Pages | classical-chinese | [shiji-kb] |
| NER3-time-entity-disambig | 50 | 时间实体消歧——纪年→公元年映射 | classical-chinese | [shiji-kb] |
| NER4-place-classify | 30 | 地名二级分类——水域/山脉/郡/县等14类 | classical-chinese | [shiji-kb] |
| NER5-official-classify | 30 | 官职二级分类——三公/九卿/军职等21类 | classical-chinese | [shiji-kb] |
| NER6-person-classify | 40 | 人物二级分类——帝王/将相/谋臣等16类 + alias合并 | classical-chinese | [shiji-kb] |
| NER7-state-classify | 20 | 邦国二级分类——诸侯国/王国/帝国等11类 | classical-chinese | [shiji-kb] |

### NEW · 新建内容

NEW 覆盖所有新建页面场景，通常由 SCN 发现队列驱动触发。按内容类型分四类：**通用词条建页**（NEW1 基本页；NEW14 分类索引；NEW26 年份索引；NEW27 技术时间线；NEW28 国家索引；NEW34 静态分类；NEW30 字段批量回填）适用于所有 wiki，在 SCN 发现后排队执行；**古籍专项建页**（NEW16 官职历任；NEW17 君主列表；NEW18/21 年份/年号；NEW19 同名消歧；NEW20 成语典故；NEW22 历史名句；NEW33 政权）配合 NER/COR/RSN 系列输出，在实体分类完成后触发；**文学虚构建页**（NEW5 诗词；NEW8 金句；NEW9 纪元；NEW12 人物分类树；NEW13 虚构科技；NEW31/32/35 科学桥接/社会风貌/虚构年表）为 honglou 和 three-body 专用；**学术类建页**（NEW24 机构；NEW25 概念）为 ai-history 专用。NEW10/11 本体与人物群体建页是 NER 完成后的升格步骤；NEW15 自提案是 Butler W5 反思阶段的自演进机制。

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| NEW1-create-page | 100 | 新建 basic/standard 页面 | general | [shiji-kb] |
| NEW5-poem-batch-create | 150 | 批量诗词专属页面建页（含全文） | literary-fiction | [shiji-kb] |
| NEW8-quote-page | 60 | 独立金句词条页（type=quote，含 PN 定位） | general | [three-body] |
| NEW9-era-page | 40 | 虚构宇宙纪元页（type=era） | sci-fi | [three-body] |
| NEW10-entity-ontology-build | 100 | 实体分类本体构建（迭代反思法，10 轮精度收敛） | general | [shiji-kb] |
| NEW11-person-group-overview | 80 | 人物群体总结页（同类型≥5 页时建 type=overview） | general | [shiji-kb] |
| NEW12-character-taxonomy | 100 | 人物多维度精细分类树（粗粒度 tag 精化升级） | literary-fiction | [three-body] |
| NEW13-fictional-tech-page | 35 | 虚构科技词条三层模板（原理/叙事功能/宇宙学意义） | sci-fi | [three-body] |
| NEW14-category-index-build | 25 | 分类索引页构建（≥10 词条触发，::: query 动态聚合） | general | [shiji-kb] |
| NEW15-dream-round-proposal | 60 | 梦境轮次自提案（每 3 次 W5 反思触发，基因自发现） | general | [shiji-kb] |
| NEW16-office-page-build | 150 | 官职历任者页构建（五正则模式提取 + is_valid_name 六维过滤） | classical-chinese | [shiji-kb] |
| NEW17-ruler-list-page | 200 | 君主列表综述页（政权完整君主列表 + 传承关系树） | classical-chinese | [shiji-kb] |
| NEW18-year-page | 80 | 历史年份页（三重纪年干支/年号/西元） | classical-chinese | [shiji-kb] |
| NEW19-homonym-disambig | 60 | 同名实体消歧义处理（主体策略 + 全加后缀策略，行内注格式） | classical-chinese | [shiji-kb] |
| NEW20-idiom-page | 60 | 历史典故成语词条（verify_idiom_in_corpus 双路验证） | classical-chinese | [shiji-kb] |
| NEW21-reign-era-page | 60 | 年号词条建页 | classical-chinese | [shiji-kb] |
| NEW22-historical-quote-page | 50 | 历史名句词条（type=名句，PN 精确定位 + 臣光曰专项） | classical-chinese | [shiji-kb] |
| NEW24-organization-page-build | 60 | 机构词条建页（时间线/主题/双锚点三种叙事策略） | academic-text | [shiji-kb] |
| NEW25-concept-page-build | 40 | 概念词条建页（algorithm/paradigm/test 三类导语，发展历程时间表） | academic-text | [shiji-kb] |
| NEW26-year-page-build | 25 | 年份索引页建页（四类 ::: query） | general | [shiji-kb] |
| NEW27-timeline-page-build | 30 | 技术领域时间线页建页（≥8 词条且跨≥3 年代触发） | general | [shiji-kb] |
| NEW28-country-page-build | 15 | 国家索引页建页（人物+机构双 query 块） | general | [shiji-kb] |
| NEW30-field-batch-populate | 30 | 实体字段批量参数化回填 | general | [three-body] |
| NEW31-science-reality-bridge | 25 | 科学现实桥接（三体系列与现实科技对照） | sci-fi | [three-body] |
| NEW32-social-fabric-synthesis | 30 | 社会风貌综合页面构建 | literary-fiction | [three-body] |
| NEW33-regime-page-build | 25 | 政权页面构建 | classical-chinese | [shiji-kb] |
| NEW34-static-category-build | 6 | 静态分类索引页生成（每类型一页，按 ID 排序） | general | [three-body] |
| NEW35-fictional-chronology-build | 120 | 虚构纪元年表构建（跨章事件时间轴） | literary-fiction | [three-body] |

### ONT · 本体构造

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| ONT1-entity-to-class | 60 | 实体→本体升格——分类树→OWL/RDF TTL | general | [shiji-kb] |
| ONT2-bottom-up-taxonomy | 80 | Bottom-Up概念分类树——实例→归纳→拆分/合并 | general | [shiji-kb] |

### PRJ · 项目管理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| PRJ1-issue-track | 20 | Issue管理——7类分类 + 需求/问题跟踪 | general | [shiji-kb] |
| PRJ2-git-version-control | 10 | Git版本管理——原子提交 + 规范message | general | [shiji-kb] |
| PRJ3-changelog-maintain | 15 | CHANGELOG维护——版本变更 + 里程碑 | general | [shiji-kb] |
| PRJ4-file-org-standardize | 15 | 文件组织规范——目录结构 + 分类决策树 | general | [shiji-kb] |
| PRJ5-skill-engineering | 30 | Skill工程化——经验提炼 + 质量检查 | general | [shiji-kb] |
| PRJ6-cost-time-track | 10 | 成本与时间统计——Token/工时/效率报告 | general | [shiji-kb] |
| PRJ7-build-dist | 10 | 发布 dist 构建（memex 引擎打包发布） | memex-admin | [memex] |
| PRJ8-law-update | 10 | 安全更新 LAW.md（触发条件/允许操作/宪法合规检查/提交规范） | general | [aima] |

### PRE · 预处理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| PRE1-build-sentence-index | 5 | 句子库构建 | general | [shiji-kb] |
| PRE2-split-long-paragraph | 3 | 超长段落语义拆分 | general | [shiji-kb] |
| PRE3-entity-count-aggregate | 30 | 实体出现次数三层聚合（canonical 合并/去重/粒度统一） | general | [shiji-kb] |
| PRE4-temporal-anchor | 50 | 叙事年份→公元年映射（五层消歧策略） | classical-chinese | [shiji-kb] |
| PRE5-schema-migrate | 40 | Wiki 规范版本迁移（frontmatter/type/格式系统性升级） | general | [shiji-kb] |
| PRE6-corpus-linebreak-repair | 15 | PDF OCR 书稿伪换行修复 | general | [shiji-kb] |
| PRE7-chapter-pn-assign | 40 | 章节段落 PN 编号全量标注 | general | [shiji-kb] |
| PRE8-chapter-semantic-sectioning | 50 | 章节语义分节 | classical-chinese | [shiji-kb] |
| PRE9-corpus-ocr-qa | 40 | 语料 OCR 质量保证 | general | [shiji-kb] |
| PRE10-dialogue-visual-format | 20 | 对话/引文视觉格式标准化 | literary-fiction | [three-body] |
| PRE11-entity-annotation-pipeline | 200 | 实体标注五阶段流水线（含 18 类 Token 标注） | classical-chinese | [shiji-kb] |
| PRE12-normalize-pandoc-spans | 10 | epub→Pandoc {.class} span 语法转 CommonMark（11 种转换规则） | general | [aima] |
| PRE13-normalize-fig-blocks | 8 | {.fig-num} 图注转 :::image 语义块（含图号/标题结构化） | general | [aima] |
| PRE14-normalize-table-blocks | 10 | grid/pipe table 转 :::table 语义块（含 caption 检测） | general | [aima] |
| PRE15-image-qa | 20 | 语料图片质量检查（分辨率/可读性/重复/缺失四类） | general | [aima] |
| PRE16-image-table-transcription | 30 | 图片即表格转录（OCR + 结构化提取） | general | [aima] |
| PRE17-pdf-dual-extract | 20 | PDF 双路径提取（TXT 真值基准 + ppx 结构化 MD） | general | [] |
| PRE18-heading-structure-rebuild | 25 | ppx 扁平标题层级重建（对照目录映射为 4 级结构） | general | [] |

### QLT · 质量审计

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| QLT1-quality-audit | 100 | 随机质量抽查 | general | [shiji-kb] |
| QLT4-stub-triage | 30 | 存根优先级排序 | general | [shiji-kb] |
| QLT6-size-loss-detection | 3 | 字数损失危机检测（每次 edit 后强制执行，三级阈值） | general | [shiji-kb] |
| QLT7-list-page-gap | 20 | 列表页成员缺口检测 | general | [shiji-kb] |
| QLT9-editorial-quality-gate | 15 | 编辑质量治理/废话检测 | general | [shiji-kb] |
| QLT10-quality-assessment-7d | 7 | 7 维质量评分（完整/引用/多角度/叙事/互联/分析/数据） | general | [three-body] |
| QLT11-editorial-fluff-detection | 5 | 废话三类检测（T1复读/T2评价语/T3阐释性提升） | general | [three-body] |
| QLT12-random-sample-diagnosis | 20 | 随机抽样诊断（随机5页×8项清单，问题写入队列，本轮不直接修复） | general | [shiji-kb] |

### QUO · 引文标注

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| QUO1-add-quote | 20 | 补原文 blockquote 引文块 | general | [shiji-kb] |
| QUO2-add-pn-citations | 15 | 补行内 PN 引注 | general | [shiji-kb] |
| QUO3-add-section | 30 | 补以引文为主体的新节 | general | [shiji-kb] |
| QUO4-enrich-original-quote | 30 | 总结式 PN 升级为 blockquote | general | [honglou] |
| QUO5-poem-annotate | 25 | 诗词逐句注析（honglou 专用） | literary-fiction | [three-body] |
| QUO6-pn-verify | 15 | 核验 PN 引注正确性 | general | [shiji-kb] |
| QUO7-pn-format-lint | 10 | PN 引注格式全库巡检 | general | [three-body] |
| QUO8-citation-relevance-audit | 30 | 引文相关性逐页审查与替换 | general | [shiji-kb] |
| QUO9-empty-bracket-repair | 10 | 批量建页空括号引文修复 | general | [shiji-kb] |
| QUO10-cross-chapter-pn-verify | 20 | 跨章 PN 与引文语义一致性核验 | general | [shiji-kb] |
| QUO11-poem-prophecy | 25 | 诗词谶语与应验标注（伏笔跨章关联） | literary-fiction | [three-body] |
| QUO12-poly-genres-annotate | 30 | 多文体韵文差异化注析（曲/谜/对联/诔文/联句） | literary-fiction | [three-body] |
| QUO13-gloss-citation | 20 | 传统注疏引文标注（脂批/集注/朱批） | literary-fiction | [three-body] |
| QUO14-textual-criticism | 15 | 引文版本来源标注（多版本差异处理） | literary-fiction | [three-body] |
| QUO15-poet-signature | 25 | 诗人风格与人物性格映射（人物↔诗词互见） | literary-fiction | [three-body] |
| QUO16-cross-volume-pn-arc | 35 | 跨卷 PN 引文弧线规划（起→转→结叙事弧） | general | [shiji-kb] |
| QUO17-full-prose-citation | 25 | 整篇散文/诏令全文引用（不截断，嵌套 blockquote+PN 标注） | general | [shiji-kb] |
| QUO18-foreshadowing-track | 30 | 伏笔/互见发现标注 | general | [three-body] |
| QUO19-genre-deep-annotation | 25 | 特殊文体深度解析 | literary-fiction | [three-body] |
| QUO20-entity-citation-search | 30 | 基于实体标注的结构化引文检索 | classical-chinese | [shiji-kb] |
| QUO21-pn-sentence-alignment-check | 30 | PN 块句子对齐检测（修正摘录首句而非含实体名句的系统性错误） | classical-chinese | [shiji-kb] |
| QUO22-assertion-pn-density-fix | 40 | 断言 PN 密度修复（叙述句/PN 比>5 的页面为关键断言追加行内 PN 引注） | classical-chinese | [shiji-kb] |

### RCH · 深化丰富

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| RCH1-enrich-page | 50 | 追加内容到已有页面 | general | [shiji-kb] |
| RCH2-enrich-quality | 30 | 质量升档（禁止纯标签升级） | general | [shiji-kb] |
| RCH3-add-explanation | 40 | 补充解释性段落（概念/背景） | general | [ai-history, external] |
| RCH4-multi-perspective | 50 | 多视角深化：他人视角 + 作者笔法双节 | general | [honglou] |
| RCH5-thematic-synthesis | 120 | 跨章主题综合页（纪元生活指南/制度变迁等） | general | [three-body] |
| RCH6-reference-page-enrich | 40 | 参考文献词条标准化升档（七步工作流） | academic-text | [shiji-kb] |
| RCH7-reading-guide-build | 80 | 进阶阅读指南体系（方向子页 + 枢纽页，PN 顺序排序） | general | [shiji-kb] |
| RCH8-chapter-overview | 60 | 章节概览表建设——篇章类型/时段/主角/核心主题/关键事件/段落数/字数等元数据 | classical-chinese | [shiji-kb] |
| RCH9-historical-evaluation-section | 40 | 历代评价四段式节（史官视角/同代定论/后世争议/历史影响，适用古籍知识库） | classical-chinese | [shiji-kb] |

### RSN · 逻辑推理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| RSN1-birth-death-infer | 60 | 人物生卒年推断——年龄/在位/亲属三层约束 | classical-chinese | [shiji-kb] |
| RSN2-surname-reason | 50 | 姓氏推理——先秦姓/氏区分 + 多轮迭代 R1-R7 | classical-chinese | [shiji-kb] |
| RSN3-contradiction-detect | 40 | 矛盾/反常检测——跨篇章矛盾 + 常识违反 | classical-chinese | [shiji-kb] |
| RSN4-source-trace | 50 | 史源溯源推理——信息传播链 + 可靠性评估 | classical-chinese | [shiji-kb] |
| RSN5-fact-credibility | 80 | 事实可信度评估——七大多学科推理方法 | classical-chinese | [shiji-kb] |

### REL · 关系构建

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| REL1-event-relation-discover | 60 | 事件关系发现——9种关系类型(因果/先后等) | classical-chinese | [shiji-kb] |
| REL2-entity-relation-build | 50 | 实体关系构建——非人物实体关联 + SPO三元组 | classical-chinese | [shiji-kb] |
| REL3-person-relation-build | 80 | 人物关系构建——共现→家族→政治三层递进 | classical-chinese | [shiji-kb] |
| REL4-spo-triple-extract | 100 | 原子事实SPO抽取——S-P-O全汉字知识图谱事实层 | classical-chinese | [shiji-kb] |
| REL5-war-event-identify | 40 | 战争事件专项识别——战争知识子图 | classical-chinese | [shiji-kb] |

### CRR · 实体审查纠错

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| CRR1-chapter-entity-reflection | 50 | 按章实体标注反思（五步协议 + 134 条规律库） | classical-chinese | [shiji-kb] |
| CRR2-cross-type-entity-migration | 35 | 跨类型实体迁移（always/context/exclude 三分词表 + 两阶段执行） | classical-chinese | [shiji-kb] |
| CRR3-entity-boundary-repair | 40 | 实体边界错误修复（主动搜索诸 X/群 X 等已知模式） | classical-chinese | [shiji-kb] |
| CRR4-type-internal-multround-reflection | 60 | 按类型多轮反思纠错（R2 未分类驱动 + R7 白名单审计 + L1-L5 分层诊断） | classical-chinese | [shiji-kb] |
| CRR5-entity-taxonomy-audit | 20 | 实体分类体系反思审计 | general | [shiji-kb] |

### RFT · 重构整理

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| RFT1-deduplicate | 50 | 去重合并页面 | general | [shiji-kb] |
| RFT2-restructure-sections | 40 | 章节重组（重排 H2 节序） | general | [honglou] |
| RFT3-segment-paragraphs | 200 | 章节长段落语义切分（不增删字符） | general | [shiji-kb] |
| RFT4-chapter-cross-link | 30 | 章节互见法增强（追加跨章叙事关联节） | general | [shiji-kb] |
| RFT5-type-system-reclassify | 50 | 类型体系扩展与批量迁移（concept→theory/system/method 等） | general | [shiji-kb] |
| ~~RFT6-concept-taxonomy-decompose~~ | — | 已迁移至 EVV4 | — | — |
| RFT7-year-page-dedup | 30 | 年份页三层冗余清理（born/event/reference 重叠去重→聚合视图） | general | [shiji-kb] |
| RFT8-group-by-query-refactor | 20 | 统计页 group_by query 改造（静态列表→动态 ::: query） | general | [shiji-kb] |
| RFT9-narrative-restructure | 50 | 段落/叙事逻辑深度重组（去除重复叙事、修正段落顺序） | general | [shiji-kb] |
| RFT10-dedup-wiki-pages | 10 | 页面去重合并（质量评分 + 文件名自动检测） | general | [shiji-kb] |

### RHT · 修辞标注

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| RHT1-idiom-annotation | 30 | 成语/修辞标注（识别成语→消歧义为现代通行说法→标注修辞类型） | classical-chinese | [shiji-kb] |

### RUL · 规则积累

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| RUL1-annotation-error-to-rule | 15 | 标注错误→规则反向积累（修正错误→分析模式→更新规则→应用到其他章节） | general | [shiji-kb] |

### SAF · 项目安全

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| SAF1-project-safety-settings | 5 | 新项目安全配置（deny 列表 / Git 安全 / 文件保护） | general | [shiji-kb] |

### SRH · 搜索索引构建

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| SRH1-build-fts-index | 5 | 全文索引构建（章节页面 → fts-index.json） | general | [honglou, tongjian, shiji-kb] |

### SCN · 扫描发现

SCN 是知识库发现与覆盖度评估的核心动作组，通常在 Butler 调度的探索阶段（W1/W5）最先执行，产出队列后再由 NEW/RCH/FIX 消费。按功能分五类：**系统性词条发现**（SCN1 通用发现入口；SCN2/12/22 从章节/卷册/全量维度的语料扫描；SCN10 按分类穷举；SCN13 主题域批量发现；SCN21 成语系统发现）产出待建词条队列；**覆盖度量化**（SCN5 人物覆盖普查；SCN7 红链频率排行；SCN9 外部 wiki 对比缺口；SCN11 语料覆盖率量化；SCN24 整体覆盖扫描）衡量 wiki 完整度；**质量门控**（SCN6 入队前数据源过滤；SCN14 旗舰页七维评分矩阵；SCN15 PN 准确性审计；SCN17 断链领域分类过滤；SCN19 零修订页面检测）在发现→建页流程中把关；**叙事场景发现**（SCN3 叙事记忆场景扫描；SCN8 主题分组语义扫描；SCN18 隐藏宝藏发现；SCN20 逐章进度追踪；SCN25 名场面事件发现）专用于文学虚构类 wiki；**战略分析**（SCN4 方法论发现；SCN16 跨项目差异分析；SCN23 新 wiki 实体类型勘探）用于规划和新项目启动。

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| SCN1-discover | 50 | 运行发现工具，填充 queue | general | [shiji-kb] |
| SCN2-chapter-scan | 120 | 精读单章，系统发现遗漏实体 | general | [shiji-kb] |
| SCN3-scene-scan | 50 | 叙事记忆驱动的关键场景发现 | literary-fiction | [three-body] |
| SCN4-skill-discover | 60 | 从行为发现方法论候选（honglou） | general | [shiji-kb] |
| SCN5-person-coverage-scan | 30 | 人物词条完成后的未收录内容普查（依赖 PRE1） | general | [shiji-kb] |
| SCN6-source-quality-gate | 5 | 入队前数据源质量门（过滤虚假/歧义候选） | general | [shiji-kb] |
| SCN7-wanted-pages-scan | 30 | 全库红链频率扫描，生成 WantedPages 排行 | general | [shiji-kb] |
| SCN8-thematic-catalog | 80 | 主题分组语义扫描（discover 耗尽时的应急手段） | general | [three-body] |
| SCN9-external-wiki-gap | 60 | 外部 Wiki 对比缺口分析（Wikipedia/粉丝 wiki） | general | [three-body] |
| SCN10-category-exhaustive-discover | 80 | 分类穷举式词条发现（类别维度而非频率维度） | general | [shiji-kb] |
| SCN11-corpus-coverage-quantify | 30 | 语料覆盖率量化（语料实体 vs wiki 页面缺口分析） | general | [shiji-kb] |
| SCN12-volume-scan-discover | 50 | 逐卷系统扫描补全词条（结构驱动，batch_scan 逆序扫描 + 进度追踪） | general | [shiji-kb] |
| SCN13-theme-batch-discover | 100 | 主题域穷举式批量发现（领域专家词汇表，≥2 命中入队） | general | [shiji-kb] |
| SCN14-premium-quality-matrix | 50 | 旗舰页 P1-P7 七维评分矩阵 | general | [shiji-kb] |
| SCN15-pn-accuracy-audit | 30 | PN 引文准确性审计（corpus 对齐验证） | general | [shiji-kb] |
| SCN16-cross-project-diff | 30 | 跨项目全维度差异分析 | general | [honglou] |
| SCN17-broken-link-domain-filter | 15 | 断链领域分类过滤 | general | [shiji-kb] |
| SCN18-hidden-gem-discovery | 20 | 隐藏宝藏内容发现 | literary-fiction | [three-body] |
| SCN19-zero-revision-discovery | 10 | 零修订页面检测 | general | [shiji-kb] |
| SCN20-chapter-scan-progress | 10 | 逐章扫描进度追踪（status/next/scan/advance/record 闭环） | general | [three-body] |
| SCN21-idiom-discover | 120 | 语料成语系统性发现（二字/四字/典故三层扫描） | general | [shiji-kb] |
| SCN22-entity-scan-pipeline | 200 | 多类型实体全量扫描管线（批量 Agent 并发，覆盖率追踪） | general | [shiji-kb] |
| SCN23-entity-type-survey | 90 | 知识结构摸底：实体类型勘探（新 wiki 类型体系首次推导，输出 type-survey.md） | general | [aima] |
| SCN24-coverage-scan | 200 | 全量语料覆盖扫描（系统对比语料实体与 wiki 页面缺口） | general | [three-body] |
| SCN25-scene-discover | 150 | 名场面事件发现（叙事高密度段落结构化提取） | literary-fiction | [three-body] |
| SCN26-entity-insight-generate | 30 | 实体关联洞察生成（主动提假设、检索证据，写入 insight_queue.md） | classical-chinese | [shiji-kb] |

### STC · 结构分析

| 文件 | WU | 说明 | scope | sources |
|------|-----|------|-------|---------|
| STC1-verse-block-detect | 40 | 语义区块与韵文检测——太史公曰/赞/策论/韵文 | classical-chinese | [shiji-kb] |
| STC2-commentary-align | 60 | 注释对齐标注——三家注与原文逐句对齐 | classical-chinese | [shiji-kb] |
| STC3-discourse-relation | 80 | 篇章语义关系——句间/段间因果/并列/递进等 | classical-chinese | [shiji-kb] |
| STC4-pos-tag | 60 | 词法分析/POS标注——字级词性标注 | classical-chinese | [shiji-kb] |
| STC5-text-metrics | 15 | 文本统计——字数/句长/词频/实体密度 | classical-chinese | [shiji-kb] |
| STC6-table-semantic-analyze | 60 | 表格维度语义分析——年表行列关系挖掘 | classical-chinese | [shiji-kb] |
| STC7-domain-glossary | 40 | 领域词表构建——19类专项词表提取 | classical-chinese | [shiji-kb] |
| STC8-anaphora-resolve | 50 | 指代消解——人称代词/身份指代链 | classical-chinese | [shiji-kb] |

每个动作的 scope 值见上表，值为 general / classical-chinese / literary-fiction / sci-fi / academic-text 之一。

> **废弃文件**：`FIX6-fix-emdash.md` 已废弃，功能合并入 `HKP31-fix-dash-density`。
