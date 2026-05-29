# Butler 分阶段建站策略

> 记录时间：2026-05-19
> 第一节为用户原始想法种子，第二节为各 Wiki 实际发展史数据，第三节为基于数据的策略推荐。

## 核心思路

Butler 也需要和 BIRTH 一样分阶段，每个阶段有若干轮次。

## 策略选项（待评估）

- 先一章一章扫描
- 先一类一类扫描（按实体类型）
- 每类建立后再 enrich
- 过一段时间后发现遗漏实体再补充
- 每个阶段都有发现错误、纠正错误

## 建设顺序原则（初步）

1. 先从基础实体开始（人物、地点、事件等）
2. 然后构造各种过程性知识
3. 再构造洞察类知识
4. 最后构造列表类页面

## 待解问题

- 各阶段的退出条件是什么？
- 不同类型知识之间的依赖关系如何处理？
- 如何判断"发现遗漏实体"的时机？

---

## 各 Wiki 实际发展策略记录

> 数据来源：git log + butler 日志 + 反思文件。只记录实际发生的事，不做评价。

### shiji-kb（史记）— 引入最早，规模最大

**引入**：2026-04-22，当前约 12,093 轮，20,833 页

**初期策略**：脚本优先。第一批脚本包含 bootstrap.sh + discover_kg.py + discover_sku.py，从已有 KG/ontology 存量资产中发现候选，批量创建人物 stub。定位是"厨师"——摆盘拼盘，不生产新知识。

**演化阶段**：
- R1-R500：人物 stub 批量建立，候选来自 KG
- R500-R2000：W5 反思驱动自改，引入 memory/ 经验规则库。新增 W11（概念分类审查 mod 13）、W13（全文覆盖增量扫描 mod 11）、W14（洞察发现与关联假设）
- R2000-R5000：多实例并发（Phase 11），引入锁机制与 WU 上限
- R5000+：持续维护，fix-citation、H13 发现缺页、H1 去重合并；K 值从 260K 升至 837K，links 命中率从 78% 升至 98.5%

**主要问题**：
1. 实体标注边界错误（修饰词/量词/动词混淆），多轮反思 + 批量脚本修复，第一轮修 75 处
2. 引用格式不统一，引入 H11/H19 专项任务
3. 大规模后维护成本高，需专项周期任务覆盖

---

### three-body（三体）— 语料型，质量占比最高

**引入**：2026-04-27，当前约 935 轮，1,350 页，featured 占 59%

**初期策略**：语料型，从三部曲原文检索段落。工具链：corpus_search.py + discover_by_broken_link.py + record_action.py。每 17 轮发布。P1/P2/P3 三队列，初始候选充足。

**演化阶段**：
- R1-R100：核心词条建设（主角 + 黑暗森林/费米悖论等核心概念）
- R100-R200：多实例架构（Phase 11），引入 lock_manager 和 WU 1000 上限
- R200-R600：enrich-quality 大批扩写 + serendipity 发现新建 40 页
- R600+：周期维护（D1 discover + H10 扫描每 mod 29 轮强制）

**主要问题**：
1. Dream 机制复杂性：队列空时发布与反思的顺序问题，R205-R216 专门设计 dream_round 概念
2. discover_by_broken_link 纯 wikilink 候选耗尽，引入 empty_fallback 机制
3. butler 发布触发 recent 自动更新的同步问题

---

### honglou（红楼梦）— 脚本完备，事故驱动规范化

**引入**：2026-04-28，当前约 2,538 轮，3,897 页，featured 占 65%

**初期策略**：脚本优先，首次提交就含 9 个可执行脚本（锁管理器/队列等）。五实例架构（命名为书中角色：空空道人/悼红轩主/补天石/警幻仙姑/茫茫大士），三队列（P1/P2/P3 + 内务队列）。目标：120 回语料→词条（人物/概念/器物/故事）。

**演化阶段**：
- R1-R100：stub 模板从 59 行压缩到 20 行（W5 反思自改）
- R100-R500：enrich-quality 大批量阶段，建立 H1-H20 内务体系（28 类微任务）
- R1500+：全库 wikilink-pass（5,158 条修复），enrich-dash-fix 批量处理

**主要问题**：
1. **2026-04-28 重写事故**：W2 enrich 操作直接 rewrite 整页，删除"初次出场""性格"等独立章节。根因：W0 规定"只追加"但 W2 未显式约束，60 行 diff 检查无法阻止内容替换。修复：程序化验证（旧节必须在新版存在）
2. 多字词消歧（同一人物多页）→ H1 deduplicate 专项队列
3. 超长段落拆分（多说话人/纯叙事长段）→ 收敛于 90 行拆分规则

---

### ai-history（AI 简史）— 最晚启动，文档优先

**引入**：2026-05-08，当前约 239 轮，2,019 页

**初期策略**：文档优先。首次提交直接是 W0-W1 skill 定义文档，无脚本，scripts/ 目录在后续 commit 才补齐。PN 引注系统先于脚本建立。

**演化阶段**：
- R1-R50：文档完善期（W0-W6 skill 补齐，PN 系统，质量标准定义）
- R50+：逐步加入源系统（源 C 用户建议 → R239 新增源 G 前端 want 按钮）
- R239：引入入队前 SCN6 质量门（过滤通用词/过短词）

**主要问题**：
1. PN 引注精度：corpus 段落命中和 PN 换算精度不准
2. discover_by_broken_link 纯 wikilink 候选污染（通用词进队列），R239 引入 SCN6 质量门过滤

---

### tongjian（资治通鉴）— 规模最大、运行最久，已走完完整生命周期

**引入**：2026-05-06，当前约 32,186 轮，~17,422 页，294 卷已冻结

**初期策略**：混合型。R1 即建立 P1/P2/P3 三队列 + D1 发现并行。按历史时代递进（秦→汉→三国→唐→五代十国）。先建关键人物（P1），再扩展到事件/地点/官职/制度等 27+ 类别。

**五实例命名**：司马光/刘攽/刘恕/范祖禹/胡三省（取自通鉴编纂者和注疏者），角色化分工：司马光 create、刘攽 enrich、范祖禹 housekeeping、刘恕 discover。

**演化四阶段**：
- R1-R200：高速创建期（约 3-5 页/轮）。P1 完成（R3）→ P2 持续推进 → D1 不断发现新候选
- R200-R3000：三实例并发，引入 H20-H24 周期任务（wikilink-pass/person-table-scan/fix-emdash/合并词条）
- R3000-R10455：候选枯竭，从 create-page 全面转向 enrich-quality，basic→standard 质量提升
- R10455-R32186：纯维护/收敛期，大量 idle 轮，周期任务达终端（H21 零错误、H22 零修改、H20 零链接）

**当前轮次分布**：housekeeping 占 75.8%（24,393 轮），create-page 仅 7.9%

**主要问题**：
1. 候选枯竭（R8000+）：create-page 候选归零，被迫全面转 enrich-quality
2. PN 二复（R9300+）：inline PN 与 blockquote 重复计数，长期清理工作
3. dynasty 字段缺失 21-24%，至今未批量解决
4. 多实例并发导致 stale 锁频现，需加强锁 release 健壮性

---

### aima（人工智能现代方法）— 仅 RFC，未启动

**状态**：通过 RFC-0044/0045/0046 规范化设计，butler.json 已准备，等 Phase 9 启动。双语料（中/英），WIKI_LANG=en，是规划最完整但尚未实践的一个。

---

## 跨 Wiki 对比一览

| Wiki | 引入时间 | 当前轮数 | 页面总数 | 当前状态 |
|------|---------|---------|---------|---------|
| tongjian | 2026-05-06 | ~32,186 | ~17,422 | 纯维护，候选枯竭 |
| shiji-kb | 2026-04-22 | ~12,093 | 20,833 | 持续维护 |
| honglou | 2026-04-28 | ~2,538 | 3,897 | 质量提升期 |
| three-body | 2026-04-27 | ~935 | 1,350 | 周期维护期 |
| ai-history | 2026-05-08 | ~239 | 2,019 | 早期建设期 |
| aima | — | 0 | 0 | RFC 规划，未启动 |

## 各 Wiki 共同遇到的问题

| 问题类型 | 表现 |
|---------|------|
| 候选质量/枯竭 | 通用词/过短词污染，或候选池耗尽 |
| Append-only 约束执行 | W2 原子行动的"只追加"约束难以程序化保证 |
| 队列空处理 | 都需要 empty_fallback/dream 机制 |
| 发布同步 | butler 产出与 recent/history 更新的同步 |
| 多实例锁管理 | stale 锁，并发竞争 |

---

## 推荐策略：螺旋生长模型

### 核心原则

**不要先铺广度再补深度。** tongjian 的教训：R8000 候选枯竭后，61.5% 的页面仍是 none 质量，housekeeping 占了 75% 的轮次，陷入长期维护债务。three-body 质量最好（featured 59%），恰恰是因为每轮 create/enrich 比例相对均衡。

**螺旋**：每扩展一批广度，立即提质一批，不让 stub 积压。

---

### 分阶段设计

**Phase 1：种子层（约 R1-R50）**

目标：建 10-20 个核心词条到 standard 质量，同时确立模板和纠错基础。

- 手选最重要的代表性实体，覆盖所有主要类型各 2-3 个
- 每个词条都跑完整写作流程，暴露模板问题
- 做第一次 W5 反思：从这 10-20 个词条中提取错误模式 → 写成纠错 gene
- **退出条件**：所有主类型有 template，第一批 gene 已归档

**Phase 2：广度扩张（约 R51-R500）**

目标：按类型批量建 stub，但每类完成后立即 mini-reflect。

- 按类型分批（先人物，再事件，再概念，再地点），不混合
- 入队前执行 SCN6 质量门（过滤通用词/过短词）
- 每完成一个类型：扫描该类全部页面，找批量错误模式 → 生成纠错 gene → 立即批量修复
- create:enrich 比例约 2:1，不让 stub 堆积
- **退出条件**：主要类型全部覆盖，stub 比例 < 20%

**Phase 3：深度提升（约 R501-R2000）**

目标：basic → standard → featured 批量提升，同时发现遗漏实体。

- 每 mod 29 轮强制 W5 反思，专项扫描：破折号滥用、AI 链式表达、无 PN 断言、截断 wikilink 等
- 每次 W5 反思发现的批量问题 → 写成新 gene，立即执行，不拖延
- 同步运行 H13 gap scan（发现遗漏实体），补入队列
- 同步建 list 类页面（此时实体已足够多，list 才有意义）
- **退出条件**：featured 比例 > 50%，stub 清零

**Phase 4：洞察层（R2000+）**

目标：过程性知识、洞察类、query-based page。

- 此时实体密度和质量足够，才开始建关系网络页面
- query-based page（如"所有参与赤壁之战的人物"）基于已有实体自动生成
- 洞察类页面（如"曹操的用人策略演变"）依赖 Phase 3 的 featured 词条作为引用基础
- W5 反思在此阶段转向：从"发现错误"转向"发现知识缺口"

---

### 纠错 gene 的演化机制

各 wiki 都在事后被动修复，建议变成主动机制：

```
发现批量错误
  → 立即停下，不继续新建
  → 写 gene（what / when / how to detect / how to fix）
  → 批量修复存量
  → gene 归档到 ref/spec/
  → 下轮 W4 评估加入该 gene 的检查
```

具体实例：
- 破折号滥用 → 每新建一页都过 dash-check，不等到 H22 批量扫
- 引文方式错误 → W4 评估即拦截，不入库
- AI 链式表达（"此外……不仅……还……"）→ 作为 W4 质量门，不等 W5 才发现

**gene 不只是规则，要包含检测脚本。** honglou 的教训：写在文档里的规范执行率远低于程序化验证。

---

### 广度与深度的优先级

| 阶段 | 广度:深度 | 理由 |
|------|----------|------|
| Phase 1 | 0:10 | 先建质量基准，不铺面 |
| Phase 2 | 7:3 | 需要覆盖率，但每类完成即提质 |
| Phase 3 | 2:8 | 质量提升为主，gap scan 补漏 |
| Phase 4 | 0:10 | 不建新实体，只建洞察/list |

**关键判断点**：当某轮 discover_by_broken_link 发现的新候选 < 5 个时，立即转入 Phase 3，不要强行维持广度。tongjian 在 R8000 才转，太晚。

---

### Wikify 与断链补全的时机

Wikify（plain text → `[[wikilink]]`）有鸡生蛋问题：太早做，大量链接指向不存在的页面；太晚做，页面互相孤立。honglou H20 wikilink-pass 一次修 5,158 条，shiji-kb links 命中率从 78% 升至 98.5%，都说明积压太久才做的代价。

**断链补全不是维护任务，是发现机制**：wikify 产生的断链揭示了"应该存在但还没建的页面"，直接作为 gap 候选入队，不需要额外的 H13 专项。

| 操作 | 时机 | 理由 |
|------|------|------|
| 首次 wikify | Phase 2 每类批次建完后 | 该类实体已存在，命中率高 |
| 全库 wikify-pass | Phase 3 开始时 | 实体密度够了，命中率 > 80% |
| 断链扫描 | 紧接每次 wikify 之后 | 断链即为 gap 候选，直接入队 |
| 周期 wikify | Phase 3+ 每 mod 17 轮 | 新建页面产生新的可链接对象 |
| Phase 4 | 不再专项 wikify | 洞察/list 写作时 wikilink 即时完成 |

---

### 多次 Enrich 后的逻辑整理（restructure）

append-only 策略的天然矛盾：多次追加之后，页面结构会劣化——重复段落、孤立段落、节顺序与模板不符。需要一个独立的 **restructure** 动作，明确区别于 enrich。

**触发条件（满足任意一条）：**
- 同一页面 enrich 次数 ≥ 3 次
- 字数超过阈值（如 2000 字）但质量仍停在 standard
- W5 扫描检测到重复段落、孤立段落、节标题与模板不符
- 相邻两节内容高度重叠

**restructure 做什么：**
1. 合并重复内容（多次 enrich 追加的同义段）
2. 按模板重排节的顺序
3. 消除冗余句（同一事实在不同节出现多次）
4. 散落在正文中的事实归入对应节

**安全约束（honglou 重写事故的教训）：**
- 所有旧节标题必须在新版中有对应位置（不得删节，只能合并）
- 字数检查：新版不得少于旧版的 90%
- 超过 100 行的 restructure 触发人工确认，不自动提交
- restructure 前强制 git snapshot，失败可回滚

**时机：Phase 3 才做，Phase 2 不做。** Phase 2 内容还在增长，结构未稳定，restructure 会被后续 enrich 再次打乱。Phase 3 enrich 趋于收敛，restructure 的结果才稳定。

restructure 完成后重新过一遍 W4 质量评估，合并后可能出现 PN 引注重复计数或 wikilink 断开。

---

### Gene 库的阶段映射

gene 库现有 326 个基因、34 个前缀家族，已按功能分为 7 组（A 内容建设 / B 引文语料 / C 知识抽取 / D 质量提升 / E 链接导航 / F 元数据度量 / G 系统工程）。但 butler 需要按**时间轴**而非功能来调度 gene，以下是各阶段的核心 gene 集合。

**Phase 1 · 种子层（R1-R50）**

| 任务 | 主要 gene |
|------|----------|
| 确立类型模板 | EVV1-6（schema反思/骨架合成/字段演化）、MTD3（page-schema-template）、SCN27（type-pilot-build） |
| 建种子词条 | NEW1（create-page）、RCH2（enrich-quality） |
| 建质量标准 | CHK1-8（质检清单）、SCN6（source质量门） |
| 首批纠错gene | RUL1（错误→规则反向积累）、MTD4（practice-distill） |

**Phase 2 · 广度扩张（R51-R500）**

| 任务 | 主要 gene |
|------|----------|
| 扫描发现候选 | SCN1/2/5/7/10/12/22/24（各类扫描）、SCN6（入队质量门） |
| 批量建页 | BLK1-10（批量操作）、NEW1/10/11/14/16-28（各类型页面） |
| 字段维护 | FLD1-8（type/tags/description等）、NER1-7（实体消歧） |
| 每类完成后纠错 | LNT1-13（格式lint）、CRR1-5（实体审查纠错）、RUL1（错误→规则） |
| stub 提质 | QLT4（stub-triage）、HKP2（enrich-stub） |

**Phase 3 · 深度提升（R501-R2000）**

| 任务 | 主要 gene |
|------|----------|
| 批量提质 | RCH1-9（enrich 系列）、QLT1/9/10/11/12（质量审计） |
| 引文补全 | QUO1-22（引文标注/PN引注）、CHK8（citation validity） |
| Wikify + 断链 | LNK3/6/12/13/19（wikilink系列）、SCN7（wanted-pages）、LNK18（create-missing-redirects） |
| 页面重组 | RFT2（restructure-sections）、RFT3（segment-paragraphs）、RFT1（deduplicate） |
| 错误批量修复 | FIX1-25（错误修复）、HKP31（fix-dash-density）、QLT11（fluff检测） |
| 知识抽取 | EVT1-4（事件）、REL1-5（关系）、RSN1-5（推理） |
| 发现遗漏 | SCN9（external-wiki-gap）、SCN18（hidden-gem）、KLG2/7（coverage-gap） |
| 度量 | MEA1-4（覆盖度/PN缺口/K值） |

**Phase 4 · 洞察层（R2000+）**

| 任务 | 主要 gene |
|------|----------|
| 洞察类页面 | RCH4（multi-perspective）、RCH5（thematic-synthesis）、NEW31（science-reality-bridge）、NEW32（social-fabric-synthesis） |
| List / query-based | NEW17/27/34（list/timeline/category）、QLT7（list-page-gap）、QRY1（group-by-query-refactor） |
| 关系网络 | REL1-5、ONT1-2（本体构造） |
| 应用层 | APP1-5（搜索/游戏化/语义探索） |

**内务（所有阶段持续）**

HKP2/7/13/14/20/22/27/31/33/38/39/40/44/45/47/48/49/62、PRJ1-8（项目管理）

---

### 每轮质量门（Round Gate）

每轮执行完毕、写入 commit 之前，必须通过以下检查。任一条件触发，当轮阻塞，**先纠正，再开启下一轮**。不得带着已知问题滚动到下一轮。

#### G1 · 页面内容完整性（对本轮所有修改页执行）

| 条件 | 检测方式 | 阻塞级别 | 处理 |
|------|---------|---------|------|
| 字数缩减 ≥ 20% | `QLT6-size-loss-detection` | **Critical** 立即回滚 | `git checkout` 恢复，重新执行 |
| 关键节丢失（原文引文/引文等） | `QLT6` 关键节白名单 | **Critical** 立即回滚 | 同上 |
| 字数缩减 10%–20% | `QLT6` Warning 级 | Warning，人工确认 | 确认合理则放行，否则回滚 |

#### G2 · 页面格式合规（对本轮新建/修改页执行）

| 条件 | 检测方式 | 处理 gene |
|------|---------|----------|
| PN 引注格式错误（括号类型/多PN合并/表格裸写） | `CHK6-N1` / `QUO7-pn-format-lint` | `FIX10-pn-format-repair` |
| frontmatter 字段缺失（id/type/label/description） | `CHK6-N3` / `LNT3-frontmatter-integrity` | `FLD1-update-description` 补全 |
| wikilink 截断或格式错误 | `CHK6-N2` / `LNT9-partial-wikilink-lint` | `FIX11/15-wikilink-repair` |
| label 不唯一（与已有页面冲突） | `CHK6-N4` | `FLD5-single-char-disambig` / `NEW19-homonym-disambig` |
| 段落超长（单段 > 200 字无换行） | `LNT1-paragraph-format-lint` | `PRE2-split-long-paragraph` |
| 破折号密度超标 | `LNT2-punctuation-format-lint` | `HKP31-fix-dash-density` |

#### G3 · 页面写作质量（对本轮新建/修改页执行）

| 条件 | 检测方式 | 处理 gene |
|------|---------|----------|
| 无 PN 断言（叙述段无原文支撑） | `CHK6-C4` / `QUO22-assertion-pn-density-fix` | 补引文或删除无依据叙述 |
| 废话：复读（引文已有，叙述重说） | `QLT11-T1` 引文覆盖测试 | 删叙述，留引文 |
| 废话：主观评价语（最X之一/深刻地） | `QLT11-T2` 溯源测试 | 加PN或删除 |
| 废话：阐释性提升（体现了/揭示了） | `QLT11-T3` 换名测试 | 改写为词条专有事实 |
| AI 链式表达（此外…不仅…还…） | `CHK6-C3` | `FIX6-cot-text-repair` 改写 |

#### G4 · 记录完整性（每轮必查）

| 条件 | 说明 | 处理 |
|------|------|------|
| recent.jsonl 未更新 | 本轮新建/修改页未写入 recent | 补写 recent 条目，含时间戳和摘要 |
| history 记录缺失 | 新建页面无首次修订记录 | `FIX12-backfill-revision-history` 补填 |
| butler 账本未记账 | actions.md 本轮行动未入账 | 补写行动流水（动作类型/WU/slug） |
| 队列未更新 | 本轮消费的任务未从队列移除 | 清理队列条目 |

#### G5 · 系统集成（新建页面首次，或批量建页每5页抽查1页）

对应 `CHK7-new-page-system-check` 的 S1–S7：

| 检查项 | 条件 |
|-------|------|
| S1 页面渲染 | 能正常加载，无空白/崩溃 |
| S2 PN 引注插件 | PN 括号被插件识别渲染 |
| S3 Infobox | 字段无 undefined/null，无空行 |
| S4 Wikilink | `[[...]]` 渲染为可点击链接，已有目标无 404 |
| S5 History 入口 | 页面有 History 入口且本次修订可见 |
| S6 Recent 收录 | `Special:Recent` 中本页可见 |
| S7 交叉验证 | Recent 与 History 时间戳一致 |

任一 S 项失败 → 阻塞，修复后重跑失败项再放行。

---

**执行顺序**：G1（内容完整性）→ G2（格式）→ G3（写作质量）→ G4（记录）→ G5（系统集成，按频率）。G1 失败直接回滚，不继续后续检查。

---

### 纠错 Gene 演化流水线

现有 gene 库已有完整的纠错链路，关键是把它串成主动流水线而非被动响应：

```
QLT11/12（发现废话/抽查）
LNT1-13（格式检查）      → FIX1-25（批量修复）→ RUL1（错误→规则）→ CHK7（新页检查门）
CHK6（合规扫描）
```

具体映射：
- 破折号滥用 → `HKP31-fix-dash-density` 修复 + `LNT2-punctuation-format-lint` 作为 W4 门控
- AI链式表达/废话 → `QLT11-editorial-fluff-detection` 发现 + `FIX6-cot-text-repair` 修复
- 引文格式错误 → `CHK8-citation-validity` 拦截 + `FIX17/18-citation-audit` 修复
- wikilink断裂 → `LNT9-partial-wikilink-lint` 发现 + `FIX11/14/15-wikilink-repair` 修复
- 实体边界错误 → `CRR3-entity-boundary-repair` + `RUL1` 积累为规则

每类错误走完修复流程后，用 `RUL1` 将错误模式写成规则，归档到 `ref/spec/`，下轮 W4 评估加入检查。这是现有 gene 库已经支持但各 wiki 都没有系统化执行的环节。

---

### 一句话总结

螺旋推进，错误即时成 gene，类型完成后立即提质，wikify 绑定断链发现，restructure 在 Phase 3 收敛后做，list 和洞察等实体密度够了再建。不要让 stub 积压成维护债务，不要等 W5 才发现批量问题。
