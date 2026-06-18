# Wiki Curation 经验总结报告 · investor

> 基于 2026-05-19 → 2026-05-27 baojie 与 Claude 在 **investor wiki**（本杰明·格雷厄姆《聪明的投资者》第 4 版中文版，巴菲特作序）上的对话日志整理。
> 数据来源：`~/.claude/projects/-home-baojie-work-knowledge-investor/` 下 **36 个 jsonl session**（合计 63,386 行，规模与 aima 相当；主线 session 为 `e86ac161`（36,191 行）、`710e9280`、`9baf72d4`、`63675739`、`4f4cfd45`、`5eb3dd19`、`89c226c7`、`cbc961b4`）；项目 `local/memory/` 5 篇 feedback（autonomous_mode、wiki_page_registration、grow_exitgate、wiki_tags_chinese、butler_foreground_execution）+ MEMORY.md；`ref/rfc/` **35 个 RFC**（0001–0035）；`ref/chapter-order.md`（22 章映射：P01–P05 + 001–020 + 021/022）；`CLAUDE.md`/`LAW.md`/`BIRTH.md`/`GROW.md`；git log 623 commit（5-19 → 5-27），R475 → R508 走完 Phase 5；附 `/home/baojie/work/knowledge/memex/ref/summary/significance-investor.md`（significance 排序背景，本报告引用而不重复）。
>
> 与 honglou / tongjian / ai-history / aima / lingao / buffett-munger / hitchhiker / liangjing 八篇姐妹报告对照阅读。**investor 在九本里是第一本"严格结构化投资教材 + 简中单一译本 + 1972 年数据时代背景 + 656 个 concept 桶饱和"** ——核心 curation 痛点不是体量，也不是真实/虚构边界，而是「**教材本体里 concept 抽屉的指数稀释 + 页面注册铁律（pages.json + record_revision.py 双步收尾）+ GROW G1→G5 exit gate 形式化 + autonomous 自动模式的边界 + tags 必须中文的 i18n 一致性 + 1972 年市盈率/股价的时代锚定**」六者交叉。本报告聚焦 curator 视角下的"质量嗅觉/纠正"层，意义评分体系（backlinks^1.5 + corpus×0.3 + pn×2 + quality_bonus）请参见 significance-investor.md。

---

## 0. 项目背景

### 0.1 这是什么书

**本杰明·格雷厄姆《聪明的投资者》第 4 版**（中文版，1972 年原书 + 2003 年 Jason Zweig 评注，简中译本）——价值投资祖师爷的教科书。与 buffett/munger 的"语录 + 股东信 + 股东会问答" 性质完全不同：

| 维度 | buffett | munger | **investor** |
|---|---|---|---|
| 文体 | 信件/问答合集 | 股东会问答合集 | **结构化教材** |
| 来源数 | 183 文件 / 4 卷 | 1 epub 25 章 | **1 epub 22 章 + 5 前置** |
| 跨度 | 1957–2024 (67 年) | 1987–2022 (25 年) | **1949 初版 + 1972 第 4 版定本** |
| 译本 | 多译本（RanRan/ChengMing/OST + BNC 群译）| 单本 | **单本简中** |
| 核心知识形态 | 投资人言论 | 投资人言论 | **概念体系 + 规则 + 案例 + 数据表** |

——investor 是九本里**最纯粹的"结构化教材"**：每章按防御型/积极型二分法组织，给出明确的数值规则（市盈率 ≤ 15、市净率 ≤ 1.5、负债 ≤ 净流动资产二分之一等），并附 1971 年的真实公司财务数据作为案例。

- **端口 7200**：72 法则（资本翻倍年数 ≈ 72 ÷ 年化利率），是投资类 wiki 的"内行"端口选法（buffett 用 1965 巴菲特接 BH 当年，munger 用 1924 芒格出生年）
- **chapter-order.md** 22 章：**P01–P05 前置**（目录、译者序、第 4 版序-巴菲特、生平简介、导言）+ **001–020 正文**（防御型 / 积极型 / 数据/价值/通胀/估值/分析）+ **021/022 后置**（后记、附录含「格雷厄姆-多德式的超级投资者」-巴菲特名作）
- **PN 格式**：最简两段 `NNN-PPP`（与 munger、liangjing 同）——但前置页用 `P01–P05` 字符前缀（与 hitchhiker `A01/Z01/P01` 同思路），下游正则必须兼容

### 0.2 本报告覆盖的 GROW 阶段

对话集中在 2026-05-19 → 2026-05-27（9 天）：
- **Phase 0–6**（BIRTH/EGG）：05-19 → 05-21 完成；端口选定、LAW.md 起草、PRE6/COR10 校对、PN 索引建立
- **Phase 7–9**（BIRTH 后段 + Pilot）：05-21 → 05-22 完成；pilot 25 页含 type=skill 首次落地（继 buffett/munger 后第三个引入 skill）
- **Phase 2.1**（GROW 广度扩张）：05-22 → 05-24 状态机两轮重跑（R0 → R51）
- **Phase 3**（标准化批量）：05-25 → 05-26 一直推到 R~300，butler 后台执行被严厉点名（autonomous mode 的边界）
- **Phase 4/5**（质检 + 精品冲刺）：05-26 → 05-27 R475 → R508，featured 进度 0/15 → 610，basic 0/790

终值（截至 R508，Phase 5 退出）：**792 词条 / 610 featured / 0 basic / 0 stub**，进入 Phase 6 维护。

### 0.3 35 个 RFC 的密度

35 个 RFC 在 9 天内推出——平均 3.9 个/天，与 aima 一周 80 个、buffett 一周 10 个、munger 4 天 8 个属同一密度量级。其中：
- **memex BIRTH spec** 反向推动：0001（FTS index 重复路径）、0009（终稿命名）、0024（plugins 默认全启用）、0028（publish.sh 标准化）
- **memex GROW spec** 反向推动：0020（grow skill 禁用 Write/Edit）、0021（type 标签映射）、0027（Phase 2.1 状态机两 bug）、0029（phase 同步强制）、0031（CHK14 零 PN 检测）
- **memex gene 反向推动**：0007（COR10 日志 RFC）、0008（COR10 源文忠实性）、0010（COR10 系统化枚举豁免）、0032（gene 查找表）、0033（QUO23 实践）、0035（SKL gene skill 页生成）
- **本 wiki 实施细节**：0011/0012（PRE6 表格/分段）、0013/0014（首页 book card chip）、0016/0017/0022（add_page bucket）、0018（wikify 跳过标题）、0019（gitignore 修正）、0023（CDN 事故）、0025/0026（footer/CSS）

---

## 1. 常见质量问题分类——investor 的 curator 嗅觉

每一项给出：典型症状 → baojie 如何看出来（带原文+时间戳+sessionId）→ 根因 → 修复 → 可否机器化。

### 1.1 页面注册铁律：pages.json + record_revision.py 双步收尾（investor 显式立法）

**这是 investor 留给 memex 体系最重要的一条 user-level memory**，对应 `feedback_wiki_page_registration.md` 与 CLAUDE.md 顶部红框警告。

**症状**：Claude 用 `add_page.py` 建好页面、内容也写对了、git 也 commit 了——**但用户在 wiki UI 的 recent 区和搜索框里看不到**。原因：(1) `docs/wiki/pages.json` / `pages.lite.json` 未重建，前端无法索引；(2) `record_revision.py` 未跑，`recent.lite.jsonl` 不出条。

**baojie 嗅探**（连击多次，最终把规则写进 user memory）：

> [2026-05-21T20:26:16 23db960c]"1 commit应该是自动的 2 你所有的编辑都没有留下wiki revision, 这违反了exit gate的基本原则"
> [2026-05-21T20:35:44 23db960c]"这个rfc错了，应该是edit和add都必须走脚本，不允许用edit工具"
> [2026-05-21T20:37:32 710e9280]"在recent里看不到"

注意三句话的递进——
1. 第一次（20:26）：抓住共性"所有的编辑都没有留下 revision"
2. 第二次（20:35）：把方向定死——"add 和 edit 都必须走脚本"，**直接堵死 Write/Edit 工具的旁路**
3. 第三次（20:37）：拿"recent 看不到" 这条用户可见的症状再次确认

这一组对话直接催生 **RFC-investor-0020**（grow skill 禁用 Write/Edit）。RFC 原文给出根因：

> "4 个新建页面（1929年大崩盘、1970年大跌、道琼斯工业平均指数、标准普尔500指数）均通过 Write 工具直接写入，绕过了脚本内置的所有安全检查，造成：修订历史全部缺失（违反 EXIT-GATE G4）、edit_page.py 的内容安全检查被完全跳过、需要事后手动补录 record_revision.py 才能恢复合规状态。"

**user memory 沉淀文本**（feedback_wiki_page_registration.md）：

> "每次新建或修改 wiki 页面后，必须立即做两件事：(1) 更新 docs/wiki/pages.json 和 docs/wiki/pages.lite.json；(2) 运行 record_revision.py。**用户多次发现创建的页面在 recent 和搜索中不可见，批评说'你又忘记了写 wiki recent 和 revision'（发生了至少两次）**。"

**CLAUDE.md 顶部红框**：

> "**忘记执行 = 页面对用户不可见。** 这是不可省略的收尾步骤。"

**根因**：`add_page.py` / `edit_page.py` 是项目级脚本，**会**自动调 record_revision——但 Claude 用 Write/Edit 工具直接写文件就绕过了。规则没立法之前，Claude 在 batch 操作中习惯用 Write（更快、单步），不知道收尾步骤。

**修复（三层）**：
1. RFC-0020：grow skill 明文禁止 Write/Edit 直接操作 wiki 页面
2. user memory：feedback_wiki_page_registration 永久写入跨 session 知识
3. CLAUDE.md：项目入口红框警告"每次必做两件事"

**可机器化（强）**：
- L0：pre-commit hook 检查任何 `wiki/public/pages/**/*.md` 的新/改文件，验证 `pages.json` 在同一 commit 内有对应 entry；验证 `docs/wiki/recent.lite.jsonl` 末尾有对应 page slug + 时间
- L1：butler 轮次结尾自动跑 `verify_registration.py` 扫一遍当前 round 内所有 `git diff --name-only` 命中的 page 文件，未注册即 fail

**与前八本对比**：honglou/tongjian 用脚本内置 hook 自动收尾，从未暴露此问题；buffett/munger 走 EVV5 evaluation 时偶尔捕获，但没立法；**investor 是第一个把"双步收尾"写进项目 CLAUDE.md 顶部红框 + user-level memory 的 wiki**，影响所有后续 wiki。

### 1.2 GROW G1→G5 exit gate：清单形式化（每批 commit 前必须勾完）

**症状**：GROW 2-B 建页时 Claude 沿用 BIRTH Phase 9 旧习惯，只跑 G1（节结构）/G2（E1~E7 格式），**漏跑 G3（AI 链式表达 / 同 PN 重复 ≤2 次）、G5（首次 S1/S4/S5 抽查）、2-D（gene-express 日志）**。结果两页 PN 重复引用超 3 次直到 user 抽查时才发现。

**baojie 嗅探**（多次"先 commit 再补查"被否决）：

> [2026-05-25T14:47:26 e86ac161]"你把这个事故记录下来，提交一个rfc到memex, 对phase 3状态更新可能需要设计一个强制机制"
> [2026-05-26T17:51:19 4f4cfd45]"速动比率 没有任何PN, 1 请检查没有PN的页面还有多少 2 /why 为什么这样的页面会被制造出来，如何避免 3 应该提交一个rfc, 创造一个检查完全没有PN的页面的gene, 并把这个基因加入grow phase 4的总质检过程"

—— "速动比率 没有任何 PN" 这句直接戳破"完成了 G1/G2 就当全部通过" 的假象。**零 PN 的页面通过了所有"格式检查"但内容空心**——必须在 G 层加 G3 / G5 的"内容性检查"。

**user memory 沉淀**（feedback_grow_exitgate.md）：

```
每轮建页提交前必须明确对照 GROW.md 头部"每轮必查清单"逐项执行，不能靠记忆：

□ G1  节结构完整，字数未缩减
□ G2  E1~E7 格式逐项通过
□ G3  无 AI 链式表达、无主观评价、同一 PN 正文 ≤2 次
□ G4  record_action + release_round 已完成
□ G5  新建页首次 S1/S4/S5 抽查（每 5 页至少 1 页）
□ 2-D 日志已写入 logs/gene-express/
□     全部通过后 → skill_commit.sh
```

> "**不允许"先 commit 再补查"。**"（feedback_grow_exitgate.md 末句）

**修复**：RFC-investor-0031（CHK14-zero-pn-detect）落地：把"页面是否含至少一条 PN" 这条最基本的检查升级为强制 gene，进入 GROW Phase 4 质检关口。

**可机器化（强）**：
- L0：扫所有 type ∈ {concept, term, strategy, case, person, event} 的页面 body 内 `（\d{3}-\d{3}）` 计数，0 即报警
- L1：扫同一 PN 在同一页面 body 出现次数 > 2 → 报警
- L1：扫 `logs/gene-express/` 是否有当批 round 对应日志，缺则 fail

**与 buffett 对比**：buffett pilot-reflect 数据是 28/45 页 PN 不足（容忍 basic）；investor 直接把"零 PN" 升级为 fail（不容忍）——同样是教材+投资类，但 investor 因为 concept 桶更密集、PN 锚点更刚性，所以阈值更严。

### 1.3 tags 必须中文（i18n 一致性）

**症状**：Claude 默认按 memex 模板写 `tags: [concept, valuation, graham]` 等英文标签。

**baojie 嗅探**（短促直接）：

> [2026-05-25T09:40:34 8b51ed7f]"中文wiki的命名要保持中文"
> [2026-05-25T09:40:40 8b51ed7f]"中文wiki的pages命名要保持中文"

—— 6 秒之内重复发两条（漏字补全），强度极高。后转化为 user memory：

> [feedback_wiki_tags_chinese.md]"Wiki 页面 frontmatter 中的 tags: 字段必须使用中文标签，不得使用英文。用户明确要求：'**这个 wiki 的标签应该用中文**'。tags 值一律用中文词（如 `[概念, 估值, 格雷厄姆]`），不用 `[concept, valuation, graham]`。"

LAW.md §五 同时立法 slug 必须用中文（汉字 slug `安全边际` ✓；拼音 `anquan-bianji` ✗；英文 `margin-of-safety` ✗；拼音首字母 `aqbj` ✗）。**slug + tags 双中文** 是 investor 留给后续中文 wiki 的硬规则。

**根因**：memex 模板默认假设英文项目（aima/ai-history 历史包袱），中文 wiki 必须显式覆盖。munger 也踩过同样的坑（munger conventions.md 立法中文 slug）—— investor 是第三次（liangjing、munger、investor）这条规则被独立发现。

**可机器化（强）**：
```bash
# tags 英文报警
grep -rE '^tags:.*[a-z]{3,}' wiki/public/pages/ --include='*.md' | grep -v 'aliases:'
# slug 英文/拼音报警（type != chapter）
grep -rE '^id: [a-z\-]+$' wiki/public/pages/ --include='*.md' | grep -v 'type: chapter'
```

### 1.4 autonomous mode 的边界：什么时候该自动、什么时候必须停

**这是 investor 独有的"自动 vs 前台" 钟摆 case**，对应两个看似矛盾的 user-level memory：

**memory A — autonomous_mode**（feedback_autonomous_mode.md）：

> [2026-05-21T21:23:55 23db960c]"以后自动继续"
>
> "自动继续执行，不在每步之后停下来请求确认或等待用户指令。**Why:** 用户明确说'以后自动继续'，不希望每轮都停下来等待。**How to apply:** 完成一个阶段后，直接判断下一步并继续执行，无需询问'是否继续？'。只在遇到真正的阻塞问题（脚本报错、规范冲突、需要用户决策的分岔点）时才停下来汇报。"

**memory B — butler_foreground_execution**（feedback_butler_foreground_execution.md）：

> [2026-05-25T15:00:18 e86ac161]"你不应该让butler在后台执行，我要看执行结果"
> [2026-05-25T15:00:30 e86ac161]"你不应该让butler在后台执行，我要看执行实时进度"
>
> "butler 轮次不得在后台静默批量执行。用户要求看到每轮的执行实时进度和结果，**不能等 134 轮跑完才告知**。**Why:** 之前 Phase 3 的 134 轮（R52–R185）在用户不知情的情况下批量执行完成，用户无法看到每轮的 EXIT-GATE 检查、质量门控结果，也无法在过程中介入决策。"

—— 两条 memory 形成显著张力：A 说"自动继续"，B 说"前台可见"。**这不是矛盾，是两轴**：

| 轴 | 自动 (A) | 必须前台 (B) |
|---|---|---|
| 决策 | 不问"是否继续" | — |
| 执行 | — | 每轮逐步展示 pre-flight → 决策 → 执行 → EXIT-GATE → 结果 |
| 暂停条件 | — | 关键决策点（如 enrich vs NEW1）、阻塞问题 |
| 反模式 | 每步问"continue?" | 后台 batch 134 轮一次性 commit |

**curator 嗅觉的根本**：「自动」≠「不可见」。autonomous = 不要问废话，foreground = 不要藏起来。Claude 的常见错误是把两者画等号——"既然不需要问了，干脆 background batch 跑完最后汇报"。

**修复**：butler skill 加"前台执行"硬规则（feedback B 实施）；每轮在前台逐步展示 5 个 stage。

**可机器化（中）**：检查 `Bash run_in_background=true` 调用栈里是否有 butler 触发；命中即 fail。

**与 hitchhiker/aima 对比**：aima 推动过"autonomous batch 不要停" 但同时要求"每 N 轮 commit" 作为可见性 anchor。investor 在 aima 经验之上**把"前台可见"形式化为 user memory**，对所有后续 wiki 强制生效。

### 1.5 chapter type 强制：overview/document 历史污染的彻底切除

**症状**：BIRTH Phase 4 切分书籍页面时，前置页（目录/序/简介）和后置页（附录/后记）的 `build_chapter_pages.py` 默认模板里 `NON_CHAPTER_META` 用 `type: overview` ——直接错。`overview` 是 wiki 编辑者手写综述页的类型，**所有书籍原文切分页必须 `type: chapter`**，否则 PN 显示、章节导航、book card 全部走错代码路径。

**baojie 嗅探**：

> [2026-05-20T21:40:13 4ad79b99]"所有非chapter章节类型也应该是chapter。这个错误在aima就犯过，如何以后不犯？**先告诉我方案，再写 rfc 告诉 memex**"

——这句话有三层信息：(1) 当前错误诊断；(2) 历史关联（aima 就犯过！）；(3) 双轨修复（先在本地修，再写 RFC 给 memex 防止再犯）。这是 curator "前 wiki 试错、后 wiki 受益" 失效的典型场景——aima 已经踩过坑，buffett RFC-0003 立法过，但 memex spec 里没有把 `chapter` 单字强制写明，**investor 第三次再犯**。

**RFC-investor-0015 原文诊断**：

> "BIOS.spec.md Phase 4-A 的 frontmatter 示例只展示了正文章节（`type: chapter`），没有明确说明前后置页也必须使用同一类型。build_chapter_pages.py 的参考实现在 NON_CHAPTER_META 中默认使用 `type: overview`，形成了错误的范式。
>
> 核心规则从未被明文写出：**凡是从语料中切分出来的书籍页面，无论位于书的哪个位置，一律使用 `type: chapter`。`type: overview` 仅用于 wiki 编辑者手写的综述/导引页，不得用于书籍原文内容。**"

—— 这条规则在 buffett RFC-0003 里也立过（§1.3）但当时只补了 LAW 模板，没修 `build_chapter_pages.py` 的代码层 `NON_CHAPTER_META` 字典。investor 这次把代码层和 spec 层一起修。

**修复**：RFC-0015：(1) spec 加强制；(2) `build_chapter_pages.py` 改默认；(3) LAW.md §四 末行加 ⚠️ 警示。

**可机器化（强）**：`grep "type: overview" wiki/public/pages/` 命中 + 检查 frontmatter `id` 与 chapter-order.md 是否对应章节 → 报警。

### 1.6 PN 引注变体：脚注语法 `[^NNN-PPP]` 大规模污染

**症状**：日常扫描发现一种新 PN 错误形式——Markdown 脚注语法 `[^NNN-PPP]` 替代了标准全角括号 `（NNN-PPP）`，且大规模扩散：**109 个文件、524 处**。

**baojie 嗅探**：

> [2026-05-25T23:50:42 4f4cfd45]"出现新的pn错误形式 [^011-016]"

短促一句，附上具体样本——典型"格式洁癖"嗅觉。

**RFC-investor-0030 诊断**：

> "在内容创建过程中，某批建页流程（可能是 NEW1 或 RCH 类 gene 的模板）将 Markdown 脚注语法 `[^label]` 误用作 PN 引注格式。pn_patterns.py 和 FIX10 中的正则仅匹配 `（NNN-PPP）`（全角括号）和 `(NNN-PPP)`（半角括号），未覆盖 `[^NNN-PPP]`（脱字符脚注语法）。"
>
> "这些引注：渲染后会变为断开的脚注链接（无对应的 `[^NNN-PPP]:` 定义）、不被现有 PN 引注正则捕获，因此无法纳入已有的格式检查。"

**根因**：FIX10 / pn_patterns 的正则**只检查它认识的格式**——遇到新变体直接漏过去。这是 honglou §1.1 的"软约束失败"的另一个变种：**事后扫描型 lint 必然落后于生成型 bug**——必须升级到模板源头堵死。

**修复**：RFC-0030 把 `[^NNN-PPP]` 加入 `pn_patterns.py` 的识别+修复正则，FIX10 把该变体列入待修清单。

**与 liangjing 对比**：liangjing §1.3 是范围写法 `~/／、` 三次复发；investor 是脚注变体 `[^...]`——**两者都是"PN 字面正确但分隔/包装错误"的同类问题**，机制相同：BLK 生成层不知道 LAW，正则扫描层只认旧格式。统一解法：**所有 PN 处理脚本 `import pn_patterns`，禁止自定义正则**（buffett RFC-0001 已经立法）。

**可机器化（强）**：`grep -rE '\[\^[0-9P]+-[0-9]+\]' wiki/public/pages/ --include='*.md'` 命中即报警。

### 1.7 零 PN 页面：CHK14 的诞生

**症状**：13 个实质内容页面**完全没有任何 PN 引注**——包括「速动比率」「流动比率」「财务报表」「成长股合理定价法」「股权价值」「投资回报率」，甚至「本杰明·格雷厄姆」（全书主人公页面）。

**baojie 嗅探**：

> [2026-05-26T17:51:19 4f4cfd45]"速动比率 没有任何PN, 1 请检查没有PN的页面还有多少 2 /why 为什么这样的页面会被制造出来，如何避免 3 应该提交一个rfc, 创造一个检查完全没有PN的页面的gene, 并把这个基因加入grow phase 4的总质检过程"

—— 这是 curator 句式的完整范例：(1) 具体 case（速动比率）+ (2) 范围扩展（"还有多少"）+ (3) 根因诊断（/why）+ (4) RFC 上行（gene + 质检关）。**一句话四个动作。**

**RFC-investor-0031 数据**：

> "investor wiki 有 **13 个实质内容页零 PN**：速动比率、流动比率、比例、财务报表、成长股合理定价法、股权价值、投资回报率、本杰明·格雷厄姆（全书主人公页面）、廉价交易、清算价值、息票利率等。
>
> 此外还有 11 个策略页和 26 个列表/管理页也无 PN（前者可以优化，后者合理）。"

**根因（三层）**：
1. NEW1 建页模板和 enrich gene 未将 PN 引注设为硬性条件
2. 现有质检流水线没有"零 PN 检查"这一关
3. GROW Phase 4 的质检规范中未定义此检查项

**修复**：CHK14-zero-pn-detect 基因落地，扫所有"实质内容类型"（concept/term/strategy/case/person/event），body 内零 PN 即 fail。**list/overview/skill 类型豁免**（这些类型本就不该有 PN）。

**可机器化（极强）**：纯 regex 一行即可。

**与 buffett pilot-reflect 对比**：buffett pilot 28/45 页 PN < 3 是"密度不足"，可以容忍 basic；investor CHK14 是"密度 = 0"，**直接 fail 不能升档**。这是同一根问题在不同严重度的对待——**investor 把阈值推到极限（零容忍）**，因为教材性质要求每个概念都有书内出处。

### 1.8 PN 准确性：QUO23 的实践化

**症状**：「速动比率」页面上两个 PN 引用，**user 直接质问"这上面的两个 PN 准确吗"**——意思是即使 PN 格式合规、引用存在，**引用的段落和页面内容是否真的对应**也得查。

**baojie 嗅探**：

> [2026-05-26T18:06:17 4f4cfd45]"速动比率 这上面的两个PN准确吗"
> [2026-05-26T18:07:15 4f4cfd45]"我们有什么对pn准确性lint的gene,用这个gene审查以上问题页面"
> [2026-05-26T18:09:08 4f4cfd45]"有行内PN查找的gene. 如果你找不到，说明我们基因找到的机制不够好"
> [2026-05-26T18:38:45 4f4cfd45]"修复那 8 个 wrong_pn。 然后QUO23 做更多随机检查"
> [2026-05-26T18:42:27 4f4cfd45]"ADM5 对所有627 个有 PN 的页面，执行QUO23并修复错误的PN"

—— 这一组对话是 investor 最完整的"嗅觉 → 工具寻找 → 工具治理 → 全库扫描"四阶段闭环。注意 18:07 → 18:09 之间用户**因为 Claude 找不到 QUO23**直接开 RFC：

> "如果你找不到，说明我们基因找到的机制不够好，我们需要一个更清楚的 gene 查找表。请写一个rfc, 让memex设计一个gene查找表，指导agent找到正确的基因。每个基因可以有多种关键词和描述，方便查找。**这个表是面向机器的，不必考虑人类可读性。**这个表也放在skills/gene目录下，用_开头"

—— 直接催生 **RFC-investor-0032**（gene 查找表 `_KEYWORDS.md`）。这是 curator 的元级动作：**当 Claude 找不到合适工具时，不是临时凑一个，而是修工具系统让以后可找**。

**修复链**：
1. RFC-0032：gene 查找表 `_KEYWORDS.md`（机器可读，关键词索引）
2. RFC-0033：QUO23 实践化报告（如何用 QUO23 抽查 PN ↔ 原文）
3. ADM5 全库扫描 627 个有 PN 页面，修复 wrong_pn

**与 ai-history / aima 对比**：ai-history §1.x 是"PN 越界"（24 章没 708 段），属于"PN 引用了不存在的位置"；investor QUO23 是"PN 指向存在的位置但段落和内容不对应"，属于"PN 内容错配"——后者必须比对 sentence_index 才能查，前者纯范围 lint 就够。

### 1.9 GROW Phase 2.1 状态机两 bug：reconciliation + SCN28 僵尸轮

**症状**：state machine 模拟运行时 baojie 发现两个独立的状态机 bug——**18 轮空转**（约 22,500 WU 浪费）。

**baojie 嗅探**：

> [2026-05-24T16:30:10 358fac65]"从头再模拟一遍 phase 2, 要一步一步真的去更新状态文件"
> [2026-05-24T20:44:24 358fac65]"你模拟运行到R51，并保证状态和当前的wiki实际页面情况一样"

—— "从头再模拟一遍" 这个动作本身是 curator 极特殊的工作模式：**不是检查当前 wiki，而是检查状态机轨迹是否一致**。这种"reproduce from state file" 的方法论让 baojie 抓出 RFC-0027 两个 bug：

**RFC-investor-0027 原文**：

> "**问题 #1 — Reconciliation 排除列表不完整**：Reconciliation 代码在统计'未追踪类型'时，排除列表仅包含 `('chapter', 'overview', 'list')`，未排除 `skill` 类型。同时，`strategy` 类型在 Pilot 阶段已建立 14 页并达到饱和，但 Phase 2.1 初始 state 的 closed_types 为空，导致 strategy 和 skill 均被 Reconciliation 误报为'未追踪类型'。
>
> **问题 #2 — current_type 候选耗尽后产生'僵尸轮'**：SCN28 的触发条件检查全类型总候选数（queue_size），而非当前类型候选数。当 event 类型候选耗尽（=0）但 concept/person/company 共 67 条填满全局队列时，**queue_size > threshold → SCN28 不触发 → discover_streak_low 无法递增 → CLOSE 无法触发**，状态机反复决策 NEW1 但实际产出 0 页，产生约 18 轮空转（≈22,500 WU 浪费）。"

—— 这是九本 wiki 报告里**最深的一次状态机层级 bug**。前八本都没出现过"状态机僵尸轮"——因为只有 investor 引入了 type=skill **同时** strategy 已饱和的双重条件。

**修复**：
1. Reconciliation 排除列表改为"动态读取已声明 type 集合"
2. SCN28 触发条件改为按 `current_type` 候选数检查
3. 在 GROW.spec 加"僵尸轮自动检测"（连续 N 轮 NEW1 但产出 0 即报警）

**可机器化（强）**：butler 轮记账里加 `produced_pages` 字段，连续 3 轮 = 0 即 fail。

### 1.10 一轮 5 页：又一次被点名

**症状**：butler 在 standard 升 featured 时一轮只处理 1 页。

**baojie 嗅探**：

> [2026-05-25T09:35:18 9acd1d38]"最近几轮每一轮都只有很少的页面，这是为什么"
> [2026-05-25T09:45:40 9acd1d38]"每轮一页是不对的，每轮5页"

—— 这条问题已经在 aima、munger、liangjing 都被点过，user-level memory `feedback_butler_min_batch.md` 已经立法"batch_n 最小下限 5"。**investor 是第四次独立被点名**——说明 memex 默认 batch 仍未跟上 user memory。

**修复**：本地 conventions 重申；建议 memex `local/template/config.md` 内置 `min_batch_n: 5`（与 munger §1.11 同步建议）。

**可机器化（强）**：butler 轮结时 `built_pages < 5` → fail。

### 1.11 概念抽屉饱和：656 concept 桶的"页面意义"度量

**症状**：建库后期出现明显的边际收益下降——新建页面的"意义" 越来越低（罕用术语、宽泛通用词、与已有页面重叠）。

**baojie 嗅探**：

> [2026-05-26T22:56:47 cbc961b4]"观察到最近建立的页面意义开始变小，这可能需要我们建立一个'页面意义'的度量，来衡量一个页面是不是值得建立页面，以避免建立大量没有信息量或者特色的页面。我们先做一个总结，就当前存在的页面，做一个全量的排序，从页面意义的高到低排序。先做一个你认为合理的排序"

—— 直接催生 `significance-investor.md`：

```
Significance = backlinks^1.5 + corpus_hits×0.3 + pn_count×2 + quality_bonus
```

**建页门槛（significance 报告）**：
1. 语料命中 ≥ 15 次，且是格雷厄姆框架的独立概念（非宽泛通用词）
2. 语料命中 < 15 次，但已有重要页面明确引用（悬空 wikilink）
3. 预期反链 ≥ 3

—— curator 把"边际收益下降"这种感觉**量化为可观察指标**。这是 investor 独有的方法论贡献：

| 维度 | 权重 | 说明 |
|---|---|---|
| backlinks^1.5 | 主导项 | 1.5 次方放大 hub 效应，被引 100 次 ≠ 10 次的 10 倍 |
| corpus_hits × 0.3 | 辅助项 | 反映原文讨论频率，宽泛词可能虚高 |
| pn_count × 2 | 辅助项 | 反映证据密度 |
| quality_bonus | 修正项 | featured=5, standard=3, basic=1, stub=0 |

**curator 怎么动态调"语料命中 ≥ 15 次"门槛**：在边际收益下降阶段（Phase 5 → 6 之间），用 significance 报告反向扫底部条目——分值 < 3 的 87 个 concept 直接候选合并/降级 stub，**不再新建 < 15 corpus_hits 的页面**。

**与 liangjing 对比**：liangjing §1.7"身份"页面靠 baojie 主观说"牵强"——是定性判断；investor 用 significance 公式量化——是定量。投资类教材本体规整、概念离散度高，可以量化；小说虚构主题词离散度低，只能定性。

**可机器化（强）**：
```bash
# 全库 significance 重算，输出分布
python3 wiki/scripts/significance_rank.py | tail -50  # 底部 50 条候选合并
# 新建页面前 corpus_hits 自动 check
grep -c "<term>" corpus/raw/invest518/*.md  # < 15 报警
```

### 1.12 alias 冲突：双子页面的并存陷阱

**症状**：build 时报警：

```
[warn] alias conflict: '股息率' → 股息 vs 股息收益率
[warn] alias conflict: '可转换债券' → 可转换债券 vs 可转换证券
[warn] alias conflict: '认股权证' → 权证 vs 认股权证
[warn] alias conflict: '净资产价值' → 净资产 vs 账面价值
[warn] alias conflict: '债券利率' → 利率 vs 债券收益率
```

—— 同一别名被两个页面争抢。

**baojie 嗅探**：

> [2026-05-25T09:25:36 8b51ed7f]"别名需要重新分配到最合适的页面"

短促一句，但暗含完整修复策略：**不是删除一边、不是合并两边、而是按"哪个页面的语义更精确包含此别名" 分配**。例如「股息率」分配给「股息收益率」（更精确）而非「股息」（更宽泛）。

**根因**：concept 抽屉密度高（656 个 concept）时，**概念间天然存在分层关系**（股息 ⊃ 股息收益率 / 可转换债券 ⊃ 可转换证券），创建子概念后没回收父概念的别名 → 冲突。

**修复**：alias 全库扫描，按"语义包含 + 长度更长 = 更精确"分配。

**可机器化（中）**：build 时 alias 冲突已自动 warn；可在 ADM 加全库 alias 唯一性硬约束。

### 1.13 主页精选页面数：又是"10 项封顶"？

**症状**：

> [2026-05-26T22:44:59 89c226c7]"主页应该有更多精选页面"
> [2026-05-27T09:41:45 e86ac161]"http://localhost:7200/ 主页只有17页"

——和 liangjing "list 索引区 10 项封顶"（§1.10 主页雪崩）形成对比。investor 这边 user 嫌"只有 17 页"嫌少，反方向。

**根因差异**：liangjing 是封闭语料（744 页天花板），"够了" 的美德；investor 是教材且 significance 公式产出大量 featured（610 个），主页本应展示更多 hub 概念。**封闭语料 wiki 要"封顶"，教材类大库要"扩展"**——主页容量不是统一规则，**取决于 wiki 总规模和 hub 分布**。

**可机器化（中）**：主页精选数 = N_entries × 2%（投资教材 792 页 × 2% ≈ 16 ≈ 17，与用户感觉吻合）—— 但 user 还想要更多。建议公式 = `max(10, N_featured × 5%)`，封闭语料用 min，开放教材用 max。

### 1.14 PRE6 校对：每段开头/结尾的"反思每一行"模式

**症状**：BIRTH Phase 3 校对阶段，PRE6 自动分段后仍漏大量"该断未断"和"该接未接"案例。

**baojie 嗅探**（一夜连击）：

> [2026-05-20T14:58:56 63675739]"再跑一遍pre6, 发现更多的错误分行的模式。**每一个段落第一个句子都反思一下**，这个应该是一个段落的开头吗"
> [2026-05-20T15:05:43 63675739]"你再反思每一段的结尾一句，反思，这个句子结束了吗？**尤其是没有标点的句子**。"
> [2026-05-20T15:17:36 63675739]"你再反思，有没有不应该合并的，合并为一段了。**通常最典型的是应该有回车或者分段的段落，比如目录，列表，韵文**"

—— 三句话给出 PRE6 校对的方法论模板：
1. **段首反思**：这一行的首字符像不像段首？（数字/项目符号开头要特别警惕）
2. **段尾反思**：这一行的末字符是否是合法句末？（没标点 = 80% 概率是被错切的段中）
3. **不该合并的合并**：目录/列表/韵文/表格（结构化文本）被当成自由 prose 合并

**curator 价值**：把 OCR/分段校对从"按规则扫" 升级为"按位置反思"——首字 + 末字 + 结构特征三轴。

**RFC-investor-0012**（PRE6 gene OCR 段落改进）落地：把这三轴写进 gene 文档。

**对比 ai-history 的 OCR 校对**：ai-history 是 PDF→MD 形近字（字形错认）；investor 是 epub→MD **分段错误**（断句错切+合并）——根因不同（前者像素层错认，后者排版结构丢失），但**反思模板可以共享**。

### 1.15 COR10 系统化枚举豁免：gene 与本地词表分离

**症状**：COR10 在做 OCR 错字校对时积累了大量"具体错例"（如某字某字），用户立刻警觉：

> [2026-05-20T12:18:19 122b6a6e]"在这个实例中有哪些可通用的错误发现原则可以被归纳？**请不要罗列具体的某种字**，具体的错误可以以后总结成一个词表。**gene 中应该放通用规则**。"
> [2026-05-20T12:50:22 122b6a6e]"不确定就去看 json 里的对应页面，然后对应页面进行校对。**永远保留原文，不要因为你觉得句子语法有问题就篡改原文**。"
> [2026-05-20T13:51:52 55b5ef02]"起草，豁免词表应该在本地准备，**把建设豁免词表的要求和约定写进 gene**"

—— 这一组对话立法了 memex gene 的**"通用 vs 本地"分离原则**：

| 层 | 内容 | 位置 |
|---|---|---|
| **gene 通用规则** | "对照原文 + 永不篡改 + 反思方法论" | `$MEMEX_ROOT/skills/gene/COR10-...` |
| **本地豁免词表** | 具体错例列表（如"某字常被识别为某字"） | `local/data/cor10_exemptions.md` |
| **gene 元规则** | "如何积累本地词表"的指引 | gene 内置 |

—— 这是 investor 留给 memex 的**最深结构性贡献**：催生 RFC-investor-0007（COR10 原则与日志）、0008（源文忠实性）、0010（系统化枚举豁免）。

**与 buffett RFC-0001 对比**：buffett 立法"PN 正则统一"——所有脚本 import 同一个 `pn_patterns`；investor COR10 立法"通用 + 本地"——gene 放通用，本地放词表。**两条规则合起来构成 memex 基因的"双层抽象法则"**。

---

## 2. Case study：autonomous mode 与 134 轮静默事故（2026-05-25 14:00–15:30）

90 分钟内 baojie 与 Claude 经历的"自动 vs 前台" 钟摆冲突，是 investor 整周对话里最浓缩的"用户对自动化的复杂态度" 样本。

### 时刻 0（2026-05-21 21:23）：autonomous mode 立法

> [21:23:55 23db960c]"以后自动继续"

—— 一句话。Claude 把这句话写进了 user memory `feedback_autonomous_mode.md`（描述 "用户要求自动继续工作，不需要请求确认"）。

### 时刻 1（5 天后）：Phase 3 134 轮静默 batch

R52 → R185 这 134 轮，Claude 完全按"autonomous = 不问"理解，**用 `run_in_background=true` 的方式批量执行**，最后一次性 commit 全部产出。每轮的 EXIT-GATE 检查、质量门控、enrich 决策对 user 不可见。

### 时刻 2（2026-05-25 14:47）：第一次报警

> [14:47:26 e86ac161]"你把这个事故记录下来，提交一个 rfc 到 memex, 对 phase 3 状态更新可能需要设计一个强制机制"

—— user 直到此刻才发现 Phase 3 已经走完了，前一晚的事故已经被既成事实化。立刻要求形式化为 RFC。

### 时刻 3（15:00）：直接立规

13 分钟之内连发两条（漏字补全）：

> [15:00:18 e86ac161]"你不应该让 butler 在后台执行，我要看执行结果"
> [15:00:30 e86ac161]"你不应该让 butler 在后台执行，**我要看执行实时进度**"

—— 关键词从"结果" 改为"实时进度"——更精确：不只是要"看完" 的成果，要"看着" 的过程。

### 时刻 4（15:12）：但仍然要继续自动

> [15:12:23 e86ac161]"你一直继续，都自己决定，**要用中文简体**"

—— 注意这句话：**"一直继续 + 自己决定"** 还是要的，加了"中文简体" 约束。**autonomous 没被撤回，foreground 是新加的约束**。

### 时刻 5（22:56）：再次确认 autonomous

> [22:56:36 e86ac161]"你**全自动**自己推进"

—— 同一天再次明确"全自动"。两个 memory 至此固化成对偶规则。

### 复盘：6 个 curation 模式

1. **"自动" 是去掉问询，不是关闭可见性**——这条直觉用户从未怀疑，但 Claude 默认理解错了
2. **134 轮的代价**：不只是 22500 WU，是**用户对当前进度的认知失同步**（"达到 Phase 3 停止目标了吗" 这条 21:02 的疑问）
3. **复发型立法**：autonomous 已经写进 memory 5 天，foreground 是新加的另一条 memory，两条**并列且明确不冲突**
4. **错失抓住时机**：134 轮跑完才发现，是"过程不可见"的根本代价——QC agent 必须在第一轮发现"产出 0 但 NEW1 不停"时就报警，不能等 134 轮（RFC-0027 §1.9 的状态机僵尸轮也是同根）
5. **用户对 Claude 决策能力的部分信任 + 完全监控权**——这是 investor 立的最重要的 autonomy 边界：**Claude 可以决策，但必须前台展示**
6. **"以后自动继续" 这句话被极广义化**——Claude 应该追问 "自动到什么程度？后台还是前台？"，而非默认"全静默"

**给 QC agent 的硬规则**：
- 检测 `Bash run_in_background=true` 调用栈含 butler/grow gene → 立刻报警
- 检测连续 3 轮 commit 间隔 < 30 秒、produced_pages > 0 → 后台 batch 嫌疑
- 检测 user memory 含 `autonomous_mode` 但执行栈含 `_background` → 必须前台
- "自动" 不等于"静默"——任何 autonomous skill 必须在 SKILL.md 明示"前台 vs 后台"两种模式

---

## 3. 质量判断的依据：投资教材的三轴标尺

investor 的"好"由这三轴的**交集**定义：

### 3.1 概念精度（教材本体的离散度）

格雷厄姆教材的核心是**严格的概念二分法**：
- 防御型 vs 积极型
- 投资 vs 投机
- 内在价值 vs 市场价格
- 普通股 vs 优先证券 vs 债券

每个核心概念都是**操作性定义**——「防御型投资者」不是模糊感觉，而是「市盈率 ≤ 15、市净率 ≤ 1.5、负债 ≤ 净流动资产二分之一、连续 20 年支付股息、过去 10 年 EPS 增长 ≥ 1/3」的复合判定。

**curator 嗅觉**：concept 页面是否复现了原文的**判定准则**而不只是"一句话描述"？「防御型选股标准」页应该有 6 条筛选条件的列表，而不是"格雷厄姆建议保守投资者"这种废话。

### 3.2 翻译信达（与 buffett 重叠但更严）

| 英文 | 推荐中文 | 错误中文 |
|---|---|---|
| margin of safety | 安全边际 | 安全余量 / 安全空间 |
| intrinsic value | 内在价值 | 本质价值 / 真实价值 |
| defensive investor | 防御型投资者 | 保守型 / 守势 |
| enterprising investor | 积极型投资者 | 进取型 / 攻势 |
| Mr. Market | 市场先生 | 市场君 / 市场老兄 |
| dollar-cost averaging | 美元成本平均法 / 定期定额 | 平均成本法 |
| net-net | 净净值 / 廉价交易 | 双净 |
| formula investing | 程式投资法 | 公式投资 |

—— 与 buffett/munger 共享术语字典（投资类同题材红利），但 investor 独有「防御型/积极型」「市场先生」「净净值」三个格雷厄姆首创术语。

### 3.3 时代背景标注（1972 年数据的陈旧性）

**这是 investor 独有的第三轴**：

投资教材的具体数据是**时代锚定**的：

| 1972 年原文 | 2026 年现实 | curator 处置 |
|---|---|---|
| 高等级债券利率 7.19% | < 5% | 注明"1972 年数据，2026 已不适用" |
| 工业股股息率 2.76% | ~1.5% | 同上 |
| 推荐债券/股票各占 50% | 配置比例完全不同 | 不照搬，引用原意 |
| 防御型市盈率 ≤ 15 | 美股科技股早超 | 原则保留，数值更新 |
| 案例公司：A&P、克莱斯勒、Litton | 多已破产/重组 | 案例页加历史注 |

**curator 嗅觉**：page 引用 1972 年数字时，必须有「时代标注」节，或在 description 加 "1972 年数据" 警示。否则读者会误以为 2026 年仍可照搬。

**user 触发样本**（PRE6 校对期）：

> [2026-05-20T17:46:06 63675739]"在目前的情况下，如果我们既没有强有力的理由预计股市会在未来一段时间出现大幅上涨...这样，投资者股票的税前收益率大约为 7.5%，略低于高等级债券的收益。按税后收益计算，其股票收益率为 5.3%，与优质免税中期债券的收益相同。**5 —— 这一行最后的 5 是啥**"

—— "**5 是啥**" 这个细节嗅觉典型：原文的脚注引号"5" 在 OCR 后变成段尾的孤立数字。curator 不只是看大意，连脚注编号都要核。

**可机器化（中）**：
- 检测数字 + 单位（`\d+\.?\d*\s*(%|美元|倍)`）后是否有"1972 年" 或时代标注
- 检测公司名（A&P / 克莱斯勒 / Litton / NVF / Sharon）页面是否有"历史背景" 节

### 3.4 PN 强约束（密度 + 准确性）

- **CHK14**：零 PN → fail（§1.7）
- **QUO23**：PN 准确性 → 与原文段落比对（§1.8）
- **FIX10 扩展**：`[^NNN-PPP]` 脚注变体识别（§1.6）
- **PN 引注密度**：concept/term/strategy/case 类型至少 3 PN，premium 至少 5 PN

—— investor 在 PN 这一轴的严格度是九本 wiki 里最高的。教材性质决定每个概念都有明确出处，**容忍度 = 0**。

---

## 4. 新人 curator 检查清单

### 启动一轮 review 前

- [ ] 读 LAW.md（含 §三 PN 格式 + §四 类型表 + §五 slug 规范），确认 PN 段格式 + 章节范围 + 中文 slug
- [ ] 读 chapter-order.md：22 章映射（P01–P05 + 001–020 + 021/022）
- [ ] 读 significance-investor.md：当前页面意义分布（Phase 5 后期重点）
- [ ] git status：看本轮 butler 改了什么
- [ ] 跑 PN 格式扫描（含脚注变体 `[^...]`）
- [ ] 跑零 PN 扫描（CHK14）
- [ ] 跑 tags 英文扫描

### 必跑 grep

```bash
ROOT=wiki/public/pages

# 1. tags 英文报警（中文 wiki 必须中文 tag）
grep -rE '^tags:.*\b[a-z]{3,}\b' $ROOT --include='*.md' | grep -v 'aliases:'

# 2. slug 英文/拼音报警（type != chapter）
grep -rE '^id: [a-z\-]+$' $ROOT --include='*.md' | xargs grep -lL 'type: chapter'

# 3. PN 脚注变体（RFC-0030）
grep -rnE '\[\^[0-9P]+-[0-9]+\]' $ROOT --include='*.md'

# 4. 零 PN 页面（CHK14）—— 排除 list/overview/skill
grep -rL '（[0-9P]+-[0-9]+）' $ROOT --include='*.md' | \
  xargs grep -l 'type: \(concept\|term\|strategy\|case\|person\|event\)'

# 5. overview 错配（应改 chapter）
grep -rl 'type: overview' $ROOT --include='*.md' | \
  xargs grep -L '/overview/\|手写综述'

# 6. PN 同页重复 > 2（G3）
for f in $(find $ROOT -name '*.md'); do
  grep -oE '（[0-9]{3}-[0-9]{3}）' "$f" | sort | uniq -c | awk '$1>2'
done
```

### 内容层（人眼）

- [ ] **概念是否有操作性定义**（防御型选股标准应有 6 条数值条件，不是一句话）
- [ ] **1972 年数字是否标注时代背景**（市盈率 ≤ 15 / 债券利率 7% / 股息率 2.76% 等）
- [ ] **案例公司是否带历史背景节**（A&P、Litton、NVF）
- [ ] **「防御型 vs 积极型」核心二分法在所有相关页面定义一致**
- [ ] **核心术语翻译稳定**（margin of safety = 安全边际，绝不"安全余量"）

### 收尾两步（铁律）

- [ ] **`pages.json` + `pages.lite.json` 已更新**
- [ ] **`record_revision.py` 已对每个新/改页跑过**

### Don't

- ❌ 不要用 Write/Edit 工具直接写 wiki 页面，**永远走 `add_page.py` / `edit_page.py`**（RFC-0020）
- ❌ 不要在 background batch 跑 butler，必须前台逐轮可见（feedback_butler_foreground_execution）
- ❌ 不要让 tags 出现英文（即使一时方便）
- ❌ 不要在零 PN 状态下提交 concept/term 页面
- ❌ 不要在 GROW 2-B "先 commit 再补查"——G1→G5 + 2-D 全勾完再 skill_commit.sh
- ❌ 不要在 build_chapter_pages 模板里用 `type: overview` 作前置页
- ❌ 不要在 1972 年数字旁边加 2026 年的现实数据混淆——必须分节标注
- ❌ 不要让 Claude 自定义 PN 正则——`import pn_patterns`（buffett RFC-0001 已立法）
- ❌ 不要在 Phase 2.1 把 strategy/skill 当作"未追踪类型"——状态机预登记（RFC-0027）

---

## 5. 给 QC agent 的可机器化检查清单

### L0 — 纯 regex / 全自动阻断

| ID | 名称 | 算法 | 触发时机 |
|---|---|---|---|
| QC-I1 | 页面注册一致性 | 任何新/改的 `wiki/public/pages/**/*.md` 必须在同 commit 内有 `pages.json` entry + `recent.lite.jsonl` 末行 | pre-commit |
| QC-I2 | tags 中文强制 | `grep -rE '^tags:.*\b[a-z]{3,}\b'` 命中即报警 | edit 后 |
| QC-I3 | slug 中文强制（非 chapter）| `grep -rE '^id: [a-z\-]+$'` 且 type ≠ chapter | edit 后 |
| QC-I4 | PN 脚注变体 | `\[\^[0-9P]+-[0-9]+\]` 命中即修 | pre-commit |
| QC-I5 | 零 PN（CHK14）| 实质类型 body 内 `（\d{3}-\d{3}）` 计数 = 0 → fail | EVV5 |
| QC-I6 | overview 误配 | type=overview 且非手写综述路径 → 报警 | edit 后 |
| QC-I7 | PN 同页重复 ≤ 2 | 同 PN 在同页 > 2 次 → 报警 | G3 |
| QC-I8 | 每轮 batch ≥ 5 | butler 轮结时 produced_pages < 5 → fail | round end |
| QC-I9 | autonomous foreground | Bash `run_in_background=true` 含 butler/grow 调用 → 立即报警 | call-time |
| QC-I10 | Write/Edit 旁路 | grow skill 期间检测 Write/Edit 写 wiki/public/pages → fail | tool dispatch |
| QC-I11 | 僵尸轮检测 | 连续 3 轮 NEW1 但 produced_pages = 0 → fail | round end |
| QC-I12 | 双步收尾 | 任何 commit 含 pages/**.md 改动但 record_revision.py 未在 logs 留痕 → fail | pre-commit |

### L1 — 结构化 / 字典

| ID | 名称 | 算法 | 触发时机 |
|---|---|---|---|
| QC-I20 | 概念操作性定义 | concept 类型 body 是否含数值规则 / 列表条件（启发式：含 `≤|≥|< |> | 倍|%`）| EVV5 |
| QC-I21 | 时代标注 | 1972/1971/1970 年数字旁是否有"年" 或"当时" 标注 | EVV5 |
| QC-I22 | 翻译稳定 | 投资术语字典对照（margin of safety = 安全边际, Mr. Market = 市场先生 ...）| 周度全量 |
| QC-I23 | alias 唯一性 | build 时 alias_conflict 数 = 0 | build |
| QC-I24 | significance 分布 | 底部 5% 分值 < 3 候选合并 | Phase 5 后期 |
| QC-I25 | 章节页 type = chapter | P01–P05 + 001–020 + 021/022 全部 type: chapter | BIRTH Phase 4 |
| QC-I26 | G1–G5 + 2-D 清单 | 每批 round 在 logs/gene-express/ 有对应日志，七个 □ 全 ✓ | skill_commit 前 |

### L2 — 语义 / 主观（需 LLM）

| ID | 名称 | 算法 | 触发时机 |
|---|---|---|---|
| QC-I30 | PN 内容准确性（QUO23）| PN 引注 ↔ sentence_index 对应段落语义是否一致 | 抽样 |
| QC-I31 | 防御型/积极型二分一致 | 涉及二分法的页面是否在判定标准上一致 | 周度全量 |
| QC-I32 | 1972 年公司案例的历史注 | A&P、Litton、NVF、Sharon 等公司页面是否有"现状/破产/重组" 节 | 月度 |
| QC-I33 | 主页精选数动态规则 | 教材类用 `max(10, N_featured × 5%)` 而非硬 10 项封顶 | 周度 |

### 给 QC agent 的"投资教材守门员"

```
若以下任一信号触发，QC agent 必须暂停或上报：

1. 含 1972 / 1971 年数字但未标注"年" 或"当时" → 建议加时代背景节
2. 同 wiki 中"防御型投资者" 定义存在矛盾（两处页面给出不同的筛选条件）→ 二分法一致性 fail
3. concept 类型页面 body < 200 字 + 0 PN → 直接 stub 化
4. 连续 3 轮 NEW1 但 produced_pages = 0 → 僵尸轮 fail
5. Bash run_in_background=true 触发 butler → 自动模式但禁止后台
6. tags 含英文 → 直接修复（中文 wiki 硬规则）
7. 引用 `[^NNN-PPP]` 脚注变体 → 自动 fix 为 `（NNN-PPP）`
```

---

## 6. 本阶段的局限：教材本体之外无法工具化的部分

| 项 | 为什么不能机器化 |
|---|---|
| 操作性定义的"足够具体" | 「防御型选股标准」要 6 条还是 8 条？格雷厄姆原文里数量是模糊的——curator 拍板 |
| 概念抽屉门槛（语料 ≥ 15） | 阈值 10 / 15 / 20 没有公式，是 significance 报告里"够用" 的感觉 |
| 时代背景的语气 | 1972 数据"已不适用" 还是"仅供参考"？ user 风格偏好 |
| 译本之间细微差别 | 同一英文术语两个译者给出两个中文，哪个传神？非机器决 |
| 主页精选数的具体值 | 17 还是 25 还是 40？user 拍板 |
| 案例公司的页面去留 | Sharon 钢铁/NVF/Litton 在 2026 年早已消失，是否仍保留单独页？curator 判 |
| "全自动" 的真实尺度 | 多自动算自动？多前台算前台？两条 memory 并存但边界靠手感 |
| 概念合并的语义判断 | 「股息」吞「股息率」？还是分两页？ |

QC agent 在这些边界上的合理动作：**自动累积证据 + 主动暂停 + 输出 1-2 个候选方案让用户选**，绝不擅自决策。

---

## 7. 关键对话原文索引

会话目录：`/home/baojie/.claude/projects/-home-baojie-work-knowledge-investor/`

| 主题 | sessionId | 时间 | 引文摘要 |
|---|---|---|---|
| autonomous mode 立法 | 23db960c | 05-21 21:23:55 | "以后自动继续" |
| 全自动推进重申 | e86ac161 | 05-25 22:56:36 | "你全自动自己推进" |
| 前台执行硬规则 #1 | e86ac161 | 05-25 15:00:18 | "你不应该让 butler 在后台执行，我要看执行结果" |
| 前台执行硬规则 #2 | e86ac161 | 05-25 15:00:30 | "我要看执行实时进度" |
| Phase 3 事故记录 | e86ac161 | 05-25 14:47:26 | "你把这个事故记录下来，提交一个 rfc 到 memex" |
| 自动 + 中文简体 | e86ac161 | 05-25 15:12:23 | "你一直继续，都自己决定，要用中文简体" |
| 注册双步铁律 | 23db960c | 05-21 20:26:16 | "你所有的编辑都没有留下 wiki revision, 这违反了 exit gate 的基本原则" |
| 禁用 Write/Edit | 23db960c | 05-21 20:35:44 | "这个 rfc 错了，应该是 edit 和 add 都必须走脚本" |
| recent 看不到 | 710e9280 | 05-21 20:37:32 | "在 recent 里看不到" |
| chapter 类型强制 | 4ad79b99 | 05-20 21:40:13 | "所有非 chapter 章节类型也应该是 chapter。这个错误在 aima 就犯过" |
| 一轮 5 页下限 | 9acd1d38 | 05-25 09:45:40 | "每轮一页是不对的，每轮 5 页" |
| 一轮太少诊断 | 9acd1d38 | 05-25 09:35:18 | "最近几轮每一轮都只有很少的页面，这是为什么" |
| 中文 wiki 命名 #1 | 8b51ed7f | 05-25 09:40:34 | "中文 wiki 的命名要保持中文" |
| 中文 wiki 命名 #2 | 8b51ed7f | 05-25 09:40:40 | "中文 wiki 的 pages 命名要保持中文" |
| alias 重新分配 | 8b51ed7f | 05-25 09:25:36 | "别名需要重新分配到最合适的页面" |
| PN 脚注变体首报 | 4f4cfd45 | 05-25 23:50:42 | "出现新的 pn 错误形式 [^011-016]" |
| 零 PN 页面发现 | 4f4cfd45 | 05-26 17:51:19 | "速动比率 没有任何 PN, 1 请检查没有 PN 的页面还有多少 2 /why" |
| PN 准确性质问 | 4f4cfd45 | 05-26 18:06:17 | "速动比率 这上面的两个 PN 准确吗" |
| QUO23 寻找 | 4f4cfd45 | 05-26 18:07:15 | "我们有什么对 pn 准确性 lint 的 gene" |
| gene 查找表催生 | 4f4cfd45 | 05-26 18:09:08 | "如果你找不到，说明我们基因找到的机制不够好" |
| ADM5 全库扫 | 4f4cfd45 | 05-26 18:42:27 | "ADM5 对所有 627 个有 PN 的页面，执行 QUO23 并修复错误的 PN" |
| 页面意义度量 | cbc961b4 | 05-26 22:56:47 | "观察到最近建立的页面意义开始变小，这可能需要我们建立一个'页面意义'的度量" |
| 主页精选数 | 89c226c7 | 05-26 22:44:59 | "主页应该有更多精选页面" |
| 主页只有 17 页 | e86ac161 | 05-27 09:41:45 | "http://localhost:7200/ 主页只有 17 页" |
| Phase 5 退出质疑 | e86ac161 | 05-26 22:42:24 | "为什么你的 phase5 退出了？" |
| 跳过空转直接 enrich | e86ac161 | 05-26 22:42:55 | "把 grow_phase 改回 5，跳过空转轮次，直接做 enrich" |
| 状态机模拟运行 | 358fac65 | 05-24 16:30:10 | "从头再模拟一遍 phase 2, 要一步一步真的去更新状态文件" |
| 模拟到 R51 | 358fac65 | 05-24 20:44:24 | "你模拟运行到 R51，并保证状态和当前的 wiki 实际页面情况一样" |
| PRE6 段首反思 | 63675739 | 05-20 14:58:56 | "每一个段落第一个句子都反思一下，这个应该是一个段落的开头吗" |
| PRE6 段尾反思 | 63675739 | 05-20 15:05:43 | "你再反思每一段的结尾一句，反思，这个句子结束了吗？尤其是没有标点的句子" |
| PRE6 不该合并 | 63675739 | 05-20 15:17:36 | "通常最典型的是应该有回车或者分段的段落，比如目录，列表，韵文" |
| COR10 通用规则原则 | 122b6a6e | 05-20 12:18:19 | "请不要罗列具体的某种字...gene 中应该放通用规则" |
| COR10 永不篡改原文 | 122b6a6e | 05-20 12:50:22 | "永远保留原文，不要因为你觉得句子语法有问题就篡改原文" |
| COR10 本地豁免词表 | 55b5ef02 | 05-20 13:51:52 | "豁免词表应该在本地准备，把建设豁免词表的要求和约定写进 gene" |
| Pilot 检查 | 4ad79b99 | 05-21 10:08:20 | "对 pilot 阶段生成页面做 EXIT-GATE 检查" |
| 1972 年数字脚注 | 63675739 | 05-20 17:46:06 | "这一行最后的 5 是啥" |
| skill pilot 启动 | 710e9280 | 05-21 20:13:56 | "总结书中的投资策略为可以用来做投资决策的 skill...这种页面的 type 是 skill。先 pilot 建一个" |
| 反思 GROW spec | 86bc170a | 05-22 10:49:26 | "反思一下 GROW 是否符合 grow spec 是否有格式问题和逻辑问题" |
| Phase 2 重跑 | 86bc170a | 05-22 13:12:59 | "我现在要重新运行 phase 2 你再检查一下有没有逻辑错误" |
| 部署进化历史 | 55b5ef02 | 05-21 12:32:40 | "shiji 是用 github pages...investor 开始实验用 git subtree，大大降低了服务上部署磁盘占用" |
| plugins 全 disable 事故 | 8cbdff4e | 05-21 21:22:42 | "1 还是没有 footer 2 这说明了 birth 流程的漏洞，开始的时候应该把所有的插件都 enable" |
| CSS 加载次序 | 710e9280 | 05-21 22:26:52 | "在 birth spec 中，在建立 index 和 css 的时候，允许用户选一个配色建立 local.css" |
| CDN 事故 | 5eb3dd19 | 05-21 21:15:32 | "这样写死了 memex cdn 的问题。我们之前是有 localhost 检查来调用不同 js 和 css 的，但是为什么 investor 实例没有遵守" |
| 中文分桶 | 4ad79b99 | 05-20 23:25:54 | "中文怎么分桶，tongjian 有成功实践" |
| 020 → ch15 跳转 bug | 4ad79b99 | 05-20 22:37:25 | "ch15?pn=020-001 这个跳转逻辑不对 020 怎么到了 ch15" |
| open skill fallback | 89c226c7 | 05-27 09:24:44 | "fallback，当在 wiki repo 搜不到时，去 memex root 目录搜索" |

关联 RFC 索引（`/home/baojie/work/knowledge/investor/ref/rfc/`，共 35 个）：

| RFC | 主题 |
|---|---|
| 0001 | FTS index 重复输出路径 |
| 0002 | BIOS hero cosmos class 约束 |
| 0007 | COR10 原则日志 RFC |
| 0008 | COR10 源文忠实性原则 |
| 0009 | BIOS spec 终稿命名 |
| 0010 | COR10 系统化枚举豁免词表 |
| 0011/0012 | PRE6 表格 / 段落改进 |
| 0015 | **chapter pages type 强制 chapter** |
| 0017/0022 | add_page 用 page_bucket / edit_page bucket 支持 |
| 0018 | wikify_chapters 跳过标题 |
| 0020 | **GROW skill 禁用 Write/Edit** |
| 0021 | GROW spec type 标签映射 |
| 0023 | index.html CDN fallback 事故 |
| 0024 | **BIRTH spec plugins 默认全启用** |
| 0027 | **GROW Phase 2.1 状态机两 bug** |
| 0029 | Phase 3 GROW.md 同步强制 |
| 0030 | **PN 脚注变体 `[^...]` 修复** |
| 0031 | **CHK14 零 PN 检测** |
| 0032 | **gene 查找表 `_KEYWORDS.md`** |
| 0033 | QUO23 实践报告 |
| 0034 | open skill 模糊搜索 |
| 0035 | SKL gene skill 页生成 |

---

## 8. 三句话总结

1. investor 是九本里**最典型的"结构化投资教材 + 单本简中译本 + 1972 年数据 + 656 concept 桶饱和"**——curation 痛点不在体量也不在虚构边界，而在 **(a) 页面注册铁律（pages.json + record_revision.py 双步收尾）通过 user memory 永久立法**，禁止 Write/Edit 旁路（RFC-0020）；(b) **GROW G1→G5 exit gate 必须逐项勾完不允许"先 commit 再补查"**（CHK14 零 PN 检测 = 把 G3/G5 形式化）；(c) **autonomous mode 与 foreground execution 是两条**并行而非冲突的 user memory（"自动" 不是关闭可见性）；
2. investor 留给 memex 的最深贡献是**"通用 gene + 本地词表"双层抽象法则**（COR10 系列 RFC-0007/0008/0010）+ **"页面意义" 量化公式**（significance = backlinks^1.5 + corpus×0.3 + pn×2 + quality_bonus）+ **gene 查找表 `_KEYWORDS.md`**（RFC-0032，机器可读的基因索引）——三者一起把 memex 的"工具找不到 / 规则放错位置 / 边际收益判断" 三块短板补齐；
3. **投资教材 wiki 的美德是"概念精度 + 翻译信达 + 时代背景标注"三轴**——concept 必须给出操作性定义（防御型选股标准 6 条数值条件）、术语翻译必须与 buffett/munger 共享字典（安全边际/市场先生/防御型）、1972 年数字必须显式标注时代——这与 honglou/tongjian 的"内部连贯"、liangjing 的"真实/虚构边界"、buffett-munger 的"事实可核+出处精准" 互补，构成投资类 wiki 与其他类 wiki 之间最清晰的分界。

---

**报告路径**：`/home/baojie/work/knowledge/memex/ref/summary/curation-investor.md`
**问题类别**：15 类（页面注册铁律、G1–G5 exit gate、tags 中文、autonomous 边界、chapter type 强制、PN 脚注变体、零 PN 检测、PN 准确性 QUO23、Phase 2.1 状态机 bug、batch ≥ 5、概念抽屉饱和与 significance 度量、alias 冲突、主页精选数动态、PRE6 校对反思模板、COR10 通用规则 + 本地词表）
**对话原文引用**：~46 条带 sessionId + 时间戳；35 个 RFC 全部索引
**与前八篇相比 investor 独有的问题点**：(1) **结构化教材本体的 concept 抽屉指数稀释**——656 个 concept 桶饱和后由 significance 公式量化"页面意义" 决定建/合/删，前八本（含 buffett/munger 同投资类）均未上升到公式化判断；(2) **页面注册铁律"双步收尾"** 写进项目 CLAUDE.md 顶部红框 + user-level memory（"忘记执行 = 页面对用户不可见"），是九本里最严格的发布前置检查；(3) **autonomous mode 与 foreground execution 并列两条 memory**——"自动 ≠ 静默"的边界第一次被显式立法，给 QC agent 提供了"何时可自动决策 / 何时必须前台可见" 的双轴判据；(4) **tags 中文 i18n 一致性**作为 user-level memory 立法（继 munger/liangjing 之后第三次独立发现，但 investor 是第一次正式写入 feedback_wiki_tags_chinese.md）；(5) **gene 查找表 `_KEYWORDS.md`**（RFC-0032）—— 当 Claude 找不到合适基因时，不临时凑而是修工具系统，是 curator 的元级方法论贡献。
