# Wiki Curation 经验总结报告 · hitchhiker

> 基于 2026-05-28 → 2026-06-04 baojie 与 Claude 在 hitchhiker wiki（道格拉斯·亚当斯《银河系搭车客指南》中译五部曲百科）上的对话日志整理。
> 数据来源：`~/.claude/projects/-home-baojie-work-knowledge-hitchhiker/` 下 20 个 jsonl session（合计 28,551 行，抽出 106 条 user 消息——其中 95+% 是单字 `continue` 触发的 1-min 自治 enrich loop，真正"诊断/纠正"型消息仅 ~25 条）；项目 `local/memory/` 4 篇 md（`boot_summary.md` / `grow_baseline.md` / `snapshot-2026-05-30.md` / `translation-drift.md`）；`ref/rfc/` **5 个 RFC**（rfc-hitchhiker-0003 至 0007，编号 0001/0002 未生）；`ref/chapter-order.md`（201 行，191 章三层卷-章映射）；`CLAUDE.md` / `LAW.md` / `BIRTH.md` / `EGG.md` / `GROW.md`；300 个 git commit（5 月 28 至 6 月 4，其中 5 月 30 一天 95+ 个 enrich commits）。
>
> 与 honglou / tongjian / ai-history / aima / lingao / buffett-munger 六篇姐妹报告对照阅读。hitchhiker 是七个 wiki 里**第一个英文原典 + 中文译本（且只有译本可用，原典在 corpus 之外）**、**第一个五部曲（5 本独立书拼合）**、**第一个喜剧 + 元小说书中之书（The Guide）**——核心痛点不是语料脏（corpus 是干净 epub）、不是体量大（仅 191 章），而是「**虚构密度过高 + 单 corpus 中译本垄断 + LLM 太熟悉这本书**」三者交叉造成的「**LLM 编造内容自信地通过质量门**」问题。EVV5 一天内删除 -16 + -8 = 24 个由 butler 编造的"虚构页面"（commit `595f4f1d` / `521d1fce`）——这是七本里**首次大规模识别并切除 LLM 幻觉**的 wiki。

---

## 0. 项目背景

### 0.1 这是什么书

道格拉斯·亚当斯（Douglas Adams）《银河系搭车客指南》五部曲（增订纪念合集中译本，2 张 z-library 单 epub）：

| VVV | 中译书名 | 英文原名 | 中文别名 |
|---|---|---|---|
| **001** | 银河系搭车客指南 | The Hitchhiker's Guide to the Galaxy (1979) | 银河系漫游指南 |
| **002** | 宇宙尽头的餐厅 | The Restaurant at the End of the Universe (1980) | 宇宙尽头的餐馆 |
| **003** | 宇宙生命万象 | Life, the Universe and Everything (1982) | 生命，宇宙以及一切 |
| **004** | 再见，谢谢所有鱼 | So Long, and Thanks for All the Fish (1984) | 再会，谢谢所有的鱼 |
| **005** | 基本无害 | Mostly Harmless (1992) | — |

类型：**英文科幻喜剧 + 元叙事（书中之书 The Guide）+ 五部曲跨卷设定漂移**。原作者亚当斯本人多次宣称"这是一个越来越不准确的三部曲（in five parts）"——故事一致性是反讽元素，不是 bug。

| 项目 | 书类 | 体量 | 语料形态 | 关键挑战 |
|---|---|---|---|---|
| honglou | 中文古典小说 | 80 回 | 干净 txt | 人物谱系/版本异文 |
| tongjian | 文言编年史 | 294 卷 | 干净 txt | 帝纪事件年表 |
| ai-history | 中文科技史 | 1 册 | OCR-PDF | 人名拉丁正名 |
| aima | 英文 AI 教科书 | 29 章 | 双语 md | 算法系统建模 |
| lingao | 中文网文 | 3200+ 节 | 多源杂烩 | 语料考古/反义替换 |
| buffett | 英文股东信 | 1957–2024 | 183 多源 md | 跨年体本体/双语 |
| **hitchhiker** | **英文科幻喜剧** | **5 卷 191 章** | **单 epub 中译本** | **虚构密度高 + LLM 幻觉 + 五卷设定漂移 + 元叙事「书中之书」** |

### 0.2 PN 格式：第一个跨多本书的 VVV 三段 PN

```
PN = VVV-NNN-PPP
VVV = {001, 002, 003, 004, 005}   # 卷号纯数字（与 buffett 的 BH/MT/BPL/ESS 字母不同）
NNN = 章号 3 字符                  # 正文章节用 001-035 数字
                                  # 但附录用 A01-A07、前言用 P01、尾声用 Z01
PPP = 段号 3 字符
```

**字母章号引爆 RFC-0007**（2026-05-30，最关键的 hitchhiker-only 设计冲击）：

- 23 个章节使用字母前缀：001-A01..A07（附录）、001-P01（前言）、003-Z01（尾声）、004-Z01（尾声）等
- memex 原 `pn_patterns.py` 把第二段限定为 `\d{3,4}`，`Z01` 完全不匹配
- 后果：`普拉克` 页面正文 17 处 `（003-Z01-XXX）` 引用，`pages.json.pn_count = 0`，全 wiki 19 个 entries 的 PN 计数被悄悄漏数
- 修复：放宽为 `[A-Z]?\d{2,4}`（RFC `9c0f238a` 本地、`memex#215` 上游）

**为什么 hitchhiker 第一次撞上这个**：前六本要么 PN 是纯数字章号（honglou/tongjian/ai-history/aima/lingao），要么用字母**第一段**（buffett `BH-1977-023`，第二段是年份纯数字）；只有 hitchhiker 是「数字首段 + 字母**第二段**」。memex 原正则模型默认 VVV 可以字母（buffett 兼容），NNN 必须数字（前六本兼容）——hitchhiker 是首个反例。

### 0.3 关键里程碑

| 日期 | 事件 |
|---|---|
| 2026-05-28 早 | EGG/BIRTH Phase 0–4：git 初始化、单 epub 单文件语料导入、端口 **4242**（"42 是生命宇宙及一切终极答案"，[35b04058 2026-05-29T08:51]"端口是的42还是4242"）|
| 2026-05-28 上午 | Phase 5 PN 全量赋号、Phase 6 句子库 11454 段 / 行索引 / 全文索引 |
| 2026-05-28 10:13 | **首个用户介入**："/why docs/wiki/pages/ 分桶不是两个字符，为什么没有遵守分桶规范" → RFC-0003 (bucket 缺陷) |
| 2026-05-28 18:43 | 38 个实体页 + 191 章节页全部重分桶（`build_chapter_pages.py` 自建 `bucket()` 输出 hex 桶，butler 直接 Write 输出单字符桶）|
| 2026-05-28 下午 | Phase 9 Pilot：concept r1（EVV 均分 3.7/5）, person/place/organization/event Pilot 待启动 |
| 2026-05-29 23:50 | RFC-0004 / 0005 触发：发布缺 FTS/history/backlinks（wrapper 委托管道残缺）、`index.html.template` 写死 `core.js` |
| 2026-05-30 00:14 | 用户切入 enrich 阶段："主页bookcard，显示目录和到各卷的第一章即可" |
| 2026-05-30 00:22 | **PN 格式诊断**："PN的格式是错误的，[003-A04-003] 这种不合法" |
| 2026-05-30 00:27 | **PN 引用/定义混淆**："PN引用变成了PN定义格式" |
| 2026-05-30 00:30 截图 | 主页类型错混（35b04058 上传截图）|
| 2026-05-30 00:39 | "巴别鱼 PN引用格式错误 [001-006-019]" → 触发 LAW §三 全角(VVV-NNN-PPP) 全 wiki 整改 |
| 2026-05-30 00:41 | "PN应该放在quote的最后" |
| 2026-05-30 00:48 | "所有的 > quote 文本后面应该有一个空行" |
| 2026-05-30 01:10 | **EVV5 大复审驱动**："才97词条，不可能基本覆盖" |
| 2026-05-30 01:26 | YAML frontmatter 多行污染："`---后面少换行`...`description: '《指南》宇宙中...'`" |
| 2026-05-30 01:29 | 用户人工 type-survey："C — 缺失概念/事件 - 超空间 (x23) - 时间旅行 (x18) - 萨考皮利亚 (x3) - 口信揭示 - 黄金之心号被盗" |
| 2026-05-30 08:29 | **EVV5 第一波：-16 虚构页**（concept 类型，R52-R61）|
| 2026-05-30 08:37 | **EVV5 第二波：-8 虚构页**（R62-R63）|
| 2026-05-30 08:40 | 6 页 PN 改全角 / blockquote 末尾 / 后补空行（3 个独立 commit）|
| 2026-05-30 09:10 | RFC-0006 pn_validator 三段误报修复 + 本地 wrapper |
| 2026-05-30 09:42 | RFC-0007 pn_patterns 字母章节兼容 + 本地 wrapper |
| 2026-05-30 09:51 | 18 个 redirect 文件错放在 pages/ 顶层 → 正确 bucket |
| 2026-05-30 09:57 | `translation-drift.md` 备忘建立（福特·普里弗特 vs 大老爷 等 3 处）|
| 2026-05-30 10:39 | enrich: 翻译对照 加 corpus 译名分歧节 |
| 2026-05-30 13:24 | DUP merge 浪潮：地球人/芬妮、深思关机→深思答案揭示、5 个短 event → redirect |
| 2026-05-30 全天 | **115+ 轮 1-min cron 自治 enrich loop**（用户只输入 `continue`），共 +1.275M 字 / 5–20× 扩写 |
| 2026-05-31 21:37 | "为什么不subtree push" → 发布管道再讨论 |
| 2026-05-31 21:39 | 罕见的"不是，我没说你错，我只是忘了你之前写的方法论是啥" |

到 6-04 共 300 个 commit、5 个 RFC、505 页（含 191 chapter + 33 redirect + 9 overview + 8 unknown）。轮次计数器到 R143+。

### 0.4 类型体系：第一个把"生物 vs 人造组织"切分的 wiki

LAW.md §四 定义 9 个 entity 类型（`overview`/`list`/`redirect` 是系统类型）：

```
person       具名个体（亚瑟·邓特、福特·普里弗特）
species      物种/种族（沃贡人、巴别鱼、海豚、佛洛尼斯火龙）——含智慧种族
artifact     可手持离散物件（毛巾、灰烬杯、潘图书）
technology   系统性多模块装置（不可能性驱动、亚以太网络、深思）
event        一次性发生（地球被拆除、玛格拉西亚星的创造）
organization 仅指**人造**机构（政府、公司、乐队、出版社）
place        星球/区域（玛格拉西亚星、宇宙尽头餐厅）
concept      抽象概念/主题（别慌、官僚主义、答案四十二）
chapter      原文章节页
```

LAW.md 明确给出三条 hitchhiker-only 的类型边界规则：

> `species` 含一切生物体（种族、智能种、动植物），无论是否具备文明。
> `organization` 仅指**人造机构**。物种性集体（沃贡人作为种族）属 `species`。
> `artifact` 与 `technology` 边界：可手持的离散物件且功能简单 → `artifact`（毛巾、灰烬杯）；系统性 / 多模块 / 抽象功能 → `technology`（亚以太网络、信息幻象室）。

这三条边界都是英文科幻特有的——前六本不需要"智能种族 vs 政府"、"手持物 vs 系统"的二分。一个直接后果是 `sirian` "天狼星控制系统公司"（organization）和 "天狼星人"（species）必须建两个独立页面，不能合并。

### 0.5 自治 loop 模式：1-min cron + 「亚当斯式 X = 家居英国式 Y」框架

5-30 一天，用户仅以 `continue` 触发 115+ 轮 `/loop 1m continue` 自治 enrich。每轮：

1. 从 `data/pn-source.json` 选 1 个 <3500B、≥5 hits 的短页
2. 收集 5–15 段 corpus blockquote
3. 用统一框架重写："亚当斯式宇宙级 X = 家居英国式 Y" 反讽映射
4. `edit_page.py` → `build_backlinks.py` → `skill_commit.sh -F` → `ScheduleWakeup(270s)`

framework 的产物（boot_summary 摘录）：

- 「巨蟒剧团 5 人互相戏耍式推荐五联」（Cleese + Jones + Chapman + Idle + Palin）
- 「宇宙级解构装置五联」（四十二 + 终极问题 + 口信 + 普拉克 + 绝对全景漩涡）
- 「宇宙级极端星球四联」（坂裘 + 蛙星 + 小熊座贝塔星 + 卡克拉弗恩）
- 「英国板球文化宇宙级化四联」（仨柱门 + 灰烬杯 + 板球 + 劳德板球场）

这个「宇宙级 X = 家居英国式 Y」的修辞模板是 hitchhiker 类喜剧 wiki 的**风格保真锚**。lingao 用"穿越史观"、buffett 用"价值投资语录"、honglou 用"红学评点"——hitchhiker 必须用这个等价才能保住亚当斯文风；丢了它，页面就退化成普通"科幻设定百科"。

---

## 1. 常见质量问题分类

### 1.1 LLM 幻觉：虚构事件/角色由 butler 自信编造（hitchhiker 最严重）

这是七本里**首次必须大规模切除 LLM 幻觉**的 wiki：

| commit | 删除量 | 触发 |
|---|---|---|
| `595f4f1d` | -16 虚构页（concept 类型）| EVV5 大复审 R52-R61 |
| `521d1fce` | -8 虚构页 | EVV5 第二批次 R62-R63 |

**为什么 hitchhiker 这么严重**：

1. LLM 对《银河系漫游指南》极其熟悉（英文原典+无数二次创作+互联网 meme 海洋）
2. corpus 加载的是**中译本**——LLM 容易把英文世界知识"翻译输入"中文页面，而非从 corpus 提取
3. 亚当斯文风本身就**反复无常**（同一个角色每本设定不同，是"反讽元一致性"）——LLM 编造的内容很难被一致性检验抓到
4. 用户报错的关键信号（commit `47a1cd4d`，01:10）："才97词条，不可能基本覆盖"——隐含 LLM 把"以为该有"的页面凭印象建出来了

幻觉典型形态：
- 取一个原书有的中文短词作 label
- 写一个看似合理的 5–10 节"标准模板"页面（定义/出处/象征/影响/相关）
- 但任何 PN 引注都不存在于 sentence_index → C4 / C6 / pn_validator 应该抓住——可惜原 pn_validator 也有 RFC-0006 的三段误报，引注核验失效

EVV5 修复办法（boot_summary §EVV Pilot 类型汇总）：
> Concept 类型 r1：PN 引注缺失（4/5 页面完全缺少，1/5 页面部分失效）

——这"4/5 完全缺少 PN"是 EVV5 的核心诊断信号。任何**结构看似完整但 PN 引注为 0 或全部失效**的页面，几乎都是 LLM 凭记忆编造。

### 1.2 PN 格式错误浪潮：单一晚上至少 6 个独立诊断

用户对 PN 格式的纠正是 hitchhiker 全部 25 条诊断消息里**密度最高**的一类，集中爆发在 2026-05-30 00:22–08:48：

| 时间 [session] | 诊断原话 | 性质 |
|---|---|---|
| 00:22 [e78226b9] | "PN的格式是错误的，**[003-A04-003] 这种不合法**" | 半角方括号当行内引注 |
| 00:27 [e78226b9] | "PN引用变成了PN定义格式" | 方括号 vs 全角圆括号 |
| 00:39 [221b5b48] | "巴别鱼 **PN引用格式错误 [001-006-019]**" | 同上，跨页复现 |
| 00:41 [221b5b48] | "PN应该放在quote的最后" | 句中 PN 位置错 |
| 00:48 [221b5b48] | "所有的 > quote 文本后面应该有一个空行" | C5 语义块空行 |
| 08:40 commit | 6 个今日新建实体页 PN 引用改为全角 | 批量补救 |
| 08:42 commit | PN 引用移到 blockquote 末尾 | 同上 |
| 08:48 commit | blockquote 后补空行（6 页 27 处）| 同上 |

**根因**：LAW §三 规定章节页段首用 `[VVV-NNN-PPP]`（方括号锚点）、实体页行内用 `（VVV-NNN-PPP）`（全角圆括号引注），butler 在新建实体页时把两种格式搞混——尤其是从 sentence_index 抓出的原文 sid 通常含方括号风格，butler 直接复制到实体页就错了。

修复需要三步同时完成（commit `49075fdc` / `faabff93` / `5511db4e`），缺一不可：
- 半角 [ ] → 全角（ ）
- 行内 PN 移到 blockquote 最后一行末尾
- blockquote 收尾后补空行（否则下一段渲染粘连）

### 1.3 字母前缀章节：附录/前言/尾声的 PN 工具链失配

RFC-0007 详细记录的「sentinel chapter」问题：

- 001-P01「引子」、004-P01「引子」
- 001-A01..A07 至 005-A01..A03（共 19 个附录章）
- 003-Z01、004-Z01（尾声）

这些章节累积 ~7% 总 PN 段落量，但 `pn_patterns.py` 完全错过它们，导致：
- `普拉克` 页 17 处 `（003-Z01-XXX）` 引用 → pn_count=0
- 全 wiki 19 个 entries 的覆盖度统计被低估

对 QC 的启示：**任何子 wiki 的 PN 第二段都可能出现字母前缀**，正则不应硬编码 `\d{3,4}`。memex 上游 `[A-Z]?\d{2,4}` 是更通用的最低契约。

### 1.4 译名漂移：单 corpus 中译本 vs wiki 早期"原名直译"label 的双轨

`local/memory/translation-drift.md`（10 行）记录了 3 处系统性分歧：

| wiki label | corpus 译名 | corpus hits |
|---|---|---|
| 福特·**普里弗特** | 福特·**大老爷** | 137 |
| 不可能性**驱动** | 不可能性**引擎** | 22 |
| 玛格**拉**西亚星 | 玛格**里**西亚 | 34 |

**根因**：wiki 早期 label 用「英文原名字面转译」（Ford Prefect → 普里弗特），corpus epub 中译本采用「意译/二次创作」（Ford Prefect → 大老爷，把英文戏仿名重译为对应的"老爷"梗）。

**关键决策**（备忘录原文）：
> 不主动批量重命名 label — 187+ pages 连锁修改，wiki 编辑者历史选择保留。
> 新建 page 时优先用 corpus 译名作为 label。
> 用户报"页面找不到"时先查 alias_index 双向。

——这是 hitchhiker 独有的"双轨译名容忍"政策。前六本要么是中文原典无此问题（honglou/tongjian/lingao），要么是英文为主（aima/buffett）。**只有中译外文典籍才会遇到「wiki 译名 ≠ corpus 译名」的根本对立**——下次任何中译外文 wiki 都应该首日就建 translation-drift 备忘。

### 1.5 喜剧/元叙事「书中之书」的页面建模

The Guide（书中之书 *The Hitchhiker's Guide to the Galaxy*，与真书同名）是亚当斯反复使用的元叙事装置——叙述者在故事中不断引用"《指南》上说……"，正文里就嵌入了**Guide 词条**作为反讽设备（如著名的"地球：基本无害"词条）。

wiki 处理方式（commit `605be031`，2026-05-30 12:00）：
- `银河系搭车客指南` 既是 wiki 整体的标签，也是 wiki 内的一个 `concept`（22k+ 字 enrich）
- 用 blockquote 引用 corpus 中 *Guide* 词条原文，加 PN
- 用 `[[基本无害]]` `[[别慌]]` `[[毛巾]]` 等 Guide 经典词条作 wikilink 锚

这种"书中之书"的建模不是技术问题，是**信息架构问题**：必须避免循环（wiki 本身 vs wiki 内同名 concept），同时把 Guide 词条系统作为亚当斯反讽的载体保留下来。

### 1.6 跨卷设定漂移：亚当斯"反讽元一致性"

`基本无害`（第 5 卷）的核心情节就是把第 1-4 卷的地球-亚瑟-翠莉安线全部 retcon 掉——这不是 bug 是亚当斯故意的反讽。wiki 编辑面对的问题：

- `地球` 页面：一份"已被沃贡人拆除（v1）"+ "其实在平行宇宙完好（v4）"+ "无差别毁灭（v5）"的三套描述并列
- `翠莉安` 页面：v1-v3 一个版本，v4-v5 完全不同的"芬切琪"/"兰登" 路线
- `亚瑟·邓特` 页面：v3 结尾死了，v4 复活到新地球，v5 又死了

curator 的选择是**全部按 PN 卷号分节**（"在第 N 卷中"），不强行 reconcile。这是与 lingao 处理"跨卷重复"的根本不同：lingao 是同一虚构世界里的重复事件（要去重），hitchhiker 是同一角色在不同卷里**故意被作者推翻**的设定（必须保留所有版本）。

### 1.7 类型边界滑动：species ↔ organization ↔ person

LAW.md §四 明确：
> `organization` 仅指**人造机构**。物种性集体（沃贡人作为种族）属 `species`。

实际操作里，butler 仍频繁把：
- 「沃贡人」当 organization（其实是 species）
- 「银河帝国政府」当 person/concept（其实是 organization）
- 「赞法德」当 organization（其实是 person）

每次触发都需要 EVV5 复审手动 merge 或改 type（commit `fac841b9` 地球人/芬妮、commit `76dad231` 深思关机→深思答案揭示）。

### 1.8 主页 frontmatter YAML 多行污染

用户 01:26 报告（35b04058）：
> http://localhost:4242/#%E9%93%B6%E6%B2%B3%E5%B8%9D%E5%9B%BD%E6%94%BF%E5%BA%9C 格式错误，**---后面少换行 ---id: "银河帝国政府"**
> type: organization
> label: "银河帝国政府"
> aliases: ["Galactic Empire Government", "银河政府", "帝国政府", "银河系政府"]
> description: '《指南》宇宙中的银河级行政机构，总统为赞法德·毕博布鲁克斯'
> ...
> 检查所有类似的

LAW.md §八 早就规定 `description` 含冒号/书名号必须 `''` 加引号——但 butler 在自动建页时把 `---` 与 `id:` 写在同一行，整个 frontmatter 退化为 `type=unknown`。这与 buffett/munger 看似相同（YAML 跨行污染）但根因不同：

- buffett：`description` 含中英文冒号→ YAML 解析失败
- hitchhiker：butler 漏写换行符 → frontmatter 边界混乱

**机器化检查**：所有 `id:` 必须在独立行，不与 `---` 同行。

### 1.9 redirect 分桶错误：去重产物自身的桶错

commit `87ccf8ce`（2026-05-30 09:51）："fix: 18 个 redirect 文件错误地放在 pages/ 顶层 -> 正确 bucket"。

`redirect` 类型是 dedup/merge 浪潮（5-30 上午 5+ commit）的副产物：把"深思关机"重定向到"深思答案揭示"。butler 走的不是 `add_page.py`（会算 page_bucket），而是直接 Write `pages/深思关机.md`，结果 18 个 redirect 全部漂在 pages/ 根目录。

这是 RFC-0003 分桶规范的延伸——redirect 文件创建路径**同样**需要 page_bucket()，而 butler 的 dedup 子流程绕过了 add_page.py。

### 1.10 publish 管道残缺：wrapper 模式静默丢功能

RFC-0004 暴露的 hitchhiker 特殊问题：BIRTH.spec.md §0-D 在 RFC-investor-0028 之后把 publish.sh 从"复制 template"改成"wrapper 委托 `$MEMEX_ROOT/wiki/scripts/publish.sh`"。但上游脚本只做 2 件事（重建注册表 + 知识快照），缺少：

| 缺失步骤 | ggs 有？ | hitchhiker 有？ |
|---|---|---|
| FTS 全文索引 | ✓ | ✗ |
| 修订历史记录 | ✓ | ✗ |
| 反向引用索引 backlinks.json | ✓ | ✗ |
| `--push` subtree push | ✓ | ✗ |

后果：hitchhiker 每次"发布"后线上 FTS 过时、history 空白、backlinks 为空。用户 23:50 "push不对，两个push" + "birth里是怎么生成 publish.sh的" + "那ggs的publish是怎么在birth中生成的" 三连追问就是定位这个。RFC-0004 把 publish.sh 恢复为模板复制模式，并把上游的"统一管道"补全到 ggs 等价。

---

## 2. 典型 case study

### 2.1 巴别鱼 PN 引用格式错误（双重错位）

时间：2026-05-30T00:39:43，用户原话：
> http://localhost:4242/#%E5%B7%B4%E5%88%AB%E9%B1%BC PN引用格式错误 [001-006-019]

诊断过程：
1. 页面正文有 `> ...巴别鱼是宇宙中最离奇的生物... [001-006-019]`
2. 错位 1：`[ ]` 半角方括号是 LAW §三 章节页**段首锚点**格式，行内引注必须用全角 `（ ）`
3. 错位 2：PN 写在 `> ` blockquote **中间**，应放在 quote 的最后一行末尾
4. 错位 3：blockquote 收尾后没空行，下一段渲染粘连

00:41–00:48 用户连续三条修正全部三处。该单页问题立即扩散到全 wiki 6 个今日新建页（commit `49075fdc` / `faabff93` / `5511db4e`，2026-05-30 08:40–08:48 集中修复）。

### 2.2 普拉克页 `（003-Z01-XXX）` 全部不被识别

时间：2026-05-30 08:48 RFC-0007 起草。
诊断过程：
1. `普拉克` 页面正文有 17 处 `（003-Z01-XXX）` 引注
2. `build_registry.py` 统计 `pn_count = 0` ——明显与肉眼可见矛盾
3. 顺藤摸瓜：`pn_patterns.py` 的 `PP = r'\d{3,4}'` 不匹配 `Z01`
4. 横向扫：19 个 entries `pn_count=0`，rebuild 后只剩 5 个真无 PN——前 14 个都是字母章节漏数
5. 修复：`PP = r'[A-Z]?\d{2,4}'` 一行改完
6. 本地 wrapper 立即覆盖；同时提 RFC-0007 (`memex#215`) 上游

这是 hitchhiker 独有的「字母前缀章节」问题在工具链上的连锁影响——附录/前言/尾声共 23 章，每章数十至上百段，总影响 ~7% PN 流量。前六本无此情况。

### 2.3 EVV5 大复审：单日删除 24 个虚构页

时间：2026-05-30 08:29–08:37，commit `595f4f1d` "-16 虚构页"、commit `521d1fce` "-8 虚构页"。

诊断锚：
- 用户 01:10 [47a1cd4d]：「才97词条，不可能基本覆盖」
- 用户 01:29 [35b04058]：手工抛出真正缺的：「C — 缺失概念/事件 - 超空间 (x23) - 时间旅行 (x18) - 萨考皮利亚 (x3) - 口信揭示 - 黄金之心号被盗」

这两条对话点出"butler 建了一堆 LLM 自以为该有的页面，但真正高 corpus 命中的概念反而没建"——LLM 的先验认知与 corpus 实际频次脱钩。EVV5 复审用 `data/pn-source.json` 命中数 × `corpus_search.py` 双重验证每页：
- 0 命中且 PN 引注全失效 → 删除
- 低命中但情节合理 → 改 redirect 或 stub
- 高命中漏建 → 立即 NEW1

24 个被删的虚构页平均 PN 引注 0–1 处、blockquote 0 处、Wikilink 出度 1–2 个、入度 0——典型 LLM 凭记忆造的"看似饱满实则空洞"页面。

### 2.4 译名漂移 137:0 的统计悬崖（福特·普里弗特 vs 大老爷）

时间：2026-05-30 09:57，commit `2494728f`。

诊断过程：
1. butler 给 `福特·普里弗特` 页 enrich 时找 corpus blockquote 几乎 0 hit
2. 反查：corpus 实际用「大老爷」**137 次**
3. 不是漏译——是「Ford Prefect」中译本采用"老爷"梗（英文戏仿 Ford Cortina 车型名，中译换成戏仿英国老式中国人称谓）
4. 类似：`不可能性驱动` 22 hit ← `不可能性引擎`，`玛格拉西亚` 34 hit ← `玛格里西亚`

**决策**（translation-drift.md）：
- 不批量改 label（牵连 187+ 页 wikilink）
- 新建 page 时优先 corpus 译名
- 所有 corpus 译名进 aliases，靠 `alias_index` 双向路由

**功能验证**：赞法德页 59 backlinks ✓，无任何死链——alias_index 双向路由完整。

### 2.5 分桶规范缺陷三连击（RFC-0003）

时间：2026-05-28 10:13，用户单条「/why docs/wiki/pages/ 分桶不是两个字符」触发的连锁修复。

诊断过程：
1. 实地清点：191 章节页全部在 hex 桶（`e690/` 等）+ 39 实体词条全部在单字符桶（`a/` `b/`）
2. 三个独立缺陷：
   - **RC1**：BIRTH.md Phase 4-A 没要求 `build_chapter_pages.py` 用 `page_bucket()`——本地自建 `def bucket(): return pid.encode('utf-8')[:2].hex()` 输出 4 字符 hex
   - **RC2**：BIRTH.md Phase 5-B 铁律只防"读路径"（不能 `pid[:2]`），不防"写路径"（butler Write `pages/a/X.md`）
   - **RC3**：`lint_bucket_structure.py --fix` 在各 Phase **启动时**检查，但本 Phase 内部新建桶的步骤在启动**之后**，覆盖不到
3. 修复：BIRTH.spec.md 三处加约束 + ADM4-commit 加 pre-commit 桶检查 + butler 禁止 Write/Edit 直写 pages/

这是 hitchhiker 首个 RFC，撞出来的是**通用模板的设计盲区**——前 6 个 wiki 都没暴露过，因为它们要么不用 butler 自动建页，要么章节生成器先于 page_bucket 设计完成。

---

## 3. 质量判断的依据（英文科幻 + 喜剧 + 五部曲）

### 3.1 虚构内部一致性（不是宇宙物理一致性）

亚当斯的"反讽元一致性"意味着：
- 同一角色不同卷的版本都正确，必须按 VVV 分节并列
- 「基本无害」式 retcon 是叙事装置，不是 bug——禁止 wiki 编辑"统一"它
- 数字 42、Don't Panic、毛巾 等 meme 在多卷反复出现，page 引用 PN 必须遍历五卷

### 3.2 喜剧文风保真：「亚当斯式 X = 家居英国式 Y」

每页 enrich 必须保留亚当斯反讽语气：
- 沃贡诗 = 家居英国式糟糕官僚演讲
- 巴别鱼 = 家居英国式万能翻译耳塞
- 毛巾 = 家居英国式万能户外装备
- 灰烬杯 = 家居英国式 cricket 文化的宇宙级化

丢了这层映射，页面退化成 wiki-style 干瘪"科幻设定百科"——失去 hitchhiker 类型的核心价值。

### 3.3 PN 引注 ≥5 处（双轨）

EVV5 复审标准：
- **段落级**：从 `data/pn-source.json` 找 ≥5 处不同 PN
- **句子级**：每个 blockquote 至少 1 个 `（VVV-NNN-PPP）` 全角全段引注
- PN 必须在 quote 末尾，不能在中间
- blockquote 后必有空行

PN 引注 0 处 + 结构看似完整 = LLM 幻觉，必删。

### 3.4 类型边界：人造 vs 生物 / 手持 vs 系统

LAW §四 三条边界规则是 hitchhiker QC 的硬约束：
- 物种性集体 → species（不是 organization）
- 手持简单物件 → artifact（不是 technology）
- 个体智慧种 → person（不是 species——只有个体才 person）

### 3.5 译名 alias 双向：corpus 译名优先

新建 person/place/species 时，**优先用 corpus 中文译名作 label**，把 wiki 早期"原名直译"放进 aliases（如有冲突）。这与前 6 个 wiki 反过来——它们 label 优先用"标准译名"，corpus 用法进 aliases。

---

## 4. 新人 curator 检查清单

### 4.1 起步阶段（Phase 0-3）

- [ ] 与 LLM 对齐："这是中译本，corpus 译名可能与 LLM 训练时的'标准译名'**完全不同**——一切以 corpus 为准"
- [ ] 在 LAW.md §四 明确写出三条类型边界（生物 vs 人造 / 手持 vs 系统 / 个体 vs 集体）
- [ ] PN 格式登记字母前缀章节（A0x/P0x/Z0x），并验证 `pn_patterns.py` 是否兼容
- [ ] 首日建立 `local/memory/translation-drift.md`（即使为空），约定双轨译名容忍政策

### 4.2 Pilot 阶段（Phase 9）

- [ ] concept 类型必须 Pilot 全程检视 PN 引注获取（boot_summary：4/5 页全无 PN 是 hitchhiker 的核心翻车点）
- [ ] 用 `data/pn-source.json` 命中数倒排，**先建命中高、wiki 没有**的页，不要先建 LLM 觉得"该有"的
- [ ] 每页 ≥5 PN + ≥3 blockquote + blockquote 后必空行 + PN 在 quote 末尾全角

### 4.3 Growth 阶段（Butler 自治）

- [ ] EVV5 大复审至少每 50 轮一次（hitchhiker 在 R52-R63 切除 24 页）
- [ ] DUP merge 时走 `add_page.py --redirect`，不要 butler 直写 redirect 到 pages/ 顶层
- [ ] 「亚当斯式 X = 家居英国式 Y」是 enrich 风格保真锚——丢了它就不是 hitchhiker 风格
- [ ] 五部曲跨卷 retcon 一律按 VVV 分节并列，不强行 reconcile

### 4.4 发布阶段

- [ ] 验证 publish.sh 实际跑了 FTS / history / backlinks（RFC-0004 教训：wrapper 委托可能静默丢功能）
- [ ] subtree push gh-pages 而不是只 push main

---

## 5. 给 QC agent 的可机器化检查

### 5.1 PN 格式与位置

```python
# 实体页正文行内 PN 必须全角圆括号
ENTITY_INLINE_PN = re.compile(r'（\d{3}-[A-Z]?\d{2,4}-\d{3}）')

# 实体页中禁止出现半角方括号 PN（除非在 ```代码块``` 中）
FORBIDDEN_IN_ENTITY = re.compile(r'\[\d{3}-[A-Z]?\d{2,4}-\d{3}\]')

# blockquote 中 PN 必须在最后一行末尾
def check_pn_at_blockquote_end(text):
    blocks = re.findall(r'(>[^\n]*\n(?:>[^\n]*\n)*)', text)
    for blk in blocks:
        lines = [l for l in blk.strip().split('\n') if l.startswith('>')]
        if not lines: continue
        last = lines[-1].rstrip()
        if ENTITY_INLINE_PN.search('\n'.join(lines[:-1])):
            yield f"PN appears in middle of blockquote, must be at end: {blk[:60]}"
        if not ENTITY_INLINE_PN.search(last) and ENTITY_INLINE_PN.search(blk):
            yield f"PN not at last line of blockquote: {blk[:60]}"

# blockquote 后必须空行
def check_blockquote_blank_line(text):
    lines = text.split('\n')
    for i, l in enumerate(lines[:-1]):
        if l.startswith('>') and i+1 < len(lines):
            nxt = lines[i+1]
            if not nxt.startswith('>') and nxt.strip():
                yield f"line {i+1}: blockquote must be followed by blank line"
```

### 5.2 字母前缀章节兼容（RFC-0007 backport）

```python
# 必须用这个 PP 而不是 r'\d{3,4}'
PP = r'[A-Z]?\d{2,4}'
RE_PN_FULL = re.compile(rf'（{VOL}-{PP}(?:-{PP})?）')
```

### 5.3 LLM 幻觉检测（EVV5 核心）

```python
def detect_llm_hallucination(page_meta, pn_source_index, sentence_index):
    """虚构页特征：结构完整 + PN 引注失效"""
    pn_count = page_meta['pn_count']
    blockquote_count = page_meta['blockquote_count']
    body_len = page_meta['body_len']
    
    flags = []
    if pn_count == 0 and body_len > 1500:
        flags.append('STRUCTURE_WITHOUT_CITATION')
    if blockquote_count == 0 and body_len > 1500:
        flags.append('NO_PRIMARY_SOURCE')
    
    # 实际验证每个 PN 在 sentence_index 中存在（RFC-0006 fix）
    for pn in page_meta['pn_refs']:
        parts = pn.split('-')
        nnn = '-'.join(parts[:2]) if len(parts) == 3 else parts[0]
        entries = sentence_index.get(nnn, [])
        if len(parts) == 3:
            if not any(e.get('sid','').startswith(pn + '-') for e in entries):
                flags.append(f'PN_NOT_IN_SOURCE:{pn}')
        else:
            if not any(e.get('pn') == pn for e in entries):
                flags.append(f'PN_NOT_IN_SOURCE:{pn}')
    
    # corpus 命中数：用 page 的 label + aliases 在 pn-source.json 检索
    hit_count = sum(pn_source_index.get(alias, 0) 
                    for alias in page_meta['aliases'] + [page_meta['label']])
    if hit_count == 0:
        flags.append('ZERO_CORPUS_HIT')
    
    return flags  # 任何 flag 都需要人工 EVV5 复审
```

### 5.4 类型边界字典（hitchhiker 特有）

```python
TYPE_BOUNDARY = {
    # species 必须含的关键词
    'species_signal': ['人', '族', '族人', '生物', '种族', '动物', '鱼', '龙'],
    # organization 必须是人造（含 政府/公司/乐队/委员会/署/局）
    'org_signal': ['政府', '公司', '乐队', '委员会', '出版社', '协会', '军', '署', '局', '院'],
    # artifact 是可手持单体
    'artifact_signal': ['毛巾', '杯', '书', '帽', '剑', '枪', '袋', '盒', '钥匙'],
    # technology 是系统装置
    'tech_signal': ['网络', '系统', '驱动', '引擎', '计算机', '装置', '炸弹'],
}

def check_type_boundary(label, frontmatter_type):
    label_l = label.lower()
    if frontmatter_type == 'organization':
        if any(s in label for s in TYPE_BOUNDARY['species_signal']) \
           and not any(s in label for s in TYPE_BOUNDARY['org_signal']):
            yield 'TYPE_BOUNDARY: 物种性集体应为 species 而非 organization'
    if frontmatter_type == 'species':
        if '·' in label and label.count('·') == 1:  # 双名格式
            yield 'TYPE_BOUNDARY: 个体双名可能应为 person 而非 species'
```

### 5.5 跨卷 retcon 节标记

```python
# 实体页若在多个 VVV 都有 PN，必须按 VVV 分节
def check_cross_volume_retcon(page_text, pn_refs):
    volumes = set(pn.split('-')[0] for pn in pn_refs)
    if len(volumes) >= 3:
        # 检查是否按"在第N卷中"或"## VVV"分节
        if not re.search(r'^##\s+(第[一二三四五]卷|001|002|003|004|005)', page_text, re.M):
            yield f'CROSS_VOLUME_NO_SECTION: 页面横跨 {len(volumes)} 卷但未按卷分节'
```

### 5.6 frontmatter 边界

```python
def check_frontmatter_boundary(text):
    # --- 与 id: 不能同行
    if re.search(r'^---id:', text, re.M):
        yield 'FRONTMATTER_NO_LINEBREAK: --- 与 id 在同一行'
    # description 含冒号必须 '' 包裹
    for m in re.finditer(r'^description:\s*(.+)$', text, re.M):
        v = m.group(1).strip()
        if re.search(r'[：:]', v) and not (v.startswith("'") or v.startswith('"')):
            yield f'DESC_UNQUOTED_COLON: {v[:40]}'
```

### 5.7 redirect 桶位置

```python
def check_redirect_bucket(filepath, slug):
    expected = page_bucket(slug)
    actual_parent = Path(filepath).parent.name
    if actual_parent == 'pages':
        yield f'REDIRECT_AT_ROOT: {slug} should be in bucket {expected}'
    elif actual_parent != expected:
        yield f'BUCKET_MISMATCH: {slug} in {actual_parent}, expected {expected}'
```

### 5.8 喜剧风格保真（弱启发，仅警告）

```python
ADAMS_STYLE_ANCHORS = ['家居英国式', '反讽', '荒诞', '官僚', '茶', '毛巾', '别慌', '推土机']
def check_adams_style(text, label):
    body = re.sub(r'^---.*?---', '', text, count=1, flags=re.S)
    if len(body) > 8000 and not any(a in body for a in ADAMS_STYLE_ANCHORS):
        yield f'STYLE_DRIFT: 长页面缺少亚当斯式锚词，疑为通用科幻百科风'
```

---

## 6. 本阶段局限

1. **用户介入极少**：全部 28551 行 jsonl 仅 ~25 条诊断型 user 消息，其余全是 `continue` 触发的 1-min 自治 loop。整个 hitchhiker 经验主要是 **butler 自治产出 + 用户事后报错** 的不对称样本——不像 lingao（294 条 user 消息）有那么多对话推理过程可挖。
2. **EVV5 删除依据未完整记录**：24 个被删虚构页只有 commit 计数（-16 / -8），没有页面级 diff 留档；EVV5 评分细则只在 boot_summary.md 一句话："PN 引注缺失（4/5 页面完全缺少）"——下一个类似 wiki 的 QC 复审需要更详细的 deletion log。
3. **五部曲设定漂移仅初步**：只有 `地球` `亚瑟` `翠莉安` 三个核心实体的跨卷处理被显式讨论；五卷里大量次要角色（如 `普拉克` `阿格拉杰`）的跨卷一致性建模没有形成可复用的模板。
4. **「亚当斯式 X = 家居英国式 Y」无系统性 metric**：风格保真完全依赖人类直觉。机器化只能用"锚词词典"做最低限度警告，不能识别"风格走样"。
5. **The Guide 元叙事建模未沉淀 spec**：书中之书的页面架构只有 `605be031` 一次实践，没有形成"如何对待元叙事虚构作品"的通用规范——下一个有"书中之书"的 wiki（如某些科幻奇幻典籍）需要重新摸索。
6. **类型体系冲击未上游**：LAW §四 的 species/artifact/technology/organization 9 类型 + 三条边界规则是 hitchhiker 特有的，没有 RFC 提到 memex 作为可选类型扩展——目前仍是项目内 LAW 私有。
7. **6 个 jsonl session 的极小样本**：12 个 session 仅 10 行以内（多是 `/open` 或单次重启），主要内容集中在 4 个长 session（221b5b48/35b04058/4b448a8c/e78226b9 等）——若有 lingao 那种长讨论 session，可能还能挖出 5-10 个深层模式。

---

## 7. 路径与统计

- **报告路径**：`/home/baojie/work/knowledge/memex/ref/summary/curation-hitchhiker.md`
- **问题类别**：10 类（LLM 幻觉 / PN 格式浪潮 / 字母章节 / 译名漂移 / 元叙事书中之书 / 跨卷 retcon / 类型边界 / YAML 边界 / redirect 桶 / publish 残缺）
- **引用条数**：~25 条用户原话（带 session id + 时间戳）+ ~30 个 commit 哈希
- **与前六篇相比独有问题点**：
  1. **英文原典中译垄断**：corpus 译名 137:0 悬崖式覆盖 wiki 原直译 label（前六本无中译外文典 hitchhiker 此种纯单 epub 中译垄断）
  2. **科幻虚构密度 + LLM 太熟**：首次单日切除 24 个 LLM 幻觉页（前六本未见此规模 EVV5）
  3. **五部曲跨卷反讽 retcon**：核心实体多版本并列、禁止 reconcile（lingao 跨卷是同世界重复事件，性质完全相反）
  4. **喜剧风格保真**：「亚当斯式 X = 家居英国式 Y」是 wiki 类型本质，丢了就不是 hitchhiker
  5. **元叙事「书中之书」**：The Guide 既是 wiki 整体也是 wiki 内 concept，循环避免 + Guide 词条系统作反讽载体
  6. **字母前缀第二段 PN**：A0x/P0x/Z0x 击穿 `\d{3,4}` 正则（RFC-0007）
  7. **生物 vs 人造组织 + 手持 vs 系统装置**：LAW §四 三条类型边界规则
  8. **1-min 自治 loop 模式**：115+ 轮 cron + 用户仅 `continue` 触发——curator/QC agent 角色彻底分离的极端工作流样本
