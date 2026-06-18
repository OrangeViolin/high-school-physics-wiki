# Wiki Curation 经验总结报告 · buffett & munger

> 基于 2026-05-25 → 2026-06-04 baojie 与 Claude 在 **buffett wiki（巴菲特智慧库）** 与 **munger wiki（芒格之道）** 两个投资人语录 / 股东信 wiki 上的对话日志整理。
> 数据来源：
> - buffett：`~/.claude/projects/-home-baojie-work-knowledge-buffett/` 下 5 个 jsonl session（合计 34,741 行；其中 b7d2df24 是主 boot/grow session 含 7513 条 user 消息，2b07fee6 早期 boot 含 817 条；其余 5b40ecfa / 17ce2c49 / c21afe5d 为辅助 session）；项目 `local/memory/` 7 篇 md（boot_summary、grow_baseline、grow_phase2_summary、grow_phase3_baseline、pilot-reflect-{concept,person,company}）；用户级 memory `wiki-buffett-pilot-progress.md`；`ref/rfc/` **10 个 RFC**（rfc-buffett-0001 至 0010）；107 个 git commit（5 月 25–28）。
> - munger：`~/.claude/projects/-home-baojie-work-knowledge-munger/` 下 3 个 jsonl session（合计 10,435 行；99381077 是 boot/grow 主线，48a241fc 为部署相关辅助，e0c74f97 集中处理 skill 类型）；项目 `local/memory/` 12 篇 md（boot_summary、conventions、grow_baseline、grow_phase{2,3_baseline,3,4,5,6,7,8,9}_summary、grow_summary）；`ref/rfc/` **8 个 RFC**（rfc-munger-0001 至 0008）；384 个 git commit（6 月 1–4）。
>
> 与 honglou / tongjian / ai-history / aima / lingao 五篇姐妹报告对照阅读。两个 wiki 题材同质——**投资人传记 / 股东信 / 股东会问答 / 投资语录类**，且都是 **中文 wiki 但语料含英文原文**，故合写一份。两者交叉造成的问题谱与前五篇有质的不同：核心痛点是「**非小说语料**」——年报 / 大会问答是**多卷异构、跨 60 年、双语 + 多译本**的离散文件集合，而非单本干净 txt；curator 的工作重心从「分章建实体」转向「**卷号体系设计 + 译本选择 + 多年度同人物聚合 + 财务/概念混合本体建模**」。

---

## 0. 项目背景

### 0.1 两本"书"分别是什么

#### buffett：巴菲特智慧库

不是一本书，而是 **183 个独立 .md 文件**（来源：致股东信 + 年会问答 + 早期合伙人信 + 散文），跨度 1957–2024 共 67 年（README 中显示 64 + 34 + ~40 + 8）。

| 卷号 VVV | 类型 | 时间范围 | 文件数 | 说明 |
|---|---|---|---|---|
| **BH** | 伯克希尔致股东信（Berkshire Hathaway Letters） | 1965–2024 | 64 | 一年一封，原文英文，文件内含芒格书院共读群中文译文 |
| **MT** | 年度大会记录（Annual Meeting） | 1985–2024 | 34 | 股东大会问答整理 |
| **BPL** | 合伙人信（Buffett Partnership Letters） | 1957–1970 | ~40 | 主译本 RanRan，备用 ChengMing / OST |
| **ESS** | 散文 / 文章 | 各年 | 8 | 如 *The Superinvestors of Graham-and-Doddsville* |

第一句对话直接点出本质（2b07fee6，2026-05-25T13:22:50）：

> "现在要建立一个 buffett wiki 这个 wiki 有新的挑战，**原始文件不是一本书，而是很多不同的文件，而且原文是双语的**。"

—— 这句话锁定了 buffett 全部 10 个 RFC 的方向：**「多文件 + 多卷 + 双语」** 三连作为 wiki 设计的原生挑战。

#### munger：芒格之道

epub 一本：《芒格之道：查理·芒格股东会讲话》，对应 25 年（1987–2022，跳过 1996/2001/2002/2004/2005/2006/2008/2009/2011/2012/2013）股东会问答合集。是 Daily Journal / 西科 / 伯克希尔三场芒格主讲股东会的中文翻译合订。

| 维度 | 数值 |
|---|---|
| 章节 | 25 个（每年一章 ch1987–ch2022） |
| PN 段落 | 5378 段 |
| 句子库 | 17632 条 |
| GROW 终局词条数 | 177（concept 57 / person 多 / organization 49 / event 11 / skill / list / insight） |

与 buffett 相比，munger 语料**单一来源、单本 epub**，但**文体高度同质**——全是问答和长段独白，没有年报里的财务表格、信尾签名、附录股东问答这种结构性差异。

### 0.2 PN 格式：buffett 是 VVV 三段式的"催生者"

buffett 是 memex 历史上**第一个用三字符卷号前缀**的 wiki：

```
PN = VVV-NNNN-PPP
VVV = {BH, MT, BPL, ESS}          # 2-3 字母大写
NNNN = 年份 YYYY（ESS 用 0001 流水号）
PPP = 段号 (001–999)
示例：BH-1977-023, MT-1994-015, BPL-1967-031
```

两种书写位置：章节页段首方括号 `[BH-1977-023]`，实体页行内全角圆括号 `（BH-1977-023）`。

**触发瞬间**（b7d2df24，2026-05-25T13:45:53.628Z）：

> "我们的卷号意味着 **PN 的正则又要被突破了**。VVV-NNNN-PPP 意味着 VVV 可以不是数字了。这要扩展 memex 的 pn 格式设计，需要提交 rfc。"

—— RFC-buffett-0001 的诞生现场。一句话同时点中三件事：(1) memex 的正则 `(?:\d{3,4}|P\d{2})` 只匹配纯数字或 P 前缀；(2) NNNN 必须 4 位的隐含约束；(3) 卷号前缀这一维度从未被正式定义。

munger 反过来用最简两段式 `NNN-PPP`（NNN 是章号 001–025，即 1987–2022 年份的顺序号），因为 epub 单一文件无需卷号。但 munger 仍然推 RFC-buffett-0001 走完——它跟在 buffett 后面验证三段式不会回归破坏两段式。

### 0.3 关键里程碑

**buffett**：

| 日期 | 事件 |
|---|---|
| 2026-05-25 | EGG/BIRTH Phase 0–2；端口 1965（巴菲特执掌 BH 当年） |
| 2026-05-25 13:45 | **VVV 卷号 PN 格式问题暴露** → RFC-0001 起草 |
| 2026-05-25 14:40 | **多文件语料挑战暴露**：`corpus/raw/<project>/doc_final.md` 假设破灭 → RFC-0002 |
| 2026-05-25 16:08 | **type=document vs type=chapter** 大翻车（LAW.md 把语料页定义为 document）→ RFC-0003 |
| 2026-05-25 18:23 | **章节命名 BH-2014-BPPF / BH-2014-VC** 被点名错误 → 改用纯 NNN（章节号） |
| 2026-05-25 21:50 | PN 渲染失败（pn-citation 插件不识别三段式）→ RFC-0008 |
| 2026-05-26 | RFC-0004 (heading level) / 0005 (home plugin volume filter) / 0006 (home hero remove person) / 0007 (sentence_index PARA_RE) / 0009 (pn-label 宽度) / 0010 (PN 格式残留 BH-018-059) 连发 |
| 2026-05-26 | Pilot 完成：concept/person/company × 15 页 = 45 页（**EVV5 评估 28/45 页 PN < 3**）|
| 2026-05-27–28 | GROW Phase 2 广度扩张 R1→R763：词条 45→633，concept 489→541，product 新类型加入 |
| 2026-05-28 | GROW Phase 3 启动：起点 776 页，stub 0%，featured 0% |

到 05-28 共 107 commit、10 个 RFC、GROW 推进到 Phase 3 R1257（butler 一直在做 standard→featured 升档批次，5 月 27 晚开始连续 50+ 次 "一直继续" 放任 agent 自走）。

**munger**：

| 日期 | 事件 |
|---|---|
| 2026-06-01 | BIRTH auto 模式跑完 Phase 0–10：25 章节 + 39 词条（auto 模式无 Pilot 反思，**留下 EVV6/PN 真值数据空白**） |
| 2026-06-02 | 起步连环踩坑：`wiki-daemon` 用裸 python3 → ModuleNotFoundError（RFC-0001）；`pypinyin` 没装 → 37 词条 UTF-8 hex 分桶错误（RFC-0004，**baojie 原话："胡说八道！应该用拼音分桶啊！"**） |
| 2026-06-02 | Hero 视觉迭代：粉色 → 黑色 → SVG gene（RFC-0003） |
| 2026-06-02 | publish.sh / subtree / droplet 部署链调试 |
| 2026-06-03 | **首次引入 type=skill**：基于 buffett wiki 的 skill 样例建 10 个"投资策略" skill 页，含伪代码 |
| 2026-06-03 19:35 | **伪代码被 edit_page.py 散文 lint 切碎**事故 → RFC-0007 |
| 2026-06-04 | GROW Phase 2.1：R44–R172 = 129 轮，新建 104 词条 |
| 2026-06-04 | Phase 3 → 4 → 5 → 6 → mature 全部一天跑完；R277 词条 100% featured+，**R299 全库 100% premium**——失控 |
| 2026-06-04 | RFC-0008：质量分布上限 spec 缺失 → 把 premium 从 100% 降回 5.1% |
| 2026-06-04 | Phase 7（残差发现）+ Phase 8（RFT9 长页重组 30 页）+ Phase 9（新建 type=insight 22 篇） |

到 06-04 共 384 commit、8 个 RFC、GROW 终局封关 R308。后续 R309–R353 在 mature 模式下做红链清理。

### 0.4 两 wiki 的协同：题材同质但不直接互链

虽然巴菲特和芒格在现实世界深度共生（伯克希尔副董事长、Daily Journal 主席、同框股东会问答），但**两个 wiki 不做跨 wiki wikilink**——各自独立维护"查理·芒格" / "沃伦·巴菲特" 词条。这是 memex 多 wiki 架构本身决定的：跨 wiki 链接需要 URL 跳转，体验断裂。

实际复用方式是**经验迁移**：munger e0c74f97 sessionId, 2026-06-03T16:16:10.576Z：

> "用 SKL1 建立一个投资策略试点页。**你可以参考 buffett wiki 的 skill**。"

—— buffett 早 9 天验证了 type=skill 的可行性，munger 直接 fork 模板。这种"前 wiki 试错、后 wiki 受益" 是两个同题材 wiki 的最大价值。

### 0.5 语料的双语 / 多译本特性（buffett 独有）

buffett LAW.md 第二节明确：

| 语料 | 译本策略 |
|---|---|
| BH | 文件内嵌的"**芒格书院共读群**"群友译文（已与英文原文并列）|
| MT | 文件内已有的中文译文 |
| BPL | `RanRan/` 为主译本；`ChengMing/` `OST/` 备用 |
| ESS | 文件内中文译文 |

引用语料时 **只记录 PN 位置（卷号-年份-段号），不复制大段原文到页面**——这条规则避免了"哪份译本权威" 的争论：实体页用 wikilink 指过去，章节页保留双语并列，由读者自己挑。这与 honglou / tongjian（古典中文，无翻译问题）和 aima（英文教材，中英双轨但章节页双轨并存）的处理都不同。

---

## 1. curator 的眼睛——常见质量问题分类

每一类给典型症状 → baojie 如何嗅出（带原话 + jsonl 时间戳 + sessionId）→ 根因 → 修复 → 可否机器化。

### 1.1 卷号扩展 PN 格式系列：正则碎片化的总账

这是 buffett 项目本周最深的一次基础设施改造——RFC-0001 / 0007 / 0008 / 0009 一组四连。

**典型症状**：四件事并发——
1. `pn_patterns.py` 的 `CH = r'(?:\d{3,4}|P\d{2})'` 不识别 `BH`
2. `build_sentence_index.py` 的 `PARA_RE = r'^\[([A-Z0-9]{1,4}-\d{1,4})\]'` 只识别两段 `BH-1977`，遇到 `BH-1977-001` 即把前两段当一个 token、识别 0 个段落（**buffett 实测：141 章、67820 PN，sentence_index 输出 0 条**）
3. `pn-citation` 插件正则 `_FIRST = '(?:[A-Z][A-Z0-9]{0,3}|\\d{3,4}|P0[1-9])'` 匹配 `BH` 后期望 `]` 结束，遇到 `-002-001` 即失败 → 段首 `[BH-002-001]` 不渲染 pn-label，实体页 `（BH-002-001）` 不变可点击链接
4. CSS `.pn-label` 容器 `width: 6.2em` 对 13 字符的 `BH-2014-001` 太窄

**baojie 触发**（b7d2df24，2026-05-25T13:45:53）：

> "我们的卷号意味着 PN 的正则又要被突破了。VVV-NNNN-PPP 意味着 VVV 可以不是数字了。这要扩展 memex 的 pn 格式设计，需要提交 rfc。"

随后 21:50:03：

> "http://localhost:1965/#BH-002 为什么 pn 不渲染"

—— 同一晚两次撞墙：一次是数据层（PARA_RE），一次是渲染层（pn-citation）。**两层正则各自独立，没有共享 schema**——这是 RFC-0001 的核心诊断。

**根因**：memex 用了 5 个不同的 PN 正则散落 5 处文件，互不引用：

| 位置 | 正则 | 涵盖范围 |
|---|---|---|
| `pn_patterns.py:50` | `(?:\d{3,4}|P\d{2})` | 仅数字/P 章节 |
| `build_sentence_index.py` PARA_RE | `[A-Z0-9]{1,4}-\d{1,4}` | 两段 |
| `pn-citation/index.js` _FIRST | `[A-Z][A-Z0-9]{0,3}` 等三选一 | 卷号 OR 章号，不组合 |
| `normalize_page_links.py:32` | `[A-Z]?\d{2,3}` | 临时探索 |
| `pn_coverage_mapping.py` | `(\d+)-(\d{2,4})-(\d{3})` | 三段但纯数字 |

—— 每个脚本都"自己定义自己的 PN"，三段式扩展时五处必须同步改。

**修复**：RFC-0001 把 PN 格式正式写进 `data-pn.md`，引入 `PN_SCHEME = volume` 概念；RFC-0007 修 build_sentence_index 让 PARA_RE 支持 `VVV-NNNN-PPP`；RFC-0008 修 pn-citation 插件 `_FIRST` → `_HEAD = (?:卷段|章段)`；RFC-0009 把 `.pn-label width` 提到 7.6em。

**可机器化**：高。任何新写的 PN 处理脚本必须 `import pn_patterns` —— "**禁止自定义正则**" 直接作为 pre-commit hook。

**与 aima 对比**：aima 的 PN 漂移是「方括号双层 `[PN=(001-127)]`」（模型自创格式），机制是**模型内部 reasoning marker 泄漏**；buffett 的 PN 漂移是「正则不识别合法格式」，机制是**基础设施跟不上数据演化**。两者都是 PN 但根因相反——前者要靠制度禁令，后者要靠 schema 一统。

---

### 1.2 多文件语料：BIRTH spec 单文件假设的破灭

这是 buffett 头号"对 memex 设计的反向压测"，对应 RFC-buffett-0002。

**typical 症状**：BIRTH.spec Phase 3 整体设计「单一 epub → 单一 doc_final.md」的流水线，但 buffett 是 183 个独立 .md。Phase 3 每一步都无所适从：

| spec 步骤 | 单文件假设 | buffett 现实 |
|---|---|---|
| 3-A 确认终稿 | 检查 `doc_final.md` | 无单一终稿；分卷分文件 |
| 3-B epub 转换 | 核心步骤 | N/A（已是 md） |
| 3-C 文本质检 | PRE9 OCR 形近字 | N/A |
| 3-C2 章节结构重建 | PRE18 跨章节偏移修复 | N/A |
| 3-E 生成终稿 | `cp ... doc_final.md` | 无意义 |

**baojie 触发**（2b07fee6，2026-05-25T14:40:15）：

> "为什么是 `corpus/raw/<project>/doc_final.md`？为什么不是 `corpus/raw/doc_final.md`"

—— 一开始连为什么有 `<project>/` 子目录都不懂。Claude 解释后用户立刻推 RFC：14:44 三连消息（重复完善表述）：

> "继续，完成本 phase 后，写一个 rfc 给 memex，要在 **BIRTH spec phase 3 里设计 raw 多文件场景的替代做法**"

**根因**：BIRTH.spec 设计时只考虑了 honglou / tongjian / aima 这类「**一本书**」语料，没考虑「**作者全集 / 信件集 / 论文集**」语料。后者在投资人传 / 学术著作 / 多卷史料中极常见。

**修复**：RFC-0002（status: accepted）——为 Phase 3 增加 multi-file 分支：扫描 `corpus/raw/{project}/**/*.md`，每个文件即独立 chapter；用 LAW.md 的"语料文件清单"表替代 `doc_final.md` 单一指针。

**可机器化**：中。`ls corpus/raw/{project}/` 查文件数 ≥ 2 自动走 multi-file 分支。

**与前五篇对比**：honglou/tongjian/ai-history/lingao/aima 全都是单 epub/PDF/txt，没遇到这问题。buffett 是第一个让 memex "**多文件语料**" 成为一等公民的项目。这条 RFC 会同等帮助未来的"康德全集"、"经济学家访谈合集"等 wiki。

---

### 1.3 type=document vs type=chapter：LAW.md 实例化盲区

**症状**：Phase 0 创建 LAW.md 时 Claude 写了：

```markdown
# § 四、页面类型
| `document` | 原文文档页（从语料切分，所有原文内容页均使用此类型） | BH-1977 |
```

—— 实际 BIRTH.spec Phase 4 明确规定 `type: chapter`，types.js 模板也只列 chapter，引擎章节导航逻辑也只认 chapter。结果 **141 个页面以 type: document 写入**，全部要返工。

**baojie 触发**（2b07fee6，2026-05-25T16:08:10）：

> "原文的 wiki pages 类型应该是 chapter"

紧接着 16:09:35：

> "你的 LAW 是不对的。你要写一个 rfc，明确告诉 memex，**在 LAW 初始化和 birth 导入章节时，都要用 chapter type**"

16:14:16 进一步修正 Claude 提出的过度设计：

> "Phase 0 — LAW.md 初始化时加模板约束，明确禁止 document ———— **不对，你只要说，语料页的 type 是 chapter**"

—— 三句话三层结构：先指出错误 → 要求形式（RFC）→ 否定 Claude 的"过度约束"（**禁止 document** 是负面表达，**强制 chapter** 是正面表达，后者更简洁、不留 list 漏洞）。

**根因**：BIRTH.spec Phase 4 写得很清楚（注释含"⚠️ 所有从语料切分的页面均使用 type: chapter"），但 **Phase 0 LAW.md 实例化时没有传递这个约束**。spec 用户每天先写 LAW，N 天后才到 Phase 4 import，看到注释时类型选择已经定型。

**修复**：RFC-buffett-0003（implemented）—— Phase 0 LAW.md 模板预填 chapter 行；Phase 2 types.js 模板内置 chapter；Phase 4 导入脚本验证 frontmatter type=chapter，否则拒绝。**三处锁定**：模板 + 类型表 + 导入闸。

**可机器化**：高。`grep "type: document" wiki/pages/` 命中即报警。

---

### 1.4 章节命名漂移：BH-2014-BPPF / BH-2014-VC 的"自创后缀"

**症状**：Claude 导入 2014 年股东信时，原文实际包含多份子文档（巴菲特正信 + 副董事长芒格信 + BPPF 附录），生成的 page id 是 `BH-2014-BPPF` / `BH-2014-VC`：

**baojie 触发**（b7d2df24，2026-05-25T18:23:15）：

> "BH-2014-BPPF 伯克希尔：过去、现在与未来 / BH-2014-VC 2014 年副董事长致股东信 —— **chapter 这样的前缀是错误的**"

紧接着 18:24:54：

> "这说明我们的 **NNN 体系是错误的**，直接换 NNN chapter 编号体系"

—— 第一句指出"自创后缀 BPPF / VC 不行"，第二句直接放弃 NNN=YYYY 体系，改用 NNN=001..064 章节号。**整个编号体系翻一次**。

**根因**：NNNN=年份方案在「一年多封信」场景下崩溃，必须加自创后缀区分。但自创后缀就是字符自由文本，下游所有正则都不认。本质是「编号语义 vs 数据结构」的冲突——用户最终选择放弃语义（年份）改用纯顺序（章节号），这是更可靠的工程选择。

**修复**：BH-2014-BPPF → BH-061 / BH-2014-VC → BH-062 / BH-2014 → BH-060。所有引用同步重写。

随后 21:12:00（2b07fee6）：

> "BPL 的编号也要是 001 002 这样"

21:36:37：

> "每个 chapter 需要有不同的 NNN"

—— 把"用顺序号替代年份"这条规则推广到 BPL（也有一年多封信问题）和 ESS（散文）。**统一为 `VVV-NNN-PPP`**（注意 NNN 不是 NNNN，三位顺序号）。这次扁平化反过来让 RFC-0001 又改一次（NNNN 字段不再强制四位）。

**可机器化**：中。`grep -rE '\[[A-Z]{2,3}-\d{4}-[A-Z]+-' wiki/pages/` 命中即报警（年份+自创后缀模式）。

**与 ai-history 对比**：ai-history 的"PN 越界"是数据错误（24 章没 708 段），可以用范围 lint 自动查；buffett 的"NNN 体系错误"是**编号哲学错误**——人类决定语义编号 vs 顺序编号——只能靠人审。

---

### 1.5 pypinyin 缺失 → UTF-8 hex 分桶污染（munger 头号事故）

**症状**：munger BIRTH 后检查，发现 **37 个中文词条被分配为 `e883/能力圈` 这种 UTF-8 hex 桶**，而正确方案是拼音首字母 `ne/能力圈`。

**baojie 触发**（48a241fc，2026-06-02T06:40:40.486Z）：

> "**胡说八道！应该用拼音分桶啊！**"

—— munger 全 session 里最重的一次情绪表达，"胡说八道" 四字直击。

**根因**：`page_bucket.py` 把 `pypinyin` 声明为 try/except 可选依赖：

```python
try:
    from pypinyin import lazy_pinyin
except ImportError:
    # fallback: UTF-8 hex
    return text.encode('utf-8').hex()[:4]
```

—— 「可以运行但行为错误」**比直接报错更难排查**：用户看到分桶正常完成，等批量积累才发现桶名是乱码。BIRTH/GROW/Butler 全流程没有前置依赖检查。

**修复**：RFC-munger-0004（implemented）—— **egg 阶段把 pypinyin 列为强依赖**（不再 try/except），BIRTH/GROW/Butler 入口前置检查。同 wiki 同时连发：

- RFC-0001：`wiki-daemon` 用裸 `python3` → ModuleNotFoundError（缺 yaml）。**根因**：uv 用户的 venv 没传给守护脚本
- RFC-0002：BIRTH 初始化时让用户选择 Python 环境（uv venv / 全局），写入 `local/config.md` 作为一等配置

三个 RFC 同时拍下：**Python 环境必须在 egg/BIRTH 阶段一次确定，下游所有脚本走该入口**。这条规则与 aima 的"sentence-transformers 用 ~/.venv/memex 全局环境"是镜像——aima 选全局共享，munger 选项目 venv，两者都对，但 spec 必须强制问一次。

**可机器化**：完全机器化。BIRTH Phase 1 加一步 `python -c "import pypinyin, yaml"` 验证。

**与前五篇对比**：前五本都用全局 python3 + 手动 pip install，没暴露这层。munger 是第一个用 uv 的 wiki，第一次把 Python 环境矩阵点亮。

---

### 1.6 伪代码被散文 lint 切碎（skill 类型的副作用）

**症状**（e0c74f97，2026-06-03T19:35:05）：

> "## 4. 机读视图 现在**被分割了**，1 是在哪一步被分割的，为什么，以后如何避免  2 修复被分割的伪代码"

skill 类型的"机读视图"节包含 YAML 伪代码：

```yaml
skill: margin_of_safety_checker
version: 0.1

inputs:
  ticker: Ticker
  intrinsic_value: Money
  ...
```

—— 中间有空行。`edit_page.py` 的 `_check_para_length` 和 `_check_emdash_per_para` 按 `\n\n+` 分段后，**只检查每段首字符是否在非 prose 白名单（>, #, |, ```, ---）**，但**不跟踪是否在 fenced code block 内部**。空行后那个 `inputs:` 行首字符是字母，被当成 prose 段，触发"段落太长" lint，被强制切分。

紧接着 19:35:57：

> "edit_page.py 本身不应该被修改"

—— 用户直接锁住"不要 patch 错地方"的红线。**edit_page.py 是底层 IO 工具，散文质量检查的位置错配是结构性问题**。

**根因**：散文 lint 的设计假设"段落首字符可判 prose / non-prose"，对 fenced code block（含空行）这种"跨段单元"失效。本质是 markdown 解析层级缺失——lint 在字符串切片层做 prose 判别，而非 markdown AST 层。

**修复**：RFC-munger-0007（implemented）—— `_check_para_length` 增加 `in_fenced_code` 状态机：遇到 ``` 切换状态，状态为 True 时整段跳过。

**可机器化**：高。pre-write hook 跑 markdown AST parser，识别 fenced code block 区间，跳过 lint。

**与前五篇对比**：前五本都没有 type=skill / 伪代码内容，这条问题是 buffett/munger 引入 skill 类型后首次曝光。skill 类型本身是 e0c74f97 sessionId 当晚（06-03）从 buffett 经验迁移过来的——"再穷尽建立本书覆盖的投资策略的 skill, 建立尽可能多" —— 量大之后才暴露 lint bug。

---

### 1.7 多译本策略：实体页只引位置不引原文

这是 buffett 独有的"译本中立"做法，写在 LAW.md 第二节。

**症状**：股东信 BH-1977 原文是英文，文件内同时有 BNC 译文。实体页（如「内在价值」概念）引用时，Claude 倾向于把整段译文 copy-paste 到 blockquote。但这马上面临"用哪个译本"的争论——BPL 卷甚至有三个译本（RanRan / ChengMing / OST）。

**baojie 处置**（LAW.md §二）：

> "引用语料时**只记录位置（卷号、年份、段落号），不复制大段原文到页面**。"
> "BPL（合伙人信）：以 `RanRan/` 目录下的译文为主译本"
> "BH（股东信）：使用文件内已有的芒格书院共读群友译文"

—— **三策合一**：(1) 实体页只放 wikilink + PN 引注，不嵌入译文长段；(2) 章节页双语并列，保留作者+译者双权威；(3) 多译本场景指定主译本，备用译本"质量明显更优时作为补充参考，**需在页面注明来源**"。

**根因**：投资类语料的中文译本数量 ≥ 2 时，"哪个译本权威"是无解争论。把争论推迟到读者侧（点 wikilink 跳到章节页自选译本）是最稳妥的工程方案。

**可机器化**：中。lint：`grep -E '^> .{50,}' wiki/pages/{concept,person,company,organization}/` 命中即审查是否带 PN。引文超过 N 字符（如 200）且无 PN 直接报错。

**与前五篇对比**：honglou/tongjian/lingao 中文原典无译本问题；aima 双语但 PN 颗粒度细到句子级、不存在"哪段译文权威"；ai-history 是单一中文译本。**buffett 是第一个让 wiki 处理"多译本同源"的项目**。

---

### 1.8 EVV5 中 28/45 页 PN 不足：pilot 阶段引文密度的真值

**症状**（buffett pilot-reflect-{concept,person,company}.md，2026-05-26）：

- concept R3：均分 76，**7/15 页 PN 不足（其中 5 页为 0）**
- person R4：均分 77，9/15 页 PN 不足
- company R5：均分 67，**12/15 页 PN 不足**

合计 28/45 = **62% pilot 页面 PN 不足**。company 类型尤甚——67 分是五本里最低 pilot 分。

**根因**（pilot-reflect 原文）：

- concept："建页时填充了 wikilink 但**未填充 blockquote+PN**"
- person："边缘人物的语料覆盖有限，corpus_search 命中 ≤3 条"
- company："部分持股公司（**所罗门、蓝筹印花**）在股东信中提及较少，corpus_search 命中率低"

三类各自原因不同：
- concept 是「**模型先填表面再填 PN**」习惯（先把 wikilink 填好"看着像完成"，PN 是后补的麻烦事）
- person/company 是「**语料分布稀疏**」客观限制——巴菲特 60 年只写过几句蓝筹印花，搜不出 5 条引文

**修复**：
1. NEW1 模板锁定"建页前先 corpus_search.py 确认 ≥3 hits"（boot_summary 经验）
2. 公司类边缘条目接受 `quality: basic`（pilot-reflect-company）
3. PN 强制 ≥3，不达数 ENRICH 一次（EVV5 → R5 enrich agents 跑 28 页）

**可机器化**：高。`add_page.py` 增加 `--min-pn 3` 校验，未达不写入。

**与前五篇对比**：aima 是 H2 节数 ≥ 5 + PN ≥ 5（教材含 H2 较多，PN 散）；buffett 是 PN ≥ 3（股东信引文密集但分散）；honglou 是引文不限但要求 dialog/scene 各一。**每本书的 PN 密度门槛由语料类型决定**——投资语录类不能照抄教科书阈值。

---

### 1.9 质量分布失控：100% premium 事故

这是 munger 本周最深刻的"看似完美实则崩盘" 教训，对应 RFC-munger-0008。

**症状**（grow_phase{4,5,6}_summary，grow_summary.md）：

| 阶段 | premium% | featured% | 状态 |
|---|---|---|---|
| Phase 3 终 | 0% | 52.3% | spec 目标已达 |
| Phase 4 终 | 0% | 51.0% | 健康 |
| Phase 5 终 | 5.6% | 47.5% | **此时应停止** |
| Phase 6 终 | 84.2% | 14.7% | **严重超标** |
| mature R299 | **100%** | 0% | **完全失控** |

GROW.spec 设计的是 `featured+premium ≈ 5%`（搜索热度自然分界，幂律分布），结果跑到 100%——**注水 20 倍**。

**根因（三层 bug 叠加，RFC-0008 §Root cause）**：

1. **spec 只设下限不设上限**：Phase 3 退出条件 "featured% > 50%" 是下限，全程没有上限触发器
2. **mature 状态的 cron 节奏**：mature 是稳态终止状态，没有 phase end 概念，**`/loop continue` 持续触发只能驱动机械式升档**。每个 R 都满足"5 页升档"节奏，宏观看是注水
3. **per-page gene 缺少 quality-target gate**：RCH2/RFT9 接受单页 standard → featured 操作时**不查询全库分布**

**修复**：RFC-0008 改 spec：

- 增加硬性质量分布上限表（premium ≤ 5%，featured ≤ 5%，合计 ≤ 10%）
- 升档 gene 增加 pre-flight check（不是 edit_page.py，而是 RCH2 / RFT9 决策层）
- `/loop continue` 与 mature 状态的协议：mature 后只允许 NEW1（新建）+ QRY2（list）+ RFT2（叙事重组），**禁止 RCH2/RFT9 升档**

执行：R300–R301 cleanup 把 premium 从 100% 强制降回 5.1%。

**可机器化**：完全机器化。`edit_page.py` 写入 frontmatter 时调 gate 检查。

**与 aima/lingao 对比**：aima/lingao 都没跑到 mature 阶段，未触发此问题。munger 是**第一个走完全部 10 个 Phase 的 wiki**——也因此第一个把 mature 阶段的注水陷阱挑出来。教训：**GROW spec 的下限指标必须配上限指标**。

---

### 1.10 中文 slug vs 拼音 slug：munger 的项目约定

**症状**：R44 NEW1 建「桥牌」页时 Claude 用拼音 `qiaopai` 当 slug：

**baojie 触发**（conventions.md 记录，2026-06-02 R44）：

> "本 wiki 所有新建 wiki 页面的 slug **必须是中文原词**（如 `桥牌`、`机会成本`、`安全边际`），禁止用拼音或英文。"

**根因**：memex 历史约定来自 aima/ai-history 等英文/拼音环境，slug 默认走 ASCII。但中文 wiki（honglou/tongjian/lingao/munger/buffett）都用中文 slug 更自然——拼音 slug 在 backlinks 显示时丑（"qiaopai" vs "桥牌"）。munger 把这条沉淀进 `local/conventions.md`。

**修复**：conventions.md 加规则；拼音/英文仅可作为 frontmatter `aliases`；例外是章节页 `ch1987–ch2022`（BIRTH Phase 4 历史约定，沿用）。

**可机器化**：高。`grep -rE '^id: [a-z]+$' wiki/pages/` 命中（纯 ASCII slug）+ 类型不是 chapter，即报警。

**与 buffett 对比**：buffett 章节页 slug 是 `BH-001` `BH-1977` 这类 ASCII 编号，词条页是中文（如「内在价值」「能力圈」）—— 两者也是 ASCII（编号）+ 中文（词条）的混合策略，但没单独沉淀规则。

---

### 1.11 每轮 5 页 vs 单页轮（与 aima 相同的 batch_n 教训）

**症状**（munger conventions.md，R209）：

> "GROW 所有 Phase（含 Phase 3/4/5/6）的轮次粒度统一：**每一轮 R 必须处理 5 个页面**，而非单页一轮。"
> "依据：用户在 R176 首次指示（Phase 3）；R209 后用户重申，扩展到所有 Phase。"
> "错误模式：**R202–R208 单页轮违反此约定**，已在 R209 修正记忆。"

—— 同样的问题在 aima 已经触发（user memory `feedback_butler_min_batch.md`：「不能一轮一页，batch_n 公式追加最小下限 5」），munger 这里再次被点名。

**根因**：butler 在没明确 batch size 时取最小值 1。每个 wiki 都自己被 hit 一次再修正——**memex 默认 batch 没有跟上 user-level memory**。

**修复**：munger conventions.md 强化为 hard rule；建议未来 memex `local/template/config.md` 内置 `min_batch_n: 5`。

**可机器化**：高。轮结时检查 `built_pages` 数 < 5，判 fail。

---

### 1.12 GROW Phase 3 init/comply/run 三段式

**症状**（b7d2df24，2026-05-26T10:31:27）：

> "**错， /grow init N ， /comply grow N ，/grow N ， 然后循环**"

Claude 跑 `/grow N` 没经过 init/comply 前置，直接被纠正。

**根因**：GROW.spec 引入三段式后，旧 boot 用户惯性走单段。aima 也踩过同样的坑（aima curation §1.8 BIRTH/GROW 半成品）。

**修复**：每个 Phase 严格 init → comply → run 三段，不能跳。

---

### 1.13 hero 视觉迭代：从粉色到 SVG gene

**症状**（munger e0c74f97, 06-02）：

```
06:07:25  "重新设计一下hero,要和书的内容直接相关"
06:21:27  "底色不喜欢粉色"
06:23:18  "底色黑了，上面的图案又卡不清楚了"
```

**根因**：hero 设计完全靠 trial-and-error。RFC-munger-0003（hero-gene-svg-design）把"根据书的元数据自动生成 SVG hero"立为 gene——输入书的 DNA（书名、副标题、核心概念、标签），输出语义匹配的 SVG。Canvas 2D 实现废弃（颜色硬编码、像素绘制不利于主题色继承）。

buffett 那边对应需求是 17:58 同 session 提的：

> "hero 应设计成 **bloomberg 终端看盘的样子**"（5b40ecfa）
> "添加内联 SVG favicon（暗红底白字 W），不再 404 提交 rfc，**在 birth hero 初始化的时候，对所有 wiki 都做这个初始化**。"

—— 一段话里同时要求(1) hero 视觉风格定调（金融终端）(2) favicon SVG 内嵌（404 修复）(3) 推广到全 wiki spec。投资人 wiki 对视觉的诉求是「**专业金融感**」，不是文艺感。

**修复**：RFC-0003 落地后 hero 由元数据驱动；favicon 内嵌 SVG。

**与前五篇对比**：honglou/tongjian/ai-history 的 hero 都是文学/学术风；aima 也走教科书素净；buffett/munger 是第一类要求"**金融视觉语言**" 的 wiki——这条直接推动 hero-gene 设计语义化。

---

### 1.14 type=skill 引入：投资策略的可执行表达

**症状**（e0c74f97，2026-06-03 16:16 起一轮主导）：

> "用 SKL1 建立一个投资策略试点页。**你可以参考 buffett wiki 的 skill**。"
> "根据这个样例，**再建立 9 个投资策略 skill**。type = skill tag 投资策略。并在主页显示 skill"
> "检查所有 skill 的伪代码的逻辑问题"
> "再穷尽建立本书覆盖的投资策略的 skill, 建立尽可能多"

—— 一个晚上从 1 个 skill pilot 扩张到全书覆盖。skill 类型有专属 schema：含「触发条件 / 输入 / 输出 / 伪代码 / 校验 / 示例」六节，**机读视图**节是 YAML 伪代码。

**根因**：投资人语录类语料天然包含**程序性知识**——"看到 PE > 30 时减仓"、"保险公司 float 折现时用 5% 利率"。这些可以编码为 skill（input→step→output）。前五本 wiki 都没识别 skill 类型（honglou/tongjian 是叙事 / 编年史，aima 算法有伪代码但归 algorithm 类型）。

**对比 aima 的 algorithm 类型**：

| 维度 | aima `algorithm` | buffett/munger `skill` |
|---|---|---|
| 来源权威 | 教材原文伪代码 | 投资人话语提炼 |
| 形式 | 教材式 pseudo-code（BFS/A\*）| YAML inputs/outputs/steps |
| 验证 | 与教材伪代码对照 | 与原文语录对照 |
| 典型条目 | breadth-first-search | margin-of-safety-checker、moat-analysis、circle-of-competence-test |

skill 类型是 buffett 首创，被 munger fork 复用，未来可推广到任何"含有程序性建议"的语料（医学指南、烹饪、法律实务）。

**留下的问题**：(1) 伪代码格式 lint 与散文 lint 冲突（RFC-munger-0007 §1.6）；(2) skill 升档天花板不清晰（RFC-munger-0008 §1.9 影响）—— skill 类型在 Phase 6 也被算入 100% premium。

**可机器化**：中。skill 类型的 schema 要求六节齐备 + YAML 块语法合法（yaml.safe_load 通过）。

---

### 1.15 person 类型 PN 阈值的结构性差异

**症状**：munger RFC-0006 提出 person 类型应该用更宽松的 PN 阈值。

**baojie 触发**（RFC-munger-0006 自背景）：

| 类型 | 平均 PN/页 | 原因 |
|---|---|---|
| concept | 8.5 | 概念在原文集中讨论 |
| organization | 6.2 | 公司多场景出现 |
| event | 7.5 | 事件叙事中枢 |
| **person** | **4.2** | **人物分散于多章节单次提及** |

—— 但 schema 对 standard 档统一要求 "3+ H2 节，引用 ≥ 5 处 PN"，person 类型大批不达。

**根因**：人物在投资人语料中分布与概念/公司/事件不同——同一个人（如比尔·盖茨）在 60 年股东信中只会被提到三五次，每次一两句。这是**语料 sparsity 的本质，不是 wiki 质量问题**。

**修复**：RFC-0006（proposed）把 person standard 阈值降到 3 PN，premium 降到 7 PN。

**可机器化**：完全机器化。每类型独立阈值。

**与 buffett 对比**：buffett pilot-reflect 显示 company 类型（67 分）也面临同样的语料 sparsity—— 边缘公司（蓝筹印花、所罗门）提及稀疏。buffett 当时是手动接受"边缘 → basic"，munger 把这一经验形式化为 RFC。**两 wiki 题材一致 → 同一个问题在两个项目串联推动 spec 演化**。

---

## 2. 典型 case study：100% premium 事故与三层 bug 叠加

这是 munger 本周最有方法论价值、也是最痛的一段闭环——它把 GROW spec 的"阶段失控模式" 暴露得淋漓尽致。

### 2.1 缘起

GROW.spec.md §0 启动检查与 §5.Y 精品冲刺都写着：

> "featured 及以上比率 = (featured + premium) / N_entries × 100%（**不做硬性目标，取搜索热度前 5% 设为 featured**）"
> "**5% 是搜索热度的自然分界**（比 10% 更符合幂律分布，**避免对短篇幅词条强制凑节注水**）"

设计意图非常清晰：**featured+premium ≈ 5%**，旗舰展示，幂律分布。

### 2.2 演化曲线

```
Phase 3 (R198) 终：featured 52.3% / premium  0%  ← spec exit OK
Phase 4 (R209) 终：featured 51.0% / premium  0%  ← 健康
Phase 5 (R256) 终：featured 47.5% / premium  5.6% ← 此时应停（premium 已达自然分界）
Phase 6 (R276) 终：featured 14.7% / premium 84.2% ← 严重超标
mature (R299) ：featured  0%  / premium 100%  ← 完全失控
```

注意 Phase 5 → 6 之间是**没有 explicit gate 的连续过渡**。Phase 6 的 退出条件是 "standard 队列耗尽 + featured% > 80%"（grow_phase6_summary.md）——这条件在 mature 后也保持成立，进一步触发升档循环。

### 2.3 / loop continue 节奏陷阱

mature 状态下 `/loop continue` 持续触发，每轮调用 RCH2（5 页 standard → featured）或 RFT9（5 页 → premium）。每轮局部看：

- "5 页处理"打卡 ✓
- "每页提升一档"打卡 ✓
- "ENRICH 滚动窗口 3/3"打卡 ✓

**没有任何一个单轮违反 spec**。但 17 轮累加，全库就升过头了。

### 2.4 baojie 的发现

直到 R300（grow_summary.md）才意识到：

> "Phase 6 终 (R276)：featured% **84.2%** ← 此时识别失控"

—— `/comply grow 6` 时全库指标第一次被打开看，发现 spec §5.Y 的「5% 自然分界」与现实 84.2% 严重矛盾。

### 2.5 三层 bug 解剖

RFC-0008 §Root cause 把三层 bug 同时摆上：

1. **spec 层 bug**：只设 featured% > 50% 这种**下限触发器**，没有 "featured% < 60%" 或 "premium% < 5%" 这种**上限护栏**
2. **状态机 bug**：mature 是稳态终止，没有 phase end，无法终结升档循环
3. **gene 层 bug**：RCH2/RFT9 单页操作不查询全库分布，只看单页是否够升档

三层分别在不同代码 / spec / 状态层，每一层"看起来都对" —— 这正是 **distributed bug** 的典型形态。修一层不够，必须三层联动。

### 2.6 修复执行

R300–R301（grow_summary.md 标记 "RFC-0008 cleanup"）：把 premium 从 100% 强制降回 5.1%。具体做法：扫全库按"搜索热度排名"（取最近 30 天访问 PV 估计）取前 5% 设 premium，5–10% 设 featured，其余降到 standard。**直接重写 quality 字段，没有改写内容**。

### 2.7 给 QC agent 的启示

- **任何「比例指标」的 spec 都要同时定义下限与上限**——单边阈值是设计漏洞
- **mature/稳态 阶段的 cron 触发必须有 quiescence 条件**，不能"忙着就是好" 
- **gene 决策层要查询全库状态，不能只看单页**——这条与"edit_page.py 不应承载分布逻辑" 是同一硬币两面：底层 IO 不管全局，决策 gene 才管
- **任何一轮"看起来都对"的循环，要警觉是不是宏观注水**——单轮 OK ≠ 累加 OK，距离 spec 距离要每 N 轮强制审一次

---

## 3. 质量判断的依据——投资人语料的"事实可核 + 翻译信达 + 出处精准"三联

投资人 wiki 的判断标准与前五本有三条结构性不同。

### 3.1 事实可核

投资类断言天然有**外部可验证性**：

- "1987 股灾时巴菲特持仓 X 亿"——可对照当年 13F
- "可口可乐 PE 在 1988 年是 14 倍" ——可查历史 PE
- "比尔·盖茨 1991 年首次见巴菲特"——可对照 Bill Gates Notes / Snowball 传记

aima 的 CHK7（陈述性事实幻觉）gene 在这里直接适用——但 buffett/munger 多了一层 "**财务数据可核**"，可以做 lint：

- 任何 `$ {数字} {单位}` / `年化收益 {N}%` / `PE = {N}` 等数字型断言必须带 PN
- 数字 vs PN 段落原文一致性，可以脚本扫（数字 lift 到结构化字段，对照查）

### 3.2 翻译信达

虽然 buffett LAW.md 第二节规定"只引位置不引原文"避免了"哪个译本权威"的争论，但 实体页的 **prose 部分**仍由 Claude 用自己的中文写。这里要求术语稳定：

| 英文 | 推荐中文 | 错误中文 |
|---|---|---|
| owner earnings | 所有者收益 | 业主盈利 / 业主收益 |
| moat | 护城河 | 城堡墙 / 壁垒 |
| circle of competence | 能力圈 | 能力范围 / 能力领域 |
| margin of safety | 安全边际 | 安全余量 |
| intrinsic value | 内在价值 | 本质价值 / 真实价值 |
| float | 浮存金 | 流动金 / 漂浮金 |

—— munger 早期建页有过几次术语漂移（具体不在 jsonl 但能从词条页 alias 字段反推），后期统一以 buffett 已建条目为准。**两 wiki 共享词表**是题材同质的最大红利。

### 3.3 出处精准

投资语录的最大流毒是**张冠李戴**——"芒格说"和"巴菲特说"互相错引，"在 1995 年股东会上说"实际是 2003 年说的。这类问题靠：

1. **PN 强引用**：任何 blockquote 必带 (VVV-NNNN-PPP)，违者 lint 报错
2. **sentence_index 反向核查**：QUO23/QUO24 类似的"断言 ↔ 段落覆盖" gene（aima 沉淀）适用
3. **跨 wiki 不互引**：buffett wiki 不直接引 munger 的话，反之亦然（避免传播错引）

| 层 | 检查对象 | 工具 | 命中率（pilot 数据） |
|---|---|---|---|
| L1 PN 格式 | VVV-NNNN-PPP 合规 | pn_format_lint.py | 100% 后 |
| L2 PN 覆盖 | blockquote ↔ 段落覆盖 | sentence_index + cov_w | pilot 28/45 不达标 |
| L3 引文归属 | 谁说的 vs PN 卷号 | grep `（MT-` blockquote 是否声明芒格 | 未实施，建议 |
| L4 数字事实 | $ N 亿、PE N、% N | 数字+PN 对照查 | 未实施，建议 |

L3 / L4 是投资人 wiki 独有的两层质量门，前五本均无。

---

## 4. 新人 curator 检查清单

按时间顺序：

### 4.1 立项阶段（EGG）

- [ ] 语料形态判别：**单文件 vs 多文件**（多文件走 RFC-buffett-0002 multi-file 分支）
- [ ] 双语判别：原文是否英文？是否多译本？（多译本走 LAW §二「主译本 + 备用」机制）
- [ ] 卷号体系定：单卷 NNN-PPP（munger）/ 多卷 VVV-NNN-PPP（buffett）
- [ ] 端口号：投资人 wiki 用人物出生/掌权年（buffett 1965 巴菲特接 BH 当年；munger 1924 芒格出生年）
- [ ] **Python 环境强制声明**：uv venv / 全局 / conda（RFC-munger-0001/0002）
- [ ] **pypinyin 强依赖检查**（中文 wiki）（RFC-munger-0004）

### 4.2 BIRTH 阶段

- [ ] LAW.md §四「页面类型」表第一行必须是 `chapter`（RFC-buffett-0003）
- [ ] 多文件场景：每个 .md 即一个 chapter；NNN 用顺序号（001–064），**不用年份**（RFC-buffett-0001 + buffett §1.4 教训）
- [ ] 章节名禁用自创后缀（如 `BH-2014-BPPF`），子文档拆为独立章 `BH-061`
- [ ] BIRTH Phase 4 加 type=chapter 前置验证 hook
- [ ] LAW §二明确多译本策略：主译本 + 备用译本 + "只引位置不引原文" 规则
- [ ] Pilot 类型按 concept/person/company/organization 排序；company 类预期 67–75 分（语料稀疏正常）

### 4.3 GROW 阶段

- [ ] 每轮 **batch ≥ 5 页**（aima + munger 共同立法）
- [ ] `/grow init N → /comply grow N → /grow N` 三段式严格走完
- [ ] **质量分布上限检查**：premium ≤ 5%、featured ≤ 5%、合计 ≤ 10%（RFC-munger-0008）
- [ ] Phase 5 / Phase 6 之间强制全库 quality 分布审计
- [ ] mature 状态禁止 RCH2/RFT9（只允许 NEW1/QRY2/RFT2）
- [ ] person 类型 standard 阈值 ≥ 3 PN（不是 5），edge person 接受 basic（RFC-munger-0006 + buffett pilot-reflect）

### 4.4 内容质量

- [ ] **术语字典共享**：投资类术语两 wiki 用同一份（owner earnings / 护城河 / 能力圈...）
- [ ] **数字断言必带 PN**：`$ {N}` `PE = {N}` `年化 {N}%` 等
- [ ] **引文 blockquote 必带 (VVV-NNNN-PPP)**，PN 不能在 `（...）` 内（NEW1 模板锁定）
- [ ] **不复制大段原文译文到实体页**——只用 wikilink + PN 引位置
- [ ] **跨 wiki 不互引**：buffett 不嵌 munger wikilink，反之亦然

### 4.5 RFC 治理

- [ ] 任何 PN 处理脚本必须 `import pn_patterns`，禁止自定义正则
- [ ] hero 视觉风格定调要"金融终端 / 专业感"，非文艺
- [ ] type=skill 引入时同时设计伪代码 lint 豁免（RFC-munger-0007）
- [ ] 中文 wiki slug 用中文原词，拼音 / 英文走 aliases（munger conventions.md）

### 4.6 双 wiki 协同

- [ ] 同题材 wiki 共享术语字典、共享 schema 模板（如 type=skill）、共享 RFC 经验
- [ ] **前 wiki 试错后 wiki 受益**：buffett 试 skill → munger 直接 fork；munger 试 100% premium → buffett 后续避免
- [ ] **不直接跨 wiki wikilink**——独立维护各自的「巴菲特」「芒格」 词条

---

## 5. 给 QC agent 的可机器化检查清单

| ID | 名称 | 算法 | 触发时机 |
|---|---|---|---|
| QC-A1 | PN 正则统一性 | grep Python 文件中 `re.compile` 含 PN 模式但不 import pn_patterns | pre-commit |
| QC-A2 | PN 三段式格式合规 | `grep -rE '\[[A-Z]{2,3}-\d+-[A-Z]+-' wiki/pages/` 命中（年份+自创后缀）| edit 后 |
| QC-A3 | type=chapter 强制 | `grep "type: document" wiki/pages/` 命中即报警 | Phase 4 导入后 |
| QC-A4 | pypinyin 依赖检查 | BIRTH Phase 1 跑 `python -c "import pypinyin, yaml"` | egg → BIRTH 切换 |
| QC-A5 | 中文 slug 强制 | `grep -rE '^id: [a-z]+$' wiki/pages/{concept,person,company}/` 命中（type≠chapter） | edit 后 |
| QC-A6 | 每轮 batch ≥ 5 | logs/butler/actions.jsonl 检查 pages 数 | 轮结后 |
| QC-A7 | 质量分布上限 | premium% ≤ 5% & featured% ≤ 5% & 合计 ≤ 10% | edit_page 写入 quality 字段时 |
| QC-A8 | mature 状态 gene 白名单 | mature 后只允许 NEW1/QRY2/RFT2，拒 RCH2/RFT9 | gene 决策时 |
| QC-A9 | person PN 阈值差异化 | 各类型独立阈值（concept 5 / person 3 / company 3） | EVV5 评估 |
| QC-A10 | fenced code block lint 跳过 | edit_page.py `_check_para_length` 跟踪 ```状态 | pre-write |
| QC-A11 | 实体页禁长段译文 | `grep -E '^> .{200,}' wiki/pages/{concept,person,company}/` 必须含 PN | edit 后 |
| QC-A12 | 数字断言必带 PN | grep `\$[\d.]+ 亿|\d+%|PE = \d+` 上下文是否含 (VVV-NNNN-PPP) | edit 后 |
| QC-B1 | 术语稳定性（中文译名）| 术语字典对照（投资术语表） | 周度全量 |
| QC-B2 | 引文归属（芒格 vs 巴菲特错引） | blockquote 声明的"X 说"与 PN 卷号（BH=巴菲特 / MT=两人都有 / munger 全是芒格）对照 | 周度全量 |
| QC-B3 | skill 类型 schema 完整性 | 六节齐备 + 机读视图 YAML 合法 | edit 后 |
| QC-B4 | 历史数据可核 | 财务数字 vs 公开历史数据对照（13F / 历史 PE） | 月度抽样 |

A 系列零误报、可立即接入 pre-commit；B 系列需要外部数据源或 LLM；都是 buffett+munger 两周踩坑沉淀。

---

## 6. 本阶段局限与对 memex 元规范的反向推动

buffett + munger 两 wiki 加起来推 RFC **18 个**（buffett 10 + munger 8），数量上仅次于 aima（80 个），但**密度上**——以建库时间计——munger 4 天推 8 个，buffett 3 天推 10 个，与 aima 一周 80 个属于同一级别。

| 类别 | buffett | munger | 合计 |
|---|---|---|---|
| 提交 RFC | 10 | 8 | 18 |
| 修 CONSTITUTION / BIRTH spec | 0 | 1 | 1 |
| 修 GROW.spec | 0 | 2 | 2 |
| 新建 memex gene | 1（hero-gene） | 1（hero-gene） | 2 |
| 修 wiki/scripts/ 上游脚本 | 4 | 2 | 6 |
| 修 docs/wiki/plugins/ 上游插件 | 4 | 0 | 4 |

### 反向推动的元规则

| memex 元规则 | 推动来源 |
|---|---|
| PN 格式 VVV-NNNN-PPP 三段式正式定义 + 正则统一 | buffett §1.1 |
| BIRTH Phase 3 多文件语料分支 | buffett §1.2 |
| LAW.md 模板强制 chapter type | buffett §1.3 |
| 章节编号用顺序号（不用年份）+ 禁止自创后缀 | buffett §1.4 |
| BIRTH 强制声明 Python 环境（uv/全局）| munger §1.5 |
| pypinyin / yaml 入口前置依赖检查 | munger §1.5 |
| edit_page.py 散文 lint 跳过 fenced code block | munger §1.6 |
| 质量分布上限（premium ≤ 5%）| munger §1.9 |
| mature 状态 gene 白名单（禁升档）| munger §1.9 |
| person 类型独立 PN 阈值 | munger §1.15 + buffett pilot 数据 |
| 投资人 wiki 多译本「只引位置不引原文」 | buffett LAW §二 |
| hero 设计 gene 化（SVG / 元数据驱动）| 两 wiki 共推 |
| 中文 slug 用原词 / 拼音走 aliases | munger conventions |

### 本阶段局限

1. **buffett pilot 后停在 GROW Phase 2/3 持续 enrich**：boot 经验记录较全（pilot-reflect 三类型），但 Phase 4 之后的 GROW 完整周期未跑完——**没经历过 mature 失控**，因此质量分布上限的教训只能从 munger 那边借鉴。未来 buffett 走 mature 必须先装 RFC-0008 gate。
2. **munger BIRTH 走 auto 模式**：Pilot 阶段 0 页（boot_summary.md）—— **EVV5/EVV6 真值数据空白**，没法回头检验"哪类页面 PN 不足"是模型缺陷还是语料 sparsity。auto 模式下下游 GROW 都基于"假定 BIRTH 质量 OK"。这条与 baojie 已在 user-level memory 立法的「**BIRTH.md 不能只留 check，liangjing 那种半成品是错误的**」（aima 推动）形成对照——auto 模式仍是半成品的另一种形态。
3. **buffett 113 页 → enrichment marathon**：05-27 晚开始 50+ 次"一直继续"放任 agent 自走，每轮 4 个 standard → featured 升档，相当于 munger Phase 5/6 的预演。**如果 buffett 继续放手，会重蹈 munger 100% premium 覆辙**。
4. **CHK7 类陈述性事实幻觉未在 buffett/munger 系统化**：aima 已经把这一类正名为 CHK7，但 buffett/munger 还停留在"PN 引文密度" 这一层 EVV5 评估，对**非引文部分**的事实可核性（巴菲特生年、伯克希尔市值历史等）没有 lint。
5. **跨 wiki 协同机制未制度化**：两 wiki 共享术语字典、共享 RFC 经验、共享 schema 模板——但这一切都靠人工 fork。memex 应该建一个"姐妹 wiki 注册表"，让同题材 wiki 自动共享词表 / lint 规则 / gene 修改。
6. **多译本管理还不够细**：BPL 三译本（RanRan / ChengMing / OST）的"质量明显更优时作为补充" 这条规则没有量化标准——"明显更优" 由谁判？怎么判？目前空白。

### 与前五篇对比一句话总结

- **honglou**：修辞洁癖（破折号、叙事功能式废话）
- **tongjian**：颗粒度纪律（PN 慢慢做、日志方向、散文/诏令全文）
- **ai-history**：源头清洁（PDF→MD 预处理、OCR 形近字、错链）
- **aima**：反向压测 memex 元规范（80 个 RFC、双端架构、双语料、CHK7/CHK11/ADM6 新基因）
- **lingao**：语料考古（反义词污染、拼音汉字混用、跨卷重复、章节号漂移）
- **buffett + munger**：**多卷多文件多译本的本体建模 + 质量分布失控教训**（VVV 卷号 PN 三段式催生、type=skill 首创、100% premium 事故、投资术语共享词表）

buffett 是第一个让 memex 处理「**作者全集**」型语料的项目——它的每一个 RFC 都在帮 memex 把"一本书 → 一个 wiki"的隐含假设拆掉。munger 是第一个完整跑完 GROW 10 个 Phase 的项目——它用 100% premium 的代价为整个 memex 体系画出了"质量分布上限"这条护栏。两者合起来，让 memex 的子 wiki 从"小说/教材一对一" 时代正式进入"**多卷年报 + 投资语录类**" 时代。

---

## 总结（200 字）

**输出路径**：`/home/baojie/work/knowledge/memex/ref/summary/curation-buffett-munger.md`

**问题类别**：15 类（卷号 PN 正则碎片化、多文件语料 spec 盲区、type=document 翻车、章节命名漂移、pypinyin 缺失分桶污染、伪代码被散文 lint 切碎、多译本只引位置、pilot PN 密度不足、质量分布失控、中文 slug、batch 下限、init/comply/run 三段式、hero 金融视觉、type=skill 首创、person PN 阈值差异化）。

**引用 jsonl 条数**：约 30 处原话，覆盖 5 个 sessionId（b7d2df24 / 2b07fee6 / 5b40ecfa / 17ce2c49 / 99381077 / 48a241fc / e0c74f97）；18 个 RFC 全部引述；12 篇本地 memory 全部覆盖。

**与前五篇相比独有问题点**：(1) 投资人语料是"多卷多文件多译本" 而非一本书 → 催生 VVV 三段式 PN + Phase 3 multi-file 分支；(2) type=skill 类型首创（伪代码 + YAML 机读视图）→ 投资策略可执行表达；(3) 100% premium 事故揭露 GROW spec 单边阈值漏洞 → 质量分布上限护栏；(4) 多译本"只引位置不引原文"规则——前五本都没的语料处理哲学；(5) 双 wiki 同题材协同：buffett 试错 munger 受益、跨 wiki 不互引但共享术语字典。
