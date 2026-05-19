# 发现与探索类基因总览

汇总所有与**发现（discover）、扫描（scan）、探索（explore）、勘探（survey）**相关的基因。

这类基因的共同特征：**输入是语料/wiki现状，输出是"应该建什么/缺什么/哪里有问题"的线索**，而不是直接修改内容。

---

## SCN 组 — 扫描发现（主力组）

SCN 组是发现探索的主要载体，覆盖从简单红链扫描到复杂跨项目分析的全谱系。

| 基因 | 简名 | 一句话定义 |
|------|------|-----------|
| [SCN1](../SCN1-discover.md) | discover | 通用词条发现：扫描红链和高频未建页实体，批量加入队列 |
| [SCN2](../SCN2-chapter-scan.md) | chapter-scan | 逐章精读：系统性发现章内遗漏的实体页面 |
| [SCN3](../SCN3-scene-scan.md) | scene-scan | 叙事场景扫描：识别关键场景（名场面/决定性时刻） |
| [SCN4](../SCN4-skill-discover.md) | skill-discover | 方法论发现：从已有页面中提炼可建词条的行为模式 |
| [SCN5](../SCN5-person-coverage-scan.md) | person-coverage-scan | 人物普查：以 PN 为单位检索句子库，发现未收录内容 |
| [SCN6](../SCN6-source-quality-gate.md) | source-quality-gate | 入队质量门：评估外部数据源可信度，过滤低质量来源 |
| [SCN7](../SCN7-wanted-pages-scan.md) | wanted-pages-scan | 红链频率扫描：统计指向不存在页面的红链，按频率排序 |
| [SCN8](../SCN8-thematic-catalog.md) | thematic-catalog | 主题语义扫描：当红链耗尽后，以语义主题驱动新一轮发现 |
| [SCN9](../SCN9-external-wiki-gap.md) | external-wiki-gap | 外部 Wiki 对比：与 Wikipedia 等外部词条对比，识别缺口 |
| [SCN10](../SCN10-category-exhaustive-discover.md) | category-exhaustive-discover | 分类穷举发现：以页面类别为轴，穷举分类下所有实体 |
| [SCN11](../SCN11-corpus-coverage-quantify.md) | corpus-coverage-quantify | 覆盖率量化：统计语料中有多少比例的可识别实体已建页 |
| [SCN12](../SCN12-volume-scan-discover.md) | volume-scan-discover | 逐卷系统扫描：从高卷号逐卷驱动补全词条 |
| [SCN13](../SCN13-theme-batch-discover.md) | theme-batch-discover | 主题域穷举：以动植物/天文/器物等语义域批量发现词条 |
| [SCN14](../SCN14-premium-quality-matrix.md) | premium-quality-matrix | 旗舰页质量矩阵：多维评分，识别已达 featured/flagship 标准的页面 |
| [QUO24](../QUO24-pn-accuracy-audit.md) | pn-accuracy-audit | PN 引文审计：核查引文 PN 标注是否真实对应语料段落 |
| [SCN16](../SCN16-cross-project-diff.md) | cross-project-diff | 跨项目差异：对兄弟 wiki 做全维度比较，发现规范漂移 |
| [SCN17](../SCN17-broken-link-domain-filter.md) | broken-link-domain-filter | 断链领域过滤：判断每个断链是否属于本 wiki 收录范围 |
| [SCN18](../SCN18-hidden-gem-discovery.md) | hidden-gem-discovery | 隐藏宝藏发现：发现文学性/哲学性深意内容，建立独立词条 |
| [SCN19](../SCN19-zero-revision-discovery.md) | zero-revision-discovery | 零修订检测：发现无 revision 历史记录的无跟踪页面 |
| [SCN20](../SCN20-chapter-scan-progress.md) | chapter-scan-progress | 扫描进度追踪：管理逐章扫描工作流，防止重复/遗漏 |
| [SCN21](../SCN21-idiom-discover.md) | idiom-discover | 成语系统发现：以外部词典为源，结合语料匹配发现成语 |
| [SCN22](../SCN22-entity-scan-pipeline.md) | entity-scan-pipeline | 多类型实体管线：对全文按实体类型分别系统扫描 |
| [SCN23](../SCN23-entity-type-survey.md) | entity-type-survey | 类型勘探摸底：新 wiki 初期，摸清语料中有哪些实体类型及分布 |
| [SCN24](../SCN24-coverage-scan.md) | coverage-scan | 语料覆盖扫描：按章节检查关键词条是否已建页 |
| [SCN25](../SCN25-scene-discover.md) | scene-discover | 名场面发现：扫描角色弧线与情节节点，发现未建词条的关键场景 |
| [SCN26](../SCN26-entity-insight-generate.md) | entity-insight-generate | 实体洞察生成：主动提出实体关联假设，检索原文和 KG 验证 |
| [SCN27](../SCN27-type-pilot-build.md) | type-pilot-build | 类型 Pilot 选页与建页：为每种类型选出最佳候选实体，建示范页，触发 EVV5 |

### SCN 子类分组

```
基础发现（红链/高频）      SCN1 SCN7 SCN17
章节/语料驱动              SCN2 SCN12 SCN20 SCN24
场景/叙事驱动              SCN3 SCN25
主题/语义驱动              SCN8 SCN13 SCN18
类型/分类驱动              SCN10 SCN22 SCN23 SCN27
覆盖率分析                 SCN5 SCN11 QUO24
质量发现                   SCN6 SCN14 SCN16 SCN19
特殊领域                   SCN4 SCN9 SCN21 SCN26
```

---

## EVV 组 — 结构反思发现

EVV 组通过**审视已有内容**来发现 wiki 结构性缺陷（schema 不一致、模板缺失、类型划分不合理）。发现的结果是进化方向，而非具体词条。

| 基因 | 简名 | 一句话定义 |
|------|------|-----------|
| [EVV1](../EVV1-page-schema-reflection.md) | page-schema-reflection | 对一批页面进行结构性反思，分析 frontmatter 字段使用模式 |
| [EVV2](../EVV2-skeleton-synthesize.md) | skeleton-synthesize | 从高质量页面提炼节结构，合成/更新类型骨架模板 |
| [EVV3](../EVV3-schema-field-evolve.md) | schema-field-evolve | 审计 frontmatter 字段演化，识别新兴字段和废弃字段 |
| [EVV4](../EVV4-taxonomy-decompose.md) | taxonomy-decompose | 对过大类型执行分类体系审计，规划拆分方案 |
| [EVV5](../EVV5-type-pilot-reflect.md) | type-pilot-reflect | 基于 SCN27 建立的 pilot 页做结构审查、质量评估、模板进化 |

---

## 其他组中的发现相关基因

### MEA 组 — 覆盖度量（发现"哪里还没覆盖"）

| 基因 | 一句话定义 |
|------|-----------|
| [MEA1](../MEA1-coverage-statistics.md) | 全库内容覆盖度统计：页面分布、质量分布、实体密度多维指标 |
| [MEA2](../MEA2-pn-coverage-mapping.md) | PN 全覆盖映射：建立 PN→页面引用表，输出未引用段落列表 |
| [MEA3](../MEA3-pn-gap-priority.md) | PN 缺口优先级：将未引用段落匹配到最可能属于的已有页面并排序 |

### CHK 组 — 覆盖验证（发现"覆盖是否完整"）

| 基因 | 一句话定义 |
|------|-----------|
| [CHK3](../CHK3-content-boundary-audit.md) | 内容边界审计：发现词条内容是否超出本 wiki 语料范围 |
| [CHK4](../CHK4-exhaustive-coverage-verify.md) | 穷举覆盖验证：枚举语料中所有该类实例，逐一核对是否建页 |

### KLG 组 — 知识缺口（发现"知识层面的缺口"）

| 基因 | 一句话定义 |
|------|-----------|
| [KLG2](../KLG2-coverage-gap-analysis.md) | 覆盖缺口分析：从知识图谱视角识别尚未覆盖的概念域 |
| [KLG7](../KLG7-content-gap-analysis.md) | 内容缺口智能分析：TF-IDF 匹配未引用段落到已有页面，输出填补建议 |

### CRR 组 — 反思中发现（发现"已有内容的系统性错误"）

| 基因 | 一句话定义 |
|------|-----------|
| [CRR1](../CRR1-chapter-entity-reflection.md) | 按章实体标注反思：检测类型误标、边界错误、遗漏实体 |
| [CRR4](../CRR4-type-internal-multround-reflection.md) | 按类型多轮反思纠错：多轮系统性发现误标并修正直至 100% 分类 |
| [CRR5](../CRR5-entity-taxonomy-audit.md) | 实体分类体系审计：发现跨类重复、错误分类、建议合并/新增 |

### QLT 组 — 质量发现（发现"质量问题"）

| 基因 | 一句话定义 |
|------|-----------|
| [QLT1](../QLT1-quality-audit.md) | 随机质量抽查：随机抽 5 页逐项检查，问题写入队列 |
| [QLT7](../QLT7-list-page-gap.md) | 列表页成员缺口：发现已有词条但未被列表页收录的遗漏项 |
| [QLT12](../QLT12-random-sample-diagnosis.md) | 随机抽样诊断：随机抽 5 页对照 8 项标准发现问题（本轮不修复） |

### HKP 组 — 健康扫描（发现"运营层面的问题"）

| 基因 | 一句话定义 |
|------|-----------|
| [HKP41](../HKP41-deferred-items-tracking.md) | 待审查清单追踪：将无法立即处理的发现写入结构化清单，后续认领 |
| [HKP62](../HKP62-housekeeping-scan.md) | 全库健康扫描：全库健康检查，发现质量问题写入队列，不修改页面 |

### FIX 组 — 扫描式发现（发现后立即修复）

| 基因 | 一句话定义 |
|------|-----------|
| [FIX5](../FIX5-audit-repair-queue.md) | 内容损失扫描：对近期操作页面批量检测字数损失，写入修复队列 |
| [FIX8](../FIX8-type-field-audit.md) | 类型字段审计：通过内容特征词发现 type 字段与实际内容不符的页面 |
| [FIX13](../FIX13-office-table-duplicate-scan.md) | 官职历任表扫描：发现历任表中的重复记录和伪标题 |
| [FIX19](../FIX19-type-evolution.md) | 类型体系演进审查：检测重复/重叠类型，建议新增类型，执行迁移 |
| [FIX20](../FIX20-systematic-fix-loop.md) | 系统性修复闭环：发现一个孤例 → 定义扩散规则 → 全库搜索所有实例 |

### 其他散布

| 基因 | 所属组 | 一句话定义 |
|------|--------|-----------|
| [RFT5](../RFT5-type-system-reclassify.md) | RFT | 类型重分类：发现类型归属错误的词条并修正 |
| [LNK14](../LNK14-union-audit.md) | LNK | REDIRECT 合并完整性审计：发现不完整合并导致的内容孤岛 |
| [LNK15](../LNK15-alias-namespace-dedup.md) | LNK | 别名命名空间去重：发现多页面共享同一别名的解析歧义 |
| [QUO8](../QUO8-citation-relevance-audit.md) | QUO | 引文相关性审查：发现与页面主题不直接相关的引文 |
| [QUO18](../QUO18-foreshadowing-track.md) | QUO | 伏笔/互见发现：跨章叙事关联发现，建立双向映射 |
| [QUO21](../QUO21-pn-sentence-alignment-check.md) | QUO | PN 句子对齐检测：发现 PN 引注正确但摘录了错误句子的系统性错误 |
| [QUO22](../QUO22-assertion-pn-density-fix.md) | QUO | 断言 PN 密度修复：发现断言句 PN 引注密度不足的页面 |
| [HKP47](../HKP47-frontmatter-validation.md) | HKP | Frontmatter 字段校验：检测缺失必填字段、类型错误、格式不一致 |
| [LNT11](../LNT11-footnote-completeness.md) | LNT | 脚注完整性验证：对比 PDF 与 Markdown，发现 PDF 转换丢失的脚注 |

---

## 使用指南

### 新 wiki 启动时的发现序列

```
SCN23（类型勘探）→ SCN1（红链发现）→ SCN7（红链排频）
→ SCN27（Pilot 选页建页）→ EVV5（结构反思）→ butler 循环
```

### butler 循环中的发现顺序

```
每轮：SCN1 → SCN2/SCN7（视队列情况）
每11轮：SCN1 + SCN24（覆盖扫描）
每29轮：EVV1-EVV4（结构反思）
按需：SCN9 SCN16（跨项目发现）
```

### 选择指南

| 场景 | 推荐基因 |
|------|---------|
| 快速补充词条 | SCN1 → SCN7 |
| 新章节/新卷 | SCN2 → SCN12 |
| 覆盖率报告 | SCN11 → SCN24 |
| 质量摸底 | SCN14 → SCN16 |
| 类型体系问题 | SCN23 → EVV4 |
| 新 wiki 建站 | SCN23 → SCN27 → EVV5 |
