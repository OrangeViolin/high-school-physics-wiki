# atomic/ — 原子任务定义库

原子任务库，收录来自所有 wiki 项目（ai-history、honglou、tongjian、three-body、shiji-kb）的标准化原子动作定义。

## 设计原则

1. **通用性**：每个动作文件描述的是跨项目通用的逻辑，不含项目特定配置
2. **完备性**：即使本项目不适用的动作也收录（`applicable: false`），方便迁移参考
3. **前缀约定**：均为三字母缩写，取自英文动词/名词的首辅音字母
4. **local 覆盖**：本项目的特殊设定放在 `local/` 子目录

## 前缀体系

| 前缀 | 全称 | 性质 | 原分组 | 说明 |
|------|------|------|--------|------|
| `PRE` | **Pre**processing | 预处理 | — | 数据库构建等原子预处理步骤 |
| `NEW` | **N**ew/**E**nrich/**W**rite | 新建内容 | W2 A组 | 创建或扩充页面 |
| `QUO` | **Quo**tation | 引文标注 | W2 B组 | 添加 blockquote 和 PN 引注 |
| `LNK` | **L**i**n**/**K**ing | 链接管理 | W2 C组 | 存根、断链、别名 |
| `SCN` | **Sc**a**n** | 扫描发现 | W2 D组 | 发现缺失词条 |
| `BLK` | **B**u**lk** | 批量操作 | W2 E组 | 批量链接化、外部导入 |
| `IMG` | **Im**a**g**e | 配图 | W2 G组 | 图片获取与生成 |
| `FIX` | **Fix** | 错误修复 | W2 R组 | 恢复丢失内容 |
| `MTD` | **M**e**th**o**d** | 方法论 | W2 S组 | 方法论页（特殊） |
| `HKP` | **H**ouse**K**ee**P**ing | 内务维护 | W10 H组 | 健康度维护与整理 |
| `AFF` | **Aff**iliation | 机构关联管理 | — | ai-history 人物/文献机构字段推断与维护 |
| `CHK` | **Ch**ec**k**list | 质检清单 | — | 词条升档后的结构化质量核查 |
| `REF` | **Ref**lection | 实体反思纠错 | — | 实体标注质量反思循环（按章/跨类型/边界/多轮） |

## 动作索引

### PRE · 预处理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| PRE1-build-sentence-index | 5 | 构建句子库（sentence index） | ✅ |
| PRE2-entity-annotation-pipeline | 200 | 原始文本→实体索引五阶段流水线（含18类Token标注） | ❌ |
| PRE3-entity-count-aggregate | 30 | 实体出现次数三层聚合（canonical合并/去重/粒度统一）| ⚠️ |
| PRE4-temporal-anchor | 50 | 叙事年份→公元年映射（五层消歧策略，覆盖率22%→77%）| ⚠️ |
| PRE5-schema-migrate | 40 | Wiki规范版本迁移（frontmatter/type/格式系统性升级）| ✅ |
| PRE6-corpus-linebreak-repair | 30 | PDF OCR书稿伪换行修复（四规则判断+PRE7前置依赖）| ✅ |
| PRE7-chapter-pn-assign | 60 | 章节段落PN编号全量标注（图片/代码/对话/普通段四类，顺序校验）| ✅ |

### NEW · 新建内容

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| NEW1-create-page | 100 | 新建 basic/standard 页面 | ✅ |
| NEW2-enrich-page | 50 | 追加内容到已有页面 | ✅ |
| NEW3-enrich-quality | 30 | 质量升档（禁止纯标签升级）| ✅ |
| NEW4-add-explanation | 30 | 补充解释性段落（概念/背景）| ✅ |
| NEW5-poem-batch-create | 150 | 批量诗词专属页面建页（含全文）| ❌ |
| NEW6-multi-perspective | 50 | 多视角深化：他人视角+作者笔法双节 | ✅ |
| NEW7-thematic-synthesis | 120 | 跨章主题综合页（纪元生活指南/制度变迁等）| ✅ |
| NEW8-quote-page | 60 | 独立金句词条页（type=quote，含 PN 定位）| ✅ |
| NEW9-era-page | 40 | 虚构宇宙纪元页（type=era，起止事件+活跃人物+纪元特征）| ❌ |
| NEW10-entity-ontology-build | 100 | 实体分类本体构建（迭代反思法，10轮精度收敛）| ✅ |
| NEW11-person-group-overview | 80 | 人物群体总结页（同类型≥5页时建 type=overview）| ✅ |
| NEW12-character-taxonomy | 100 | 人物多维度精细分类树（粗粒度 tag 精化升级）| ✅ |
| NEW13-fictional-tech-page | 35 | 虚构科技词条三层模板（原理/叙事功能/宇宙学意义）| ❌ |
| NEW14-category-index-build | 25 | 分类索引页构建（≥10词条触发，::: query 动态聚合）| ✅ |
| NEW15-dream-round-proposal | 60 | 梦境轮次自提案（每3次W5反思触发，原子动作自发现）| ✅ |
| NEW16-office-page-build | 150 | 官职历任者页构建（五正则模式提取+is_valid_name六维过滤）| ✅ |
| NEW17-ruler-list-page | 200 | 君主列表综述页（政权完整君主列表+传承关系树）| ✅ |
| NEW18-year-page | 80 | 历史年份页（三重纪年干支/年号/西元，compute_year_info计算）| ❌ |
| NEW19-homonym-disambig | 60 | 同名实体消歧义处理（主体策略+全加后缀策略，行内注格式）| ✅ |
| NEW20-idiom-page | 60 | 历史典故成语词条（verify_idiom_in_corpus双路验证）| ✅ |
| NEW21-reign-era-page | 60 | 年号词条建页（年号起止/皇帝/重大事件，同名跨朝加后缀）| ❌ |
| NEW22-historical-quote-page | 50 | 历史名句词条（type=名句，PN精确定位+臣光曰专项）| ✅ |
| NEW23-reference-page-enrich | 60 | 参考文献词条深化（七步工作流，BibTeX/内容提要/corpus引文/涉及概念）| ✅ |
| NEW24-organization-page-build | 70 | 机构词条建页（时间线/主题/双锚点三种叙事策略）| ✅ |
| NEW25-concept-page-build | 50 | 概念词条建页（algorithm/paradigm/test三类导语，发展历程时间表）| ✅ |
| NEW26-year-page-build | 40 | 年份索引页建页（四类::: query，born/died/event/reference）| ✅ |
| NEW27-timeline-page-build | 45 | 技术领域时间线页建页（≥8词条且跨≥3年代触发）| ✅ |
| NEW28-country-page-build | 35 | 国家索引页建页（人物+机构双 query 块，nationality字段驱动）| ✅ |
| NEW29-reading-guide-build | 80 | 进阶阅读指南体系（方向子页+枢纽页，PN顺序排序）| ✅ |

### QUO · 引文标注

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| QUO1-add-quote | 20 | 补原文 blockquote 引文块 | ✅ |
| QUO2-add-pn-citations | 15 | 补行内 PN 引注 | ✅ |
| QUO3-add-section | 30 | 补以引文为主体的新节 | ✅ |
| QUO4-enrich-original-quote | 30 | 总结式PN升级为blockquote | ✅ |
| QUO5-poem-annotate | 25 | 诗词逐句注析（honglou专用）| ❌ |
| QUO6-pn-verify | 15 | 核验 PN 引注正确性 | ✅ |
| QUO7-pn-format-lint | 10 | PN 引注格式全库巡检 | ✅ |
| QUO8-citation-relevance-audit | 30 | 引文相关性逐页审查与替换 | ✅ |
| QUO9-empty-bracket-repair | 10 | 批量建页空括号引文修复（自链接避免逻辑残留）| ✅ |
| QUO10-cross-chapter-pn-verify | 20 | 跨章 PN 与引文语义一致性核验 | ✅ |
| QUO11-poem-prophecy | 25 | 诗词谶语与应验标注（伏笔跨章关联）| ❌ |
| QUO12-poly-genres-annotate | 30 | 多文体韵文差异化注析（曲/谜/对联/诔文/联句）| ❌ |
| QUO13-gloss-citation | 20 | 传统注疏引文标注（脂批/集注/朱批）| ❌ |
| QUO14-textual-criticism | 15 | 引文版本来源标注（多版本差异处理）| ✅ |
| QUO15-poet-signature | 25 | 诗人风格与人物性格映射（人物↔诗词互见）| ❌ |
| QUO16-cross-volume-pn-arc | 35 | 跨卷PN引文弧线规划（起→转→结叙事弧，避免随机散点）| ✅ |
| QUO17-full-prose-citation | 25 | 整篇散文/诏令全文引用（不截断，嵌套blockquote+PN标注）| ✅ |

### LNK · 链接管理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| LNK1-stub | 40 | 建最小存根 | ✅ |
| LNK2-fix-links | 10 | 修复 broken wikilinks | ✅ |
| LNK3-add-alias | 5 | 加别名到 aliases 字段 | ✅ |
| LNK4-disambig-link-fix | 15 | 消歧义驱动的断链修复（同词多义场景）| ✅ |
| LNK5-high-freq-redirect | 10 | 高频断链别名建 REDIRECT 页（≥8次触发）| ✅ |
| LNK6-corpus-volume-wikify | 30 | 语料卷页专项Wikify（Append-Only约束，去wikilink后原文不变验证）| ✅ |
| LNK7-book-title-wikilink | 20 | 书名/论文名wikilink标注（《》界定，不嵌套人名，首次出现）| ✅ |

### SCN · 扫描发现

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| SCN1-discover | 50 | 运行发现工具，填充 queue | ✅ |
| SCN2-chapter-scan | 120 | 精读单章，系统发现遗漏实体 | ✅ |
| SCN3-scene-scan | 50 | 叙事记忆驱动的关键场景发现 | ⚠️ |
| SCN4-skill-discover | 60 | 从行为发现方法论候选（honglou）| ❌ |
| SCN5-person-coverage-scan | 30 | 人物词条完成后的未收录内容普查（依赖 PRE1）| ✅ |
| SCN6-source-quality-gate | 5 | 入队前数据源质量门（过滤虚假/歧义候选）| ✅ |
| SCN7-wanted-pages-scan | 30 | 全库红链频率扫描，生成 WantedPages 排行 | ✅ |
| SCN8-thematic-catalog | 80 | 主题分组语义扫描（discover 耗尽时的应急手段）| ✅ |
| SCN9-external-wiki-gap | 60 | 外部 Wiki 对比缺口分析（Wikipedia/粉丝 wiki）| ✅ |
| SCN10-category-exhaustive-discover | 80 | 分类穷举式词条发现（类别维度而非频率维度）| ✅ |
| SCN11-corpus-coverage-quantify | 30 | 语料覆盖率量化（语料实体 vs wiki 页面缺口分析）| ✅ |
| SCN12-volume-scan-discover | 50 | 逐卷系统扫描补全词条（结构驱动，batch_scan逆序扫描+进度追踪）| ✅ |
| SCN13-theme-batch-discover | 100 | 主题域穷举式批量发现（领域专家词汇表，≥2命中入队）| ✅ |
| SCN14-premium-quality-matrix | 50 | 旗舰页P1-P7七维评分矩阵（≥5分=featured，精准缺失维度补全）| ✅ |
| SCN15-pn-accuracy-audit | 30 | PN引文准确性审计（corpus对齐验证，文字相似度≥85%）| ✅ |

### BLK · 批量操作

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| BLK1-wiki-import | 50 | 从 Wikipedia 批量导入 | ⚠️ |
| BLK2-wikify-chapters | 500 | 章节原文全量链接化（three-body）| ❌ |
| BLK3-wikilink-pass | 50 | 增量自动链接化（字典匹配） | ✅ |
| BLK4-semantic-wikilink-pass | 80 | 语义实体链接化（LLM 逐句判断，含无页面实体）| ✅ |
| BLK5-batch-from-datasource | 200 | 从结构化数据源批量建页（shiji侯国表经验）| ❌ |
| BLK6-external-link-migrate | 100 | 外部链接批量迁移为 wikilink（HTML→wiki迁移）| ❌ |
| BLK7-ext-person-import | 60 | 外延引用人物建页（历史诗人/典故作者）| ✅ |
| BLK8-reference-batch-create | 80 | 参考文献批量建页（refman.py三步命令，citation_type分类+slug冲突检测）| ✅ |
| BLK9-book-paper-tag-classify | 50 | 参考文献书/论文标签批量分类（citation_type→书籍/论文，other降级推断）| ✅ |
| BLK10-bulk-person-init | 100 | 人名对照表驱动批量人物初始化（stub级，中英文名/生卒/国籍/领域）| ✅ |

### IMG · 配图

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| IMG1-fetch-image | 5 | Wikimedia 获取图片（featured专用）| ⚠️ |
| IMG2-gen-image-prompt | 3 | 生成 AI 生图提示词 | ⚠️ |
| IMG3-add-war-map | 5 | 战役地图截图 | ❌ |
| IMG5-fetch-book-cover | 5 | 书封图片获取注入（Open Library/Google Books，ISBN优先，supersedes IMG2-fetch-book-cover）| ✅ |
| IMG6-extract-corpus-portrait | 20 | 从书稿提取人物肖像注入（corpus图片标记→person词条image字段）| ✅ |
| IMG7-batch-fetch-portrait | 3 | Wikimedia人物肖像批量获取（英文名→Wikipedia API→image字段）| ✅ |

### FIX · 错误修复（P0 最高优先级）

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| FIX1-restore-lost-section | 2 | 从历史版本恢复丢失节 | ✅ |
| FIX2-restore-citation-body | 3 | 恢复空洞引文节内容 | ✅ |
| FIX3-revert-expand-loss | 3 | 恢复 expand 导致的内容丢失 | ✅ |
| FIX4-fix-timeline-entry | 2 | 修复年表错误归属（shiji专用）| ❌ |
| FIX5-audit-repair-queue | 1 | 扫描内容损失，填充 repair 队列 | ✅ |
| FIX6-cot-text-repair | 40 | 链式推理文字检测与修复（AI wiki 专用）| ✅ |
| FIX8-type-field-audit | 30 | 页面类型字段系统性审计（特征词扫描检测误分类）| ✅ |
| FIX9-quote-attribution-audit | 40 | 引文溯源与归因审计（PN定位/归因/幻觉三层校验）| ✅ |
| FIX10-pn-format-repair | 30 | PN格式错误批量修复（顿号合并/斜线/全形斜线/括号内空格四类）| ✅ |
| FIX11-compound-wikilink-merge | 40 | 复合词Wikilink合并修复（H23地名+官名/H24通用，迭代5轮）| ✅ |
| FIX12-backfill-revision-history | 25 | 批量回填修订历史（git log解析+去重，补全早期词条修订记录）| ✅ |
| FIX13-office-table-duplicate-scan | 35 | 官职历任表重复/伪标题诊断（6种误提取模式+重复检测）| ✅ |
| FIX14-bibtex-wikilink-repair | 10 | BibTeX块内Wikilink污染修复（代码块内误注入[[wikilink]]清除）| ✅ |
| FIX15-frontmatter-wikilink-repair | 10 | Frontmatter纯文本字段Wikilink污染修复（label/description/aliases）| ✅ |
| FIX16-wikilink-false-positive-purge | 30 | 自动链接化误链批量清除（三道防线：黑名单/CJK边界/英文边界）| ✅ |
| FIX17-citation-type-audit | 25 | 参考文献citation_type字段审计修复（BibTeX字段优先级重判定）| ✅ |

### MTD · 方法论

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| MTD1-create-skill | 120 | 创建方法论 skill 类型页 | ❌ |
| MTD3-page-schema-template | 45 | 页面细分类型图式反思与模板积累（W9触发，高质量词条解构为模板）| ✅ |

### H · 内务维护（Housekeeping）

| 文件 | WU | 优先级 | 说明 | 本项目 |
|------|-----|--------|------|-------|
| HKP1-fix-links | 10 | P1 | 修复断链（高引用）| ✅ |
| HKP2-enrich-stub | 40 | P2 | stub 补内容 | ✅ |
| HKP3-add-quote | 20 | P2 | 补 blockquote 引文 | ✅ |
| HKP4-add-alias | 5 | P2 | 补别名 | ✅ |
| HKP5-add-related | 10 | P2 | 补相关词条节 | ✅ |
| HKP6-quality-audit | 100 | P3 | 随机抽查质量 | ✅ |
| HKP7-add-section | 20 | P2 | 补类型必要节 | ✅ |
| HKP8-cross-link | 10 | P2 | 互链关联页面 | ✅ |
| HKP9-update-description | 5 | P2 | 填 description 字段 | ✅ |
| HKP10-housekeeping-scan | 60 | P3/11轮 | 全库健康扫描 | ✅ |
| HKP11-reclassify | 5 | P2 | 修正 type 字段 | ✅ |
| HKP12-add-tags | 5 | P2 | 补 tags 标签 | ✅ |
| HKP13-format-check | 5 | P1 | 修复基础格式问题 | ✅ |
| HKP14-pn-placement-fix | 15 | P1 | PN 移入 blockquote | ✅ |
| HKP15-deduplicate | 50 | P1 | 去重合并页面 | ✅ |
| HKP16-add-redirect | 5 | P2 | 建 REDIRECT 页 | ✅ |
| HKP17-coverage-scan | 200 | P3/37轮 | 语料覆盖扫描 | ✅ |
| HKP18-stub-triage | 30 | P3/37轮 | 存根优先级排序 | ✅ |
| HKP19-books-field | 5 | P2 | 填 books 字段 | ❌ |
| HKP20-list-update | 30 | P2 | 更新列表页 | ✅ |
| HKP21-restructure-sections | 40 | P2 | 章节重组 | ✅ |
| HKP22-page-format-check | 5 | P1/11轮 | 全库格式巡检 | ✅ |
| HKP23-place-map | 10 | P2 | 地名地图截图 | ❌ |
| HKP24-war-map | 10 | P2 | 战役地图截图 | ❌ |
| HKP25-see-also | 5 | P2 | 详细参见增补 | ✅ |
| HKP26-scene-discover | 150 | P3/37轮 | 名场面事件发现 | ❌ |
| HKP27-publish | 20 | P3/17轮 | 发布 wiki | ✅ |
| HKP28-wikilink-integrity | 30 | P2 | 单词内部 wikilink 检测修复 | ✅ |
| HKP29-segment-paragraphs | 200 | P2/按需 | 章节原文长段落语义切分（不增删字符）| ❌ |
| HKP30-chapter-cross-link | 30 | P2 | 章节页面互见法：追加跨章叙事关联节 | ❌ |
| HKP31-fix-dash-density | 20 | P2 | 修复密集破折号段落（标点替换+分段）| ✅ |
| HKP32-single-char-disambig | 10 | P2 | 单字页面消歧义改名（字→字_(类别)）| ✅ |
| HKP33-queue-cleanup | 30 | P3/30轮 | 队列过期条目清理（多实例并行后）| ✅ |
| HKP34-high-citation-enrich | 300 | P2/按需 | 高引用页面并发深化（top-N 批量升级）| ✅ |
| HKP35-orphan-pn-merge | 15 | P2 | 孤独 PN 行合并（blockquote 内独立行 PN 归并）| ✅ |
| HKP36-wikilink-bonding | 30 | P2 | Wikilink 词边界审计修复（[[A]]的B→[[A的B]]）| ✅ |
| HKP37-union-audit | 30 | P3/50轮 | REDIRECT 合并完整性审计（事后查缺漏）| ✅ |
| HKP38-soft-delete | 5 | P2 | 页面软删除（type=deleted 或转 REDIRECT）| ✅ |
| HKP39-butler-task-diversity | 15 | P3/按需 | Butler 任务类型冷却（防止同类任务占满执行槽）| ✅ |
| HKP40-batch-fix-3phase | 20 | P2 | 批量质量问题三阶段修复（自动→TSV审查→延迟，含白名单）| ✅ |
| HKP41-deferred-items-tracking | 10 | P2 | 待审查清单跨轮追踪（质检副产品跨轮处理）| ✅ |
| HKP42-size-loss-detection | 3 | P0 | 字数损失危机检测（每次edit后强制执行，三级阈值）| ✅ |
| HKP43-character-relation-standardize | 30 | P2 | 人物关系字段标准化（father/spouse/employer wikilink）| ✅ |
| HKP44-multi-instance-lock | 50 | P1 | 多实例页面级锁（轮次全局锁+页面冲突检测二维机制）| ❌ |
| HKP45-stale-lock-cleanup | 20 | P1 | 孤立锁清理与补录（崩溃实例锁超时清理+轮号跳跃记录）| ❌ |
| HKP46-alias-namespace-dedup | 25 | P2 | 别名命名空间去重（全库唯一性审计+短别名高风险校验）| ✅ |
| HKP47-frontmatter-validation | 15 | P1 | Frontmatter 字段校验（类型/值域/必填三级检测+自动修复）| ✅ |
| HKP48-evaluation-dedup-cache | 30 | P2 | 评估结果跨实例去重缓存（内容哈希+TTL，避免重复LLM调用）| ❌ |
| HKP49-list-page-gap | 20 | P2 | 列表页成员缺口检测（已有词条未收录+悬空链接审计）| ✅ |
| HKP50-cross-project-skill-port | 20 | P2 | 跨项目技能移植（差异分析+local/覆盖文件生成）| ✅ |
| HKP51-inline-disambig-note | 20 | P2 | 行内消歧注注入（同名异人首次出现旁注"按：..."）| ✅ |
| HKP52-domain-field-backfill | 30 | P2 | 领域语义字段批量回填（cat/event_type/dynasty关键词推断）| ✅ |
| HKP53-type-system-reclassify | 50 | P2 | 类型体系扩展与批量迁移（concept→theory/system/method等）| ✅ |
| HKP54-office-table-name-audit | 40 | P3/按需 | 官职历任表人名六维度周期审计（is_valid_name完整实现）| ✅ |
| HKP55-concept-taxonomy-decompose | 60 | P3/W9 | 概念分类体系审计与分解规划（聚类分析+CSV输出，驱动HKP53）| ✅ |
| HKP56-knowledge-k-metric | 5 | P3/按需 | Wiki知识量K值快照（N×Q̄×D，跨版本成熟度比较）| ✅ |
| HKP57-year-page-dedup | 30 | P2 | 年份页三层冗余清理（born/event/reference重叠去重→聚合视图）| ✅ |
| HKP58-group-by-query-refactor | 20 | P2 | 统计页group_by query改造（静态列表→动态::: query，自动更新）| ✅ |

### AFF · 机构关联管理

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| AFF1-person-affiliation-backfill | 40 | 人物词条affiliation字段批量回填（wikilink提取+职业语境过滤）| ✅ |
| AFF2-reference-affiliation-infer | 50 | 参考文献affiliation五层推断（bibtex_school>publisher_map>person_map>timeline>desc）| ✅ |
| AFF3-affiliation-error-repair | 30 | affiliation字段四类错误修复（子串误配/CSV格式/主体混淆/期刊不该有）| ✅ |
| AFF4-org-semantic-query-inject | 35 | 机构页双向::: query注入（发表文献+曾有成员，幂等检查）| ✅ |

### CHK · 质检清单

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| CHK1-person-page-checklist | 20 | 人物词条升档后质量核查（生平年表/人物关系/本书引用PN等）| ✅ |
| CHK2-reference-page-checklist | 15 | 参考文献词条升档后8项核查（BibTeX/citation_type/affiliation/内容提要）| ✅ |

### REF · 实体反思纠错

| 文件 | WU | 说明 | 本项目 |
|------|-----|------|-------|
| REF1-chapter-entity-reflection | 50 | 按章实体标注反思（五步协议+134条规律库+质量基线30-80处/章）| ❌ |
| REF2-cross-type-entity-migration | 35 | 跨类型实体迁移（always/context/exclude三分词表+两阶段执行）| ❌ |
| REF3-entity-boundary-repair | 40 | 实体边界错误修复（主动搜索诸X/群X等已知模式，优先于启发式检测）| ❌ |
| REF4-type-internal-multround-reflection | 60 | 按类型多轮反思纠错（R2未分类驱动+R7白名单审计+L1-L5分层诊断）| ❌ |

**图例**：✅ 适用 | ⚠️ 部分适用 | ❌ 不适用
