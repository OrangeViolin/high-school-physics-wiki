# Wiki 生命周期基因总览

按 wiki 建设的生命周期组织所有基因，帮助快速找到当前阶段合适的基因。

---

## 第一阶段：语料准备

将原始文件变成干净、结构化、带编号的语料库，是后续所有工作的地基。

### 1.1 文本获取与转换

- **PRE17** pdf-dual-extract — 同时走 PDF 文字层和 OCR 层，对比两路差异，产出质量最优的文本
- **PRE19** epub-to-txt — 解包 epub，提取正文并规范化章节结构为纯文本
- **PRE16** image-table-transcription — 将语料中的扫描图表识别并转录为 Markdown 表格，保留行列语义

### 1.2 文本清洗与修复

- **PRE9** corpus-ocr-qa — 系统性检测语料的 OCR 错误率，输出问题位置诊断报告（不修复）
- **COR10** ocr-character-repair — 用 LLM 上下文感知检测形近字替换、漏字、多字，产出 diff 报告供人工审核后合并
- **PRE6** corpus-linebreak-repair — 合并 PDF 提取时产生的句中断行，恢复自然段落边界
- **PRE18** heading-structure-rebuild — 恢复 PDF 提取后丢失的 H1/H2/H3 标题层次结构
- **PRE12** normalize-pandoc-spans — 清理 Pandoc 转换遗留的冗余 HTML span 标签
- **PRE13** normalize-fig-blocks — 将散落的图片与说明文字统一为语义图注块
- **PRE14** normalize-table-blocks — 将各类非标准表格统一转为规范 Markdown 表格格式
- **PRE10** dialogue-visual-format — 统一长对话缩进样式和引文块格式
- **PRE15** corpus-image-qa — 检测语料中图片的完整性、分辨率与可读性

### 1.3 古籍专项校勘

*现代文献可跳过本节。*

- **COR2** multi-version-collation — 对照多个权威版本，确定异体字、通假字、疑难处的定本文字
- **COR5** orthography-convert — 繁简转换与异体字统一，建立并维护规范化字形映射表
- **COR6** punctuation-collation — AI 辅助无标点文本断句，对已标点版本进行质量反思和标点规范确定
- **COR4** phonetic-annotate — 为特殊读音字词标注拼音（含多音字消歧），使用 HTML `<ruby>` 标签嵌入
- **COR7** classical-translate — 按段落（PN）将古籍文言翻译为现代白话，保持语义准确性和可读性
- **COR3** table-collation — 年表、世家类章节的表格数据与原文一致性校对
- **COR8** annotation-symbol-lint — 确保标注符号（〖〗⟦⟧等）与标点符号和 Markdown 格式完全分离，无混用
- **COR1** text-integrity-lint — P0 质量门禁：去除所有标注符号后，验证文本是否与原始底本逐字相同
- **COR9** offline-citation-integrity — 核查语料中的引文是否真实存在于本地文件，排除幻觉引文

### 1.4 语料结构化

- **PRE8** chapter-semantic-sectioning — 按叙事和逻辑边界在章节内划分语义小节，为后续 PN 编号提供切分依据
- **PRE2** split-long-paragraph — 将超过阈值的长段落按语义边界拆分为适合 PN 编号的粒度单元
- **PRE7** chapter-pn-assign — 对全量章节页进行段落编号（PN）标注，建立全书引文坐标系
- **PRE20** build-pn-source — 整合所有章节的 PN 段落，建立统一检索接口供后续基因调用
- **PRE1** build-sentence-index — 将 PN 段落进一步拆分为句子级索引，支持精确引文检索
- **SRH1** build-fts-index — 基于句子库建立全文搜索（FTS）索引，支持 wiki 内全文语义检索

---

## 第二阶段：探索

在大规模建页之前，先摸清语料里有哪些知识、有哪些实体类型、应该优先建什么。这是 boot 流程 Phase 7 的核心，只做一次；butler 日常循环中也会周期性触发。

- **SCN23** entity-type-survey — 新 wiki 启动时的类型勘探摸底：分析语料内容，推导实体类型分布（person/concept/event 等各类型数量和典型实例），输出 type-survey.md
- **MTD3** page-schema-template — 为每个主要类型设计页面骨架：确定节结构、frontmatter 字段、引文规范和质量阈值，产出 `local/template/<type>-schema.md`
- **SCN1** discover — 扫描红链和高频未建实体，生成第一批建页候选队列
- **SCN7** wanted-pages-scan — 统计所有指向不存在页面的红链，按出现频率排序，确定优先建页顺序

---

## 第三阶段：知识抽取

从语料中提取结构化知识（实体、事件、关系），为建页和知识图谱提供原料。

### 2.1 文本结构分析

- **STC1** verse-block-detect — 识别古籍中太史公曰/赞/策论/韵文等特殊区块，标注区块类型并提取韵文标题
- **STC2** commentary-align — 将古籍注释（三家注等）与原文逐句精确对齐，建立注释↔原文映射层
- **STC3** discourse-relation — 识别句子/段落/区块之间的语义关系（因果、并列、递进、转折等），建立篇章逻辑结构
- **STC4** pos-tag — 为古籍文本进行字级词性标注，识别名词、动词、形容词等词性，辅助实体发现
- **STC6** table-semantic-analyze — 解析古籍年表/世系表的维度定义、行列关系，挖掘表格中的隐含知识
- **STC7** domain-glossary — 从古籍中提取官职/地名/人名/器物等19类专项词表，建立结构化词汇库
- **STC8** anaphora-resolve — 解析古籍中的人称代词/身份指代（美人→虞姬、上→帝王等），建立指代链
- **PRE4** temporal-anchor — 将古籍中的相对年份/叙事纪年映射为绝对公元年份，建立时间锚定层
- **PRE3** entity-count-aggregate — 对全库实体出现次数进行三层聚合统计，识别高频实体优先建页

### 2.2 实体识别与标注

- **PRE11** entity-annotation-pipeline — 实体标注五阶段流水线：文本准备→候选识别→消歧→标注→验证
- **NER1** person-disambig — 处理同名异人和异名同人（名/字/号/谥号），建立唯一实体映射
- **NER3** time-entity-disambig — 将相对年份/纪年（如"元年"）映射为绝对公元年份
- **NER4** place-classify — 为古籍地名实体分配二级分类（水域/山脉/郡/县/城邑/国都等14类）
- **NER5** official-classify — 为古籍官职实体分配二级分类（三公/九卿/军职/爵位等21类）
- **NER6** person-classify — 为古籍人物实体分配身份类分类（帝王/将相/谋臣/学者/刺客等16类）+ alias 合并
- **NER7** state-classify — 为古籍中的邦国/政权实体分配邦国类分类（11类体系）
- **NER2** render-publish — 将标注文本渲染为可视化 HTML（含实体着色/语法高亮/段落锚点），部署到 GitHub Pages
- **RHT1** idiom-annotation — 识别并标注古籍中的成语、修辞手法及文体特征

### 2.3 事件提取

- **EVT1** event-extract — 从古籍文本中识别事件，按预定 Schema 提取事件类型/时间/地点/参与者等要素
- **EVT2** table-event-process — 从年表/世系表章节中提取事件，处理表格特有的结构化事件提取挑战
- **EVT3** event-date-review — Agent 驱动的年代正确性审查，发现事件年代推断中的错误并修正
- **EVT4** verb-predicate-extract — 从古籍文本中标注动词（谓词），提取动作/行为/状态变化，为事件关系提供基础

### 2.4 关系构建

- **REL1** event-relation-discover — 识别已提取事件之间的关联（因果/先后/并置/对比等9种关系类型）
- **REL2** entity-relation-build — 构建非人物实体之间的关系（地点/制度/事物间的关联），含 SPO 三元组
- **REL3** person-relation-build — 从古籍中构建人物关系网（共现→家族推理→政治社会关系三层递进）
- **REL4** spo-triple-extract — 从古籍文本中抽取原子事实三元组（Subject-Predicate-Object），构成知识图谱事实层
- **REL5** war-event-identify — 专项识别和提取战争/战役事件，形成战争知识子图

### 2.5 逻辑推理

- **RSN1** birth-death-infer — 基于年谱信息、在位年数、亲属关系等线索推断人物生卒年区间
- **RSN2** surname-reason — 先秦人物姓/氏区分推理，"同姓"语义澄清，基于血缘和政治关系的姓氏考证
- **RSN3** contradiction-detect — 批量扫描事件和事实数据，识别违反常识/制度的反常事实和跨版本矛盾
- **RSN4** source-trace — 追溯史料来源和传播链（太史公如何得知？），评估信息可靠性
- **RSN5** fact-credibility — 运用七大推理方法（医学/法律/动机/逻辑/沉默证据等）进行历史记载可信度评估

### 2.6 机构关联

- **AFF1** person-affiliation-backfill — 批量推断人物词条的机构/政权从属字段并回填
- **AFF2** reference-affiliation-infer — 对参考文献词条用五层策略推断作者所属机构
- **AFF3** affiliation-error-repair — 识别并修复 affiliation 字段的四类系统性错误模式
- **AFF4** org-semantic-query-inject — 向机构页注入双向语义查询，使机构与成员/文献互联

---

## 第四阶段：内容建设

以知识抽取结果为原料，建立 wiki 页面并持续深化。

### 3.1 新建词条

- **NEW1** create-page — 标准建页流程：frontmatter 生成、骨架套用、内容填充
- **LNK1** stub — 快速建存根页：仅填 frontmatter 和一句话描述，占位待后续充实
- **BLK1** wiki-import — 从外部百科（Wikipedia 等）批量导入符合收录标准的词条
- **BLK5** batch-from-datasource — 以结构化数据源（CSV/JSON/数据库）为驱动批量建页
- **BLK7** ext-person-import — 批量建立语料外延引用的人物词条（非核心角色）
- **BLK8** reference-batch-create — 批量建立参考文献词条
- **BLK10** bulk-person-init — 以人名对照表为驱动批量初始化人物词条
- **NEW5** poem-batch-create — 批量建立诗词页面，统一格式和注析框架
- **NEW8** quote-page — 建立独立金句词条页（与 QUO1 补引文的区别：此为独立词条）
- **NEW9** era-page — 建立纪元/朝代页面，汇总该时期的历史事件和人物
- **NEW10** entity-ontology-build — 用迭代反思法构建实体分类本体页，含层次关系和约束
- **NEW11** person-group-overview — 建立人物群体总结页（如"秦国谋臣"）
- **NEW12** character-taxonomy — 建立人物多维度精细分类树页面
- **NEW13** fictional-tech-page — 建立虚构科技词条（科幻类 wiki 专用）
- **NEW14** category-index-build — 建立分类索引页，汇总某类别下所有成员词条
- **NEW15** dream-round-proposal — 基因自提案轮次：让基因主动提出值得新建的词条
- **NEW16** office-page-build — 建立官职历任者词条，含历任者列表和职能说明
- **NEW17** ruler-list-page — 建立政权君主列表页，含在位年份和关键事件
- **NEW18** year-page — 批量建立历史年份词条，汇总该年发生的重要事件
- **NEW19** homonym-disambig — 建立历史人物同名消歧义规程页
- **NEW20** idiom-page — 建立成语/典故词条，含语源、演变和原文引证
- **NEW21** reign-era-page — 批量建立年号词条
- **NEW22** historical-quote-page — 建立历史名句词条页（含出处考证和流传脉络）
- **NEW24** organization-page-build — 建立 AI 机构词条（ai-history wiki 专用）
- **NEW25** concept-page-build — 建立技术概念词条，标准化三类导语写法
- **NEW26** year-page-build — 建立 AI 史年份词条（ai-history wiki 专用）
- **NEW27** timeline-page-build — 建立技术领域发展时间线页
- **NEW28** country-page-build — 建立国家索引页
- **NEW30** field-batch-populate — 对一批实体词条的特定字段进行参数化批量回填
- **NEW31** science-reality-bridge — 建立科学与现实世界的桥接页（科幻 wiki 专用）
- **NEW32** social-fabric-synthesis — 综合构建社会风貌页面（经济/文化/习俗等横截面）
- **NEW33** regime-page-build — 建立政权页面（含疆域、制度、兴衰脉络）
- **NEW34** static-category-build — 建立静态分类索引页（脚本驱动自动生成）
- **NEW35** fictional-chronology-build — 建立虚构纪元年表页（科幻/文学 wiki 专用）

### 3.2 批量操作

- **BLK2** wikify-chapters — 对章节原文批量执行链接化，将实体名称转为 wikilink
- **BLK3** wikilink-pass — 增量自动链接化：对新增内容扫描并补充 wikilink
- **BLK4** semantic-wikilink-pass — 语义实体链接化：用语义理解识别非字面匹配的实体并链接
- **BLK6** external-link-migrate — 将外部超链接批量迁移为内部 wikilink
- **BLK9** book-paper-tag-classify — 批量为参考文献词条分类打标（书/论文/报告等）

### 3.3 深化丰富

- **RCH1** enrich-content — 内容增补：追加新节或扩充内容，提升深度（append-only）
- **RCH2** enrich-grade — 质量升档：诊断质量缺口并升档（禁止纯标签升级）
- **RCH3** add-explanation — 新增通俗解释节：为专业内容补充面向普通读者的解释
- **RCH4** multi-perspective — 多视角深化：补充他人视角、作者笔法分析等二阶内容
- **RCH5** thematic-synthesis — 建立跨章主题综合页：汇总分散在各章的同一主题内容
- **RCH6** reference-page-enrich — 参考文献词条标准化升档：补充摘要、引用场景和学术评价
- **RCH7** reading-guide-build — 构建进阶阅读指南体系，为读者提供分级阅读路径
- **RCH8** chapter-overview — 建设章节概览表：结构化展示章节内容要点和人物
- **RCH9** historical-evaluation-section — 为词条补充历代评价四段式节（原始评价/后世演变/现代学术/综合）
- **HKP2** enrich-stub — 内务版存根充实：从队列中取存根页批量补内容

### 3.4 引文标注

- **QUO1** add-quote — 为页面补充原文引文块（blockquote），附 PN 坐标
- **QUO2** add-pn-citations — 为断言句补充 PN 行内引注，建立断言与原文的精确映射
- **QUO3** add-section — 补充主题节：当页面缺少某主题的系统性内容时新建整节
- **QUO4** enrich-original-quote — 将总结式 PN 引注升级为完整原文引文块
- **QUO5** poem-annotate — 对诗词进行注析：字词注解、韵律分析、意象解读
- **QUO6** pn-verify — 核验 PN 引注正确性：确认 PN 编号指向的段落与断言语义一致
- **QUO7** pn-format-lint — PN 引注格式全库巡检：检测并修复格式不规范的 PN 标注
- **QUO8** citation-relevance-audit — 逐页审查引文与页面主题的相关性，删除或替换不相关引文
- **QUO9** empty-bracket-repair — 修复页面中的空括号引文（`[]` 占位符）
- **QUO10** cross-chapter-pn-verify — 跨章 PN 引文一致性核验：确认跨章引文的 PN 在各章中均正确
- **QUO11** poem-prophecy — 对诗词谶语进行标注，并追踪其在叙事中的应验场景
- **QUO12** poly-genres-annotate — 多文体韵文差异化注析：针对赋/骚/乐府等不同文体用不同策略注析
- **QUO13** gloss-citation — 传统注疏引文标注：将三家注/集解等注释规范化为引文格式
- **QUO14** textual-criticism — 引文版本来源标注：标注引文出自哪个版本/校本
- **QUO15** poet-signature — 诗人风格与人物性格映射：从诗词风格反推人物性格特征
- **QUO16** cross-volume-pn-arc — 跨卷 PN 引文弧线规划：为长篇叙事设计引文分布结构
- **QUO17** full-prose-citation — 整篇散文/诏令全文引用：将重要文献全文嵌入词条
- **QUO18** foreshadowing-track — 发现并标注伏笔/互见，建立跨章叙事关联的双向映射
- **QUO19** genre-deep-annotation — 特殊文体深度解析：针对赋/诏/策/论等文体进行结构性解析
- **QUO20** entity-citation-search — 实体引文检索：为指定实体在句子库中检索所有相关 PN 段落
- **QUO22** assertion-pn-density-fix — 扫描断言句 PN 引注密度不足的页面并批量修复
- **QUO23** inline-pn-assertion-verify — 核验行内 PN 断言的语义准确性（检查断言内容与 PN 段落是否真实对应）
- **HKP3** add-quote — 内务版补引文：从队列中取页面批量补充原文引文

### 3.5 配图

- **IMG1** fetch-image — 为词条获取配图（人物画像、场景图等）
- **IMG2** fetch-book-cover — 为参考文献词条获取书籍封面图
- **IMG2** gen-image-prompt — 为无合适实物图的词条生成 AI 绘图提示词
- **IMG3** add-war-map — 为战役词条添加战场地图
- **IMG4** design-svg — 为词条设计 SVG 信息图（时间线、关系网、结构图等）
- **IMG5** fetch-book-cover — 通过 API 批量获取书封并注入参考文献词条
- **IMG6** extract-corpus-portrait — 从书稿图片中提取人物肖像并注入对应词条
- **IMG7** batch-fetch-portrait — 批量从 Wikimedia 获取人物肖像图片
- **IMG8** batch-image-quality — 批量检测并修复插图质量问题（分辨率/格式/alt文本）
- **IMG9** historical-map — 裁切历史地图以匹配特定地区/时期
- **IMG10** find-fig-by-context — 基于图注和上下文在书稿中定位配图

---

## 第五阶段：质量保障

检查、审计、修复，确保已建内容符合质量标准。

### 4.1 格式检查

- **LNT1** paragraph-format-lint — 检查段落格式质量（空行、缩进、段落间距等多维检查）
- **LNT2** punctuation-format-lint — 检查标点格式质量（中英文标点混用、全半角等）
- **LNT3** frontmatter-integrity — 检查 frontmatter 结构完整性（必填字段、类型合规、格式规范）
- **LNT4** html-quality-lint — 检查 HTML 质量（标签合法性、嵌套正确性、语义规范）
- **LNT5** table-format-lint — 检查并修复 Markdown 表格列对齐格式
- **LNT6** lint-list-spacing — 修复列表标记与内容之间的空格问题
- **LNT7** quote-break-repair — 修复段首引号碎片（引号与引文内容被错误分割到不同段落）
- **LNT8** classical-format-lint — 古籍格式专项检查（句读符号、注释格式、引文规范）
- **LNT9** partial-wikilink-lint — 检测并修复英文单词内部被错误 wikilink 化的情况
- **LNT10** footnote-position-lint — 检查脚注位置与配对关系（脚注序号与正文锚点匹配）
- **LNT11** footnote-completeness — 对比 PDF 与 Markdown，发现 PDF 转换丢失的脚注
- **LNT12** non-latin-ocr — 核验非拉丁字符（希腊字母/西里尔字母等）的 OCR 质量
- **LNT13** annotation-symbol-cleanup — 清理残留的标注符号（〖〗等非正式符号）
- **LNT14** empty-wikilink-lint — 检测并修复空 wikilink（`[[]]` 或链接目标为空的标注）

### 4.2 质检清单

- **CHK1** person-page-checklist — 人物页完成后质量核查：逐项检查必填字段、内容完整性、引文规范
- **CHK2** reference-page-checklist — 参考文献词条质量核查：逐项检查书目信息、摘要、引用场景
- **CHK3** content-boundary-audit — 内容边界审计：发现词条内容是否超出本 wiki 语料范围
- **CHK4** exhaustive-coverage-verify — 穷举覆盖验证：枚举语料中所有该类实例，逐一核对是否建页
- **CHK5** genome-compliance — 基因组合规检查：核查基因文件本身是否符合基因编写规范
- **CHK6** wiki-page-compliance — Wiki 页面全量合规检查：对照规范层级检查页面合规性
- **CHK7** new-page-system-check — 新页面系统集成核验：确认新页面已正确注册到所有索引和列表
- **CHK8** citation-validity — 引用合法性核验：核查 PN 格式合规、引用目标存在、内容对应
- **CHK9** edit-trail-verify — 编辑足迹核验：验证近期编辑是否留下了正确的修订记录
- **CHK10** content-truthfulness-sampling — 维基内容真实性随机抽样核验：抽查内容是否与原始语料一致

### 4.3 质量审计

- **QLT1** quality-audit — 随机抽 5 页逐项质量检查，问题写入队列（不当场修复）
- **QLT4** stub-triage — 存根优先级排序：对队列中的存根按重要性/覆盖率排序，确定补充顺序
- **QLT6** size-loss-detection — 字数损失危机检测：扫描近期操作页面，发现内容异常缩减
- **QLT7** list-page-gap — 列表页成员缺口检测：发现已有词条但未被列表页收录的遗漏项
- **QLT9** editorial-quality-gate — 编辑质量治理/废话检测：识别并清除编辑中产生的废话内容
- **QLT10** quality-assessment-7d — 7 维质量评分：对页面进行覆盖度/引文密度/结构等七维评估
- **QLT11** editorial-fluff-detection — 废话三类检测：识别"过渡句废话/AI语气废话/重复废话"
- **QLT12** random-sample-diagnosis — 随机抽样诊断：随机抽 5 页对照 8 项标准发现问题（本轮不修复）

### 4.4 错误修复

- **FIX1** restore-lost-section — 恢复丢失节：当页面某节内容被意外删除时恢复
- **FIX2** restore-citation-body — 恢复空洞引文节：恢复只剩标题、内容被清空的引文节
- **FIX3** revert-expand-loss — 恢复 expand 操作导致的内容丢失（内容被摘要替换场景）
- **FIX4** fix-timeline-entry — 修复年表条目错误归属（年表中事件被错误归入他年）
- **FIX5** audit-repair-queue — 内容损失扫描：批量检测近期操作页面的字数损失，写入修复队列
- **FIX6** cot-text-repair — 检测并清除页面中残留的链式推理过程文字（CoT 泄漏）
- **FIX8** type-field-audit — 通过内容特征词发现 type 字段与实际内容不符的页面，批量修正
- **FIX9** quote-attribution-audit — 引文溯源与归因审计：核查引文是否正确归属到原始作者
- **FIX10** pn-format-repair — PN 格式错误批量修复（格式不规范、编号错位等）
- **FIX11** compound-wikilink-merge — 复合词 wikilink 合并修复（词语被拆分链接到错误词条）
- **FIX12** backfill-revision-history — 批量回填修订历史：为缺少 revision 记录的页面补录历史
- **FIX13** office-table-duplicate-scan — 官职历任表重复记录和伪标题诊断与修复
- **FIX14** bibtex-wikilink-repair — 修复 BibTeX 块内被错误 wikilink 化的字段
- **FIX15** frontmatter-wikilink-repair — 修复 frontmatter 纯文本字段中被错误 wikilink 化的内容
- **FIX16** wikilink-false-positive-purge — 批量清除自动链接化产生的误链（数字/通用词/格式符号等）
- **FIX17** citation-type-audit — 审计并修复参考文献 citation_type 字段的误分类
- **FIX18** citation-content-audit — 引文语义级精确审计：核查引文内容是否与标注的 PN 段落语义一致
- **FIX19** type-evolution — 类型体系演进式治理：检测重复/重叠类型，建议新增类型，执行迁移
- **FIX20** systematic-fix-loop — 批量系统性修复闭环：发现孤例→定义扩散规则→全库搜索→批量修复
- **FIX21** formula-qa — 公式/数学排版 QA：核查数学公式的渲染正确性和格式规范
- **FIX22** git-lost-found-extract — Git 丢失 blob 救援：从 git 对象库中找回意外丢失的页面内容
- **FIX23** bracket-removal-repair — 修复页面中错误保留的【】中文方括号
- **FIX25** section-position-repair — 古籍分节位置修复：纠正分节边界错位问题

### 4.5 引文精度审计

- **QUO21** pn-sentence-alignment-check — PN 块句子对齐检测：发现 PN 引注正确但摘录了错误句子的系统性错误
- **QUO24** pn-accuracy-audit — PN 引文准确性审计：核查引文 PN 标注是否真实对应语料段落

### 4.6 知识库质量管驭

- **KLG1** granularity-standardize — 设计 SKU 体系，统一知识单元的切分粒度、结构模板和元数据规范
- **KLG2** coverage-gap-analysis — 从知识图谱视角识别尚未覆盖的概念域，输出缺口清单
- **KLG3** token-cost-optimize — 分析 LLM 成本结构，优化提示词设计、减少冗余调用、实施缓存策略
- **KLG4** accuracy-evaluate — 设计评估指标和抽样方法，系统验证知识库中实体/事件/关系的准确性
- **KLG5** table-reflective-extract — 从年表/世系表等结构化数据中通过多轮反思迭代提取知识
- **KLG6** confidence-calibrate — 设计通用置信度评估函数，为知识库中每条事实分配可信度分数
- **KLG7** content-gap-analysis — TF-IDF 匹配未引用段落到已有页面，输出填补建议

---

## 第六阶段：发现与扫描

发现缺口、识别问题、度量现状，驱动下一轮内容建设。

### 5.1 扫描发现

- **SCN1** discover — 通用词条发现：扫描红链和高频未建页实体，批量加入建页队列
- **SCN2** chapter-scan — 逐章精读：系统性发现章内遗漏的实体页面
- **SCN3** scene-scan — 叙事场景扫描：识别关键场景（名场面/决定性时刻）
- **SCN4** skill-discover — 方法论发现：从已有页面中提炼可建词条的行为模式
- **SCN5** person-coverage-scan — 人物普查：以 PN 为单位检索句子库，发现未收录内容
- **SCN6** source-quality-gate — 入队质量门：评估外部数据源可信度，过滤低质量来源
- **SCN7** wanted-pages-scan — 红链频率扫描：统计指向不存在页面的红链，按频率排序
- **SCN8** thematic-catalog — 主题语义扫描：当红链耗尽后，以语义主题驱动新一轮发现
- **SCN9** external-wiki-gap — 外部 Wiki 对比：与 Wikipedia 等外部词条对比，识别缺口
- **SCN10** category-exhaustive-discover — 分类穷举发现：以页面类别为轴，穷举分类下所有实体
- **SCN11** corpus-coverage-quantify — 覆盖率量化：统计语料中有多少比例的可识别实体已建页
- **SCN12** volume-scan-discover — 逐卷系统扫描：从高卷号逐卷驱动补全词条
- **SCN13** theme-batch-discover — 主题域穷举：以动植物/天文/器物等语义域批量发现词条
- **SCN14** premium-quality-matrix — 旗舰页质量矩阵：多维评分，识别已达 featured/flagship 标准的页面
- **SCN16** cross-project-diff — 跨项目差异：对兄弟 wiki 做全维度比较，发现规范漂移
- **SCN17** broken-link-domain-filter — 断链领域过滤：判断每个断链是否属于本 wiki 收录范围
- **SCN18** hidden-gem-discovery — 隐藏宝藏发现：发现文学性/哲学性深意内容，建立独立词条
- **SCN19** zero-revision-discovery — 零修订检测：发现无 revision 历史记录的无跟踪页面
- **SCN20** chapter-scan-progress — 扫描进度追踪：管理逐章扫描工作流，防止重复/遗漏
- **SCN21** idiom-discover — 成语系统发现：以外部词典为源，结合语料匹配发现成语
- **SCN22** entity-scan-pipeline — 多类型实体管线：对全文按实体类型分别系统扫描
- **SCN23** entity-type-survey — 类型勘探摸底：新 wiki 初期，摸清语料中有哪些实体类型及分布
- **SCN24** coverage-scan — 语料覆盖扫描：按章节检查关键词条是否已建页
- **SCN25** scene-discover — 名场面发现：扫描角色弧线与情节节点，发现未建词条的关键场景
- **SCN26** entity-insight-generate — 实体洞察生成：主动提出实体关联假设，检索原文和 KG 验证
- **SCN27** type-pilot-build — 类型 Pilot 选页与建页：为每种类型选出最佳候选实体，建示范页，触发 EVV5
- **SCN28** wanted-discover — Wanted 页面发现：综合多信号识别最值得新建的词条

### 5.2 度量统计

- **MEA1** coverage-statistics — 全库内容覆盖度统计：页面分布、质量分布、实体密度多维指标
- **MEA2** pn-coverage-mapping — PN 全覆盖映射：建立 PN→页面引用表，输出未引用段落列表
- **MEA3** pn-gap-priority — PN 缺口优先级：将未引用段落匹配到最可能属于的已有页面并排序
- **MEA4** knowledge-k-metric — Wiki 知识量 K 值快照计算：综合指标衡量 wiki 整体知识密度
- **STC5** text-metrics — 计算古籍文本的字数、句长、词频、实体密度、篇章对比等统计指标

---

## 第七阶段：结构优化

随着内容积累，对 wiki 结构进行系统性整理、链接、重构和演化。

### 6.1 重构整理

- **RFT1** deduplicate — 发现并合并重复词条（内容重叠、一实多页等场景）
- **RFT2** restructure-sections — 章节重组：对节结构混乱的页面进行逻辑重排
- **RFT3** segment-paragraphs — 章节长段落语义切分：将长段拆分为逻辑独立的段落单元
- **RFT4** chapter-cross-link — 章节互见法增强：在章节词条中补充交叉参见指针
- **RFT5** type-system-reclassify — 类型体系扩展与批量迁移：发现类型归属错误词条并修正
- **RFT7** year-page-dedup — 年份页三层冗余清理：合并存在多层冗余的年份词条
- **QRY1** group-by-query-refactor — 统计页 group_by query 改造：优化基于查询的统计页面结构（原 RFT8）
- **RFT9** narrative-restructure — 段落/叙事逻辑深度重组：对叙事混乱的页面进行逻辑性重排
- **RFT10** dedup-wiki-pages — 页面去重合并（脚本驱动的系统性去重）

### 6.2 链接管理

- **LNK2** fix-links — 修复断链：将指向不存在页面的 wikilink 修复为正确目标
- **LNK3** add-alias — 为词条添加别名，覆盖原文中的异名表达
- **LNK4** disambig-link-fix — 消歧义驱动的断链修复：先判断实体归属，再修复链接
- **LNK5** high-freq-redirect — 为高频断链别名建 REDIRECT 重定向页
- **LNK6** corpus-volume-wikify — 语料卷页专项 Wikify：对卷目录页面进行系统性链接化
- **LNK7** book-title-wikilink — 为章节中的书名/论文名补充 wikilink 标注
- **LNK8** add-related — 补充"相关词条"节：为词条建立横向关联网络
- **LNK9** cross-link — 互链：在两个相关词条间建立双向链接
- **LNK10** add-redirect — 建重定向页：为别名/异体名建立跳转到规范词条的页面
- **LNK11** see-also — 详细参见增补：补充更丰富的参见关系（含关系描述）
- **LNK12** wikilink-integrity — 检测并修复单词内部被截断的 wikilink
- **LNK13** wikilink-bonding — Wikilink 词边界审计修复：确保 wikilink 覆盖完整词语
- **LNK14** union-audit — REDIRECT 合并完整性审计：发现不完整合并导致的内容孤岛
- **LNK15** alias-namespace-dedup — 别名命名空间去重：发现多页面共享同一别名的解析歧义
- **LNK16** cross-project-skill-port — 跨项目技能移植：将一个 wiki 的优质基因迁移到其他 wiki
- **LNK17** inline-disambig-note — 行内消歧注注入：在同名实体首次出现处注入消歧说明
- **LNK18** create-missing-redirects — 批量创建缺失的重定向页
- **LNK19** backlinks-rebuild — 重建反向链接索引（backlinks 数据库）

### 6.3 字段与标签维护

- **FLD1** update-description — 填写或更新词条的 description 字段（一句话描述）
- **FLD2** reclassify — 修正词条 type 字段：将错误分类的词条移入正确类型
- **FLD3** add-tags — 为词条补充 tags 字段，增加语义可检索性
- **FLD4** books-field — 补充出场书册字段：标注词条在哪些章节/卷中出现
- **FLD5** single-char-disambig — 单字页面消歧义改名：为歧义单字词条添加消歧义后缀
- **FLD6** character-relation-standardize — 人物关系字段标准化：统一关系类型词汇和格式
- **FLD7** domain-field-backfill — 领域语义字段批量回填：为缺失领域/分类字段的词条批量补全
- **FLD8** office-table-name-audit — 官职历任表人名审计：核查历任表中人名的规范性

### 6.4 实体审查纠错

- **CRR1** chapter-entity-reflection — 按章实体标注反思：检测类型误标、边界错误、遗漏实体
- **CRR2** cross-type-entity-migration — 跨类型实体迁移：将错误类型的词条迁移到正确类型
- **CRR3** entity-boundary-repair — 实体边界错误综合反思：修复实体切分过粗/过细的系统性问题
- **CRR4** type-internal-multround-reflection — 按类型多轮反思纠错：多轮系统性发现误标并修正直至100%分类
- **CRR5** entity-taxonomy-audit — 实体分类体系反思审计：发现跨类重复、错误分类，建议合并/新增

### 6.5 Schema 演化

- **EVV1** page-schema-reflection — 对一批页面进行结构性反思，分析 frontmatter 字段使用模式
- **EVV2** skeleton-synthesize — 从高质量页面提炼节结构，合成/更新类型骨架模板
- **EVV3** schema-field-evolve — 审计 frontmatter 字段演化，识别新兴字段和废弃字段
- **EVV4** taxonomy-decompose — 对过大类型执行分类体系审计，规划拆分方案
- **EVV5** type-pilot-reflect — 基于 SCN27 建立的 pilot 页做结构审查、质量评估、模板进化
- **EVV6** type-template-meta-reflect — 类型模板元反思：跨类型对比模板，识别共性结构和特异性

### 6.6 本体构造

- **ONT1** entity-to-class — 实体→本体升格：将已分类实体词表转化为 OWL/RDF 本体类定义
- **ONT2** bottom-up-taxonomy — Bottom-Up 概念分类树构建：从实例统计归纳分类层次，动态调整颗粒度

---

## 第八阶段：项目运维

维持 wiki 系统长期健康运行的管理性工作。

### 7.1 内务运维

- **HKP7** add-section — 为缺少必要节的词条补充节框架
- **HKP13** format-check — 基础格式修复：空行/标点/标题等常见格式问题的批量修复
- **HKP14** pn-placement-fix — 修复 PN 位置错误（PN 标注位置不在段末等）
- **HKP20** list-update — 列表页同步更新：新增词条后同步更新所有相关列表页
- **HKP22** page-format-check — 基础格式巡检：对随机页面进行格式合规性检查
- **HKP23** place-map — 为地名词条截取地图图片
- **HKP24** war-map — 为战役词条截取战场地图图片
- **HKP27** publish — 发布 Wiki：执行构建、生成静态站点、部署到线上
- **HKP31** fix-dash-density — 修复破折号滥用：将过度使用破折号替换为适当标点
- **HKP33** queue-cleanup — 队列过期条目清理：删除或归档任务队列中的过期/已完成条目
- **HKP34** high-citation-enrich — 高引用页面并发深化：优先对被引用最多的页面进行深度充实
- **HKP35** orphan-pn-merge — 孤独 PN 行合并修复：将独立成行的 PN 标注合并回段落末尾
- **HKP38** soft-delete — 页面软删除：将需要删除的页面标记为废弃而非物理删除
- **HKP39** butler-task-diversity — Butler 任务类型多样性修复：当 Butler 陷入单一任务循环时干预
- **HKP40** batch-fix-3phase — 批量质量问题三阶段修复法：诊断→分组→批量执行
- **HKP41** deferred-items-tracking — 待审查清单跨轮追踪：将无法立即处理的发现写入结构化清单
- **HKP44** multi-instance-lock — 多实例页面级锁管理：防止多个 Butler 实例并发修改同一页面
- **HKP45** stale-lock-cleanup — 孤立锁清理与补录：清理因异常退出遗留的锁文件
- **HKP47** frontmatter-validation — Frontmatter 字段校验：检测缺失必填字段、类型错误、格式不一致
- **HKP48** evaluation-dedup-cache — 评估结果去重缓存：避免对同一页面重复评估，提高 Butler 效率
- **HKP49** cleanup-orphan-files — 孤立文件清理：删除无 wiki 页面引用的孤立图片和附件
- **HKP62** housekeeping-scan — 全库健康扫描：全库健康检查，发现质量问题写入队列，不修改页面

### 7.2 项目管理

- **PRJ1** issue-track — Issue 管理：建立7类 Issue 分类体系，跟踪需求和问题
- **PRJ2** git-version-control — Git 版本管理规范：原子提交、commit message 格式、分支策略和 hook 管理
- **PRJ3** changelog-maintain — CHANGELOG 维护：编写和维护版本间的核心变更记录和里程碑
- **PRJ4** file-org-standardize — 文件组织规范：定义和维护项目目录结构和文件流转路径
- **PRJ5** skill-engineering — Skill 工程化：将工作经验提炼为标准化 SKILL 文档，管理质量和版本演化
- **PRJ6** cost-time-track — 成本与时间统计：统计 Token 消耗、工时投入，生成效率分析报告
- **PRJ7** build-dist — 构建引擎 CDN bundle：运行 dist_build.sh，验证产物完整性和版本清单
- **PRJ8** law-update — 安全更新 wiki 本地法律（LAW.md），防止章节内容被意外覆盖

### 7.3 治理与 RFC

- **ADM1** rfc-evaluate — 评审 memex GitHub issues 中待评审的 RFC，输出 accept/defer/reject 决策并留评论
- **ADM2** rfc-implement — 忠实实施已 accepted 的 RFC，完成后移交 ADM3 review
- **ADM3** rfc-review — review ADM2 实施结果，写 review 结论，关闭 issue，更新 RFC 状态
- **ADM4** commit — 定期提交 Wiki 变更：将当前所有变更按规范打包提交
- **SAF1** project-safety-settings — 新项目安全配置：设置 deny 列表、Git 安全钩子和权限边界

### 7.4 方法论沉淀

- **MTD1** create-skill — 创建方法论页：将操作经验标准化为可复用的 SKILL 文档
- **MTD3** page-schema-template — 页面细分类型图式反思与模板积累：整理和更新各类型的页面模板
- **MTD4** practice-distill — 实践知识持续沉淀：将 butler 运行中的经验积累为规则和最佳实践
- **RUL1** annotation-error-to-rule — 标注错误→规则反向积累：将发现的标注错误反向提炼为预防规则

### 7.6 应用层

- **APP1** syntax-highlight-render — 语法高亮渲染：将标注文本渲染为可视化 HTML，支持实体配色和段落锚点
- **APP2** kb-gamify — 知识库游戏化：将知识库内容转化为游戏元素（知识→技能卡、事件→剧情）
- **APP3** personalized-reader — 个性化阅读配置：为读者提供可定制的阅读体验（繁简/拼音/段落编号开关）
- **APP4** semantic-explorer — 语义搜索探索：基于知识图谱构建语义搜索引擎，支持自然语言查询和关系探索
- **APP5** homepage-featured-curation — 首页精选卡片管理：策展和更新 wiki 首页的精选内容
