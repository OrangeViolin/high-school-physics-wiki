# Wiki Curation 经验总结报告 · ai-history

> 基于 2026-05-06 → 05-12 baojie 与 Claude 在 ai-history wiki（尼克《人工智能简史》第 3 版百科）上的对话日志整理。
> 数据来源：`~/.claude/history.jsonl` 中 7 个相关 sessionId（623c100e / dd8852b1 / f015bac8 / 0837587d / 8fe32e50 / fd03adb4 / d12bc1ca / a44eefc2），约 390 条用户原话；ai-history 项目 `~/.claude/projects/-home-baojie-work-knowledge-ai-history/memory/` 下 6 篇 feedback md；项目 `ref/` 下 2 篇预处理工作记录；git log（共 338 个 commit）。
> 与 honglou / tongjian 两篇姐妹报告（curation-honglou.md / curation-tongjian.md）对照阅读。ai-history 是**科技史/科普书**，原文是**OCR 自 PDF 的混合中英文 + 数学公式 + 俄文 + 图片**——问题谱与古典文学（红楼）、文言史书（通鉴）都不同：**主线是「源头清洁」**，curator 的注意力大量耗费在 PDF→MD 的语料预处理而非内容生成。

---

## 0. 项目背景

尼克《人工智能简史》第 3 版（2026 出版）的中文百科 Wiki：

- corpus：`corpus/人工智能简史3版定.md`（OCR 自 PDF，初始 5236 行）+ `corpus/人工智能简史3版定_fixed.txt`（pdf2txt 输出，作校对基准）+ `corpus/images/` 约 500 张图片
- 规模：截至 2026-05-12 已建 1952 个页面 / 597 位人物 / 264 本书 + 90 余篇 reference / 16 个章节 + 前言 3 段 + 参考文献 398 条 + 人名对照 443 条
- 前端：纯静态 SPA，端口 1956（《自然》杂志诞生年 1869 之后的有意义年份；实际取自 `start-all-wikis.sh` 的 `AI简史:1956`，AI 元年）
- 站点：发布到 `site/wiki/`，GitHub Pages
- PN 格式：
  - 章节页段首：`[NNN-PPP]`（同 honglou）
  - 实体页引注：`（NNN-PPP）`
  - **NNN 范围特殊**：`P01–P03` = 前言（第 1/2/3 版各一篇），`001–016` = 正文 16 章，`017` = 参考文献，`018` = 人名对照
- butler：在 8fe32e50 会话里**首次设计**（2026-05-11），借鉴 honglou/tongjian 的角色分工，本地化到 `local/`
- 前端：从 honglou fork 而来，11 个 JS 模块全继承；项目主线是「**原子动作系统整理 + JS 插件化**」（见 project_mainline.md）

时间线：

| 日期 | 事件 |
|---|---|
| 05-06 晚 | 项目立项（623c100e 首句"现在借鉴之前的 honglou wiki，我们把人工智能简史变成 wiki"），第一晚踩坑「未先把 PDF 转 MD 就开始建词条」 |
| 05-07 → 05-08 | **十轮 PDF→MD 全文预处理**（lint / OCR 校对 / 分段 / 标题层级 / Caption / 代码块 / 公式 / 图像旋转 / 表格 / 三遍独立校对 / 标点 / 英文 / 俄文）|
| 05-08 19:13 → 22:04 | 章节页生成 + Butler/PN 系统搭建 + **第 1 章首次分配 PN** |
| 05-09 | 第 1–16 章 + 前言 + 参考文献 + 人名表全量 PN 分配（17:42 的 commit `cf706906`）|
| 05-11 | Butler 永续 loop 启动；sentence_index wikify 误标事故；reference 分 book/paper；进阶阅读指南；book 封面采集（IMG2 原子动作）|
| 05-12 | 玻尔→玻尔兹曼错链事故；HTML→ML 误标；图灵奖→图灵误标（启动 /why lint） |

本报告覆盖范围正好是 **wiki 从 0 到 1 的冷启动期** + **butler 初次出场的第一周事故期**。honglou 报告覆盖的是"成熟期第二次大爆雷"，tongjian 是"批量推进期 + PN 反思方法论诞生"——ai-history 是**婴儿期**，所有问题都是头一回，没有继承到位的工具链。

---

## 1. curator 的眼睛——常见质量问题分类

每一类给 typical symptom → baojie 如何嗅出（带原话 + history.jsonl 时间戳 + sessionId）→ 根因 → 修复 → 可否机器化。

### 1.1 工序错误：PDF→MD 预处理在建词条之前（立项之夜的奠基教训）

**症状**：项目第一晚 Claude 上手就抄 honglou 的 wiki skill 开始建词条，完全跳过「PDF 转 MD + 清理」这一步。

**baojie 触发**（623c100e，2026-05-06 20:51）：

> "你在工序上犯了错误，你没有重新复制整个管线的 skill。也没有先把 pdf 转化为清理过有正确段落的 md，就开始了操作。请记录这个错误到 docs/"

紧接着 20:51:46："你已经建立的页面都删除，历史也删除"——**整盘清零重来**。

随后定下正确的 4 步工序：

1. Step0：PDF 提取（ppx/pdf2txt 双路径）
2. Step1：清理（删 CMYK 标记、页眉页脚、合并断行）
3. Step2：分章
4. Step3：建 wiki 词条

并在 05-06 20:38 强调（原话 `AI简史遇到的新挑战是 1 原文是pdf要先转化成文本并清理 2 原文有图像和公式，不像之前处理的都是纯文字。请记录我们移植skill和程序框架到这个wiki的全过程`）——AI 简史是第一个**非纯文本**语料的 wiki，必须沉淀新 skill。

**沉淀**：`docs/工序错误记录.md` + `skills/SKILL_PDF校勘流程.md`。

**可机器化**：不能。这是**项目立项检查清单**层面的问题——QC agent 应在 boot 阶段强制确认「corpus 是否已通过 PDF→MD 清洁阶段」，未通过则禁止建词条。

**与前两篇对比**：honglou/tongjian 的语料从一开始就是干净的 txt，没有这个阶段。ai-history 揭示了一个新维度：**当语料源头不洁时，"修辞洁癖"和"颗粒度纪律"全部失效**——必须先把上游打扫干净。

---

### 1.2 OCR 形近字错误（科技史专有）

**症状**：ppx/OCR 从 PDF 抽出的中文有大量形近字误识。

**典型错例**（来自 `PN分配前预处理工作记录.md` 第二轮，共 27 处）：

| 错 | 对 | 类型 |
|---|---|---|
| 三拨**几**人 | **儿** | 几/儿 |
| 比他们**伫**大 | **仨** | 伫/仨 |
| **录人**的冯诺伊曼 | **录入** | 人/入 |
| 一**带**逻辑学家 | **帮** | 带/帮 |
| **溯**一博 / **测**一博（10 处） | **渕**一博 | 五代机章人名 |
| 罗素**逐**把 | **遂** | 逐/遂 |
| 两卷本的**自信** | **自传** | 信/传 |
| 词嵌**人** | **入** | 人/入 |
| 黄**土**杰 | **士**杰 | 围棋人名 |
| 乔姆斯基**盾**保镖 | **雇** | 盾/雇 |
| 记者**组**曼 | **纽**曼 | 组/纽 |
| 红**楼**锥体 | **棱**锥体 | 楼/棱 |
| 故意**悉**心纽厄尔 | **恶**心 | 悉/恶（独立第二轮发现）|

**baojie 嗅探**（dd8852b1，2026-05-08 03:43）：

> "录人的冯诺伊曼 有没有错误"

——一句话点出一个 OCR 误字。Claude 立即扫描全文做替换。

类似精打模式（dd8852b1，2026-05-08 12:34）：

> "人工智能简史3版定_fixed.txt 是从 pdf 转的 text，文字可能对，排版可能会错。请用这个版本校对 md 版本，md 版本是 OCR 的，可能有识别错误"

定下**双路径互校**策略：TXT 路径文字准、MD 路径排版准；以 TXT 字符校对 MD 字符，以 MD 段落留作最终结构。

**根因**：扫描书 OCR 在中文形近字（带"人入"、"几儿"、"组纽"、"楼棱"）和稀有人名（渕一博、黄士杰、纽曼）上失败率高。前者靠词典 + 上下文，后者靠**外部知识源比对**。

**修复**：以 `_fixed.txt` 为基准，写 Python 脚本 grep MD 中疑似形近字位置，人工对照 TXT 校正。

**可机器化**：中等。
- L0：自带 OCR 形近字字典（如「楼/棱」「土/士」「悉/恶」），跑两路文本差异。
- L1：人名表（书内 443 条已有）做白名单——"黄土杰"在白名单外 + "黄士杰"在白名单内 → 报警。
- L2：上下文语义判定（"为本书的录人/录入"哪个通？）需要 LLM。

**与前两篇对比**：honglou/tongjian 的原文是手工录入的简体/繁体经典，没有 OCR 噪声层。**这是 ai-history 类科普书最大的成本中心之一**。

---

### 1.3 错误分段（PDF 分页符变空行型）

**症状**：PDF 转 MD 时，原文段落被物理分页截断，转换器把分页位置变成空行，导致一段被切成两段。

**baojie 嗅出**多个 case，每个都直接给原文 + 一句话归纳模式：

dd8852b1，2026-05-08 12:34：

> "麦克达克（Pamela McCorduck）曾是费根鲍姆（Edward Albert\n\nFeigenbaum）的御用作家，她 1979 年写的 Machines Who Think（《会思考的机器》）一书 —— 这种是错误的分段，请反思更多这种"

注意三件事：(1) 给出**完整原文**让 Claude 定位；(2) `\n\n` 在英文姓名中间——"括号内英文名被跨段拆分"；(3) "**请反思更多这种**"——要求 Claude 从一个例子归纳模式去扫全文。

12:35 立刻递进：

> "有意思的是，塔尔斯基对机器定理\n\n证明的结果不感兴趣。—— 这也是典型分段错误。**特征是一行的最后没有任何标点符号**。"

一句话总结判定准则：**前一行末无标点 + 后一行不大写不空行 = 错误分段**。这成了断行 lint 的核心 regex。

再补两类：

> "逗号作为末尾的段落也是错误段落"（12:36）
> "这个是例外，是诗歌，应该逗号句号换行，但是不要分段"（12:37）

**修复**：Python 脚本批量识别三类模式（共约 220 处）：

| 模式 | 数量 | 例 |
|---|---|---|
| 括号内英文名跨段 | 22 处 | `费根鲍姆（Edward Albert\n\nFeigenbaum）` |
| 行尾逗号后分段 | 23 处 | `…经过修订，\n\n我把它们…` |
| 行尾无标点后分段 | 约 150 处 | PDF 物理分页 |

并加例外规则：诗歌每行末逗号 / 句号但保持单段。

**PN 分配阶段又发现新一类**——「跨页假分段」（pn-chapter-logs.md §第 5 章 005-092/093）：

dd8852b1，2026-05-08 15:08（5 章 PN）：

> "005-092-005-093 应该是一段，这是原文在 pdf 不同页所带来的跨页分段错误。这种应该处理修复？"

接受后随即（15:09）："处理，并且**总结修复这种类错误的方法**"——把单 case 升格为通用 SOP。

**可机器化**：高。
- L0：`(^[^\n]+[^、-．\.\?！。，；：])\n\n([^一-鿿\(A-Z])` 这类正则，但易误报诗歌、代码、目录。
- 必要豁免：诗歌段（每行 4-7 字、句号节奏）、代码块、目录列表、blockquote。

**与前两篇对比**：tongjian 没有这层——文言古书是单文件人工录入。这是**搜索式 PDF（searchable PDF）** 独有的语料污染。

---

### 1.4 公式 OCR 错误（科学书特有，本报告独有）

**症状**：数学/逻辑公式被 OCR 当普通字符识别，符号全错。

**典型表**（来自 `pn-chapter-logs.md` 第 2-5 章公式修复记录）：

| 章 | 行 | 错 | 对 |
|---|---|---|---|
| 第 2 章 | 423 | `∃[Exist…]` 上标包裹 | `\( \exists \)` |
| 第 2 章 | 455 | `卡` | `\vdash`（断定符 ⊢）|
| 第 2 章 | 455 | `⊇` | `\supset`（蕴含 ⊃）|
| 第 2 章 | 455 顺序 | `∗11.26. ⊢.:` | `∗11.26. ⊢:.`（Principia Mathematica 标点）|
| 第 2 章 | 467 | `存在量词 3` | `存在量词 \( \exists \)` |
| 第 2 章 | 529/537 | `\lnot` | `\sim` |
| 第 2 章 | 537 | `\lor` | `\|` |
| 第 2 章 | 541 | `\( ^{\S} \)` | `$`（美元符号） |
| 第 3 章 | 834 | `\text{\&}` | `\wedge` |
| 第 4 章 | 1053 | `\mathbf{\&}` × 3 | `\wedge`（Prolog 合取）|

**baojie 嗅探**（dd8852b1，2026-05-09 02:51）：

> "∗11.26. 卡.:(∃x):(y):Φ(x,y):⊇:(y):(∃x):Φ(x,y) [Image #26] 有公式识别错误"

**给图、给原文 + 行号 + 让 Claude 自己解码**。03:03：

> "原书的公式，是图片吗？需要逐一检查 ocr 是不是正确"
> "要和 pdf 里的比较"
> "pdf 的 35 页开始"

→ Claude 启动「逐公式 vs PDF 原图人眼对照」工作流，第 2 章修完。然后 baojie 03:10：

> "**全章再检查一遍表达式**"

要求闭环——不只是修当前那个，整章扫一遍。

**判断难点**（dd8852b1，2026-05-09 03:43）：

> "大前提和小前提： ( (\forall x)\operatorname{Man}(x)\supset\operatorname{Mortal}(x)&\operatorname{Man}(\operatorname{Socrates}) ) 没有渲染"

Claude 第一次尝试 `\text{\&}` 不行（HTML 转义），第二次改 `\wedge` 解决。**HTML 转义 vs LaTeX 渲染**是个反复踩的坑。

**修复 SOP**（沉淀到 PN 操作规范 §7.3 / pn-chapter-logs.md）：

- KaTeX `\begin{aligned}` 中的 `&` 是对齐符，**别动**
- 文字 `&` 必须 `\wedge` 替代（HTML 转义会破坏）
- `\lnot` → `\sim`（书的风格统一）
- `\supseteq` → `\supset`（蕴含统一）
- 历史符号（`Principia Mathematica` 的 `⊢:.`）按原书排列，不能简化

**可机器化**：低-中。LaTeX 语法校验可以查括号配对、命令名合法性；但「这个符号该是 ⊃ 还是 ⊇」需要 PDF 原图对照，必须人工。

**与前两篇对比**：完全独有。honglou/tongjian 没有公式。**这是 STEM 类语料 wiki 的新工序**。

---

### 1.5 同名科学家混淆（玻尔 vs 玻尔兹曼——已知案例 + 推广 SOP）

**典型案例**（来自 `fix_bohr_boltzmann.md`）：

> 玻尔（Niels Bohr，1885–1962）：丹麦物理学家、量子力学哥本哈根学派、玻尔原子模型
> 玻尔兹曼（Ludwig Boltzmann，1844–1906）：奥地利物理学家、统计力学、玻尔兹曼机以其命名
>
> Why：butler 错误地把「玻尔」设为「玻尔兹曼」的重定向页，导致惠勒、朗道等页面中指向尼尔斯·玻尔的 `[[玻尔]]` 链接错跳。

**baojie 触发**（d12bc1ca，2026-05-12 03:26）：

> "波尔这个不能重定向到玻尔兹曼，这个页面就不要建立，也不要链接。**记住**"

「记住」二字落到 memory feedback 里。

**推广为 SOP（推断本周潜在/未来同类）**：

ai-history 含数百位中外科学家，已知/疑似同名混淆候选清单：

| 中文 | 实指 | 易混 |
|---|---|---|
| 玻尔 | Niels Bohr | 玻尔兹曼（Boltzmann）|
| 图灵 | Alan Turing | 图灵奖（Turing Award，一个奖项）|
| 香农 | Claude Shannon | 与"申农"译名冲突；以及与控制论的香农定理 |
| 麦卡锡 | John McCarthy | 麦卡洛克（McCulloch，神经元先驱）|
| 麦克达克 | Pamela McCorduck | 麦卡洛克 |
| 维纳 | Norbert Wiener | 与"维涅"等译名冲突 |
| 明斯基 | Marvin Minsky | 与"明斯基机"（指南面）|
| 罗森布拉特 | Frank Rosenblatt | 与"罗森布鲁姆"（Paul Rosenbloom）|
| 米德 | Carver Mead | 与"米塔"等 |
| 赫克-尼尔森 | Robert Hecht-Nielsen | 与"赫布"|
| 王浩 | Wang Hao | 与多个同名（围棋手、医生）|
| 韩丁 / 寒春 | William Hinton / Joan Hinton | 两位真兄妹关系，但和「辛顿」（Geoffrey Hinton）易混 |
| 辛顿 | Geoffrey Hinton | 与韩丁、寒春同英文姓 Hinton |
| 鲁梅尔哈特 | David Rumelhart | 与"鲁宾斯坦"|

**baojie 在 fd03adb4，2026-05-12 01:04 用 /why 工具**专门 lint 同名混淆：

> "HTML（超文本标记语言） 错误标记了 ML /why"
> "图灵奖 不应标注图灵 /why 请系统 lint 类似问题"

→ 启动 QUO7-pn-format-lint 一类的全库 lint 脚本（git log 上多次 `fix: PN 格式自动修复` / `enrichment: ... lint`）。

**可机器化**：高。
- 维护「易混名对」字典 + "出现在不应出现的语境"启发：
  - 「玻尔」出现在统计力学/玻尔兹曼机段落 → 报警
  - 「图灵」出现在「图灵奖」短语整体内 → 应链 `[[图灵奖]]` 而非 `[[图灵]]`
  - 「ML」出现在 HTML 整体内 → 应整体识别为 HTML，不 wikify 子串
- L1：以 frontmatter `born/died` 字段做时代合理性检查（武侯型谬误：链到尚未出生的人）

**与 tongjian 对比**：tongjian 也有同名异人问题（武侯/先主/吴王/田文），但古人重名是**朝代远隔**；ai-history 是**同时代不同领域的同姓**——更难判，要靠领域常识。

---

### 1.6 wikify 边界：只允许在 `pages/*.md`，禁动数据集

**症状**：butler 给 `wiki/data/sentence_index/` 下的句子库做 wikify，把原始语料里的实体也加了 `[[...]]` 标注。**数据集是只读语料/构建产物，被污染会破坏完整性**。

**baojie 触发**（8fe32e50，2026-05-11 17:14）：

> "sentence_index 不应该做标注"

Claude 误解为「不应该出现在标注页面里」。baojie 17:16 立即纠正：

> "**理解错误**！我是说，sentence_index 这个数据集的文本自己不应该被 wikify 标注"

随即 17:17："你写在哪里了？"——确认 feedback 落地位置。17:18："**在 butler 的原子动作里也记录**"——双重备份。17:20：

> "**标注应该只发生在 pages/*.md 上，其他文件都不得 wikify 标注**"

立合同语言。17:22：

> "现在去掉 sentence_index 的里标注，恢复文字状态，但是**不得修改任何原文，不得把标注里的 anchor 文字删掉，不得用 surface 文字替代 anchor 文字**"

——一个回滚指令包含三道安全护栏。

**沉淀**：`feedback_sentence_index.md`：

> wikify（添加 `[[wikilink]]` 标注）**只允许**发生在 `wiki/public/pages/*.md` 上。
> 其他一切文件均不得被 wikify，包括：sentence_index、site/wiki/history/、skills/、BibTeX 引用块、frontmatter 字段值。

**可机器化**：完美。
- 任何 wikify 脚本 / `bulk_wikilink.py` 调用前，必须 assert 目标路径 `startswith wiki/public/pages/`。
- 审查 hook 输出时，若发现其他路径 `*.md` 的 wikilink 增量 → 立即回滚。

**与 honglou 对比**：honglou 没有 `data/sentence_index/` 这种构建产物——其原文就是 `corpus/红楼梦.txt`，单文件好管。ai-history 走「分章 → 句子库 → 索引」三级结构，每级都是衍生品，**必须明确"哪个是源、哪个是衍生"**。

---

### 1.7 wiki 页面必须经脚本写入（绕过 add/edit_page.py 的灾难）

**症状**：Claude 用 Edit/Write 工具直接改 `wiki/public/pages/*.md`。

**baojie 触发**（dd8852b1，2026-05-08 22:55）：

> "你的修改是不是都是通过 edit 做的？**永远禁止直接使用 edit，必须使用 wiki 本身的编辑脚本**。请参考 honglou 和 tongjian"

22:56："你去红楼和三体的 wiki 找找相关规范"——**强制 Claude 自学已有同类规范**。

**沉淀**：`feedback_wiki_page_edit.md`：

> 禁止直接用 Edit 或 Write 工具写 `wiki/public/pages/` 下的任何文件。
>
> Why：edit_page.py 会自动调用 record_revision.py 记录修订历史、build_registry.py 重建注册表，并内置保护（禁止丢失 frontmatter、禁止大幅缩减内容）。直接写文件会绕过这些保护，导致历史记录缺失、注册表过期。
>
> How：`python3 wiki/scripts/add_page.py SLUG - --summary "..."` / `edit_page.py SLUG - --summary "..."`；追加加 `--enrich`；结构重组加 `--allow-shrink`。**批量修改也不例外**——即使用 Python 脚本批量处理，也必须通过 edit_page.py 或在脚本之后立即 record_revision.py 补录历史。漏记历史会导致 recent/history 界面看不到修改。

**可机器化**：完美。grep agent 工具调用日志中 `Edit/Write` 目标路径含 `wiki/public/pages/` 即报警。

**与前两篇对比**：honglou/tongjian 都有这条规则，但 ai-history 在 BIRTH 阶段就栽过这个坑——**没有继承到位**。这是冷启动期的典型问题。

---

### 1.8 Reference 分类（book vs paper，本报告独有）

**症状**：参考文献 398 条混杂书籍、期刊论文、会议论文、arxiv、采访、报纸文章、电影。butler 的 enrich 给所有 reference 统一打 `book` 标签或不分类。

**baojie 触发**（fd03adb4，2026-05-11 22:13）：

> "对类型和标签进行反思 1 reference 中是书籍的，加 book 标签 2 反思所有 wiki pages 的 type，看有没有分类错误的"

22:14 精修标准：

> "reference 要分有 book 标签还是加 paper 标签。**在会议或者期刊发表的，就是 paper**"

**沉淀**：`feedback_paper_tag.md`：

> Reference 页面优先使用 `citation_type` 字段判断 book/paper，其次才看描述关键字。`book` 给书籍（专著、教材、著作），`paper` 给会议/期刊论文。
>
> How：对 type=reference 的页面，优先 citation_type：book→book；article/arxiv/inproceedings/journal→paper。无 citation_type 时看描述是否含期刊/会议名（IEEE, Nature, 学报, 会刊）或专著/教材/出版等关键字。**采访、口述史、电影、报纸文章等不标 paper**。

git log 显示后续工作：
- `4f2a725e feat: 为 264 个 reference 书籍页面添加 book 标签，修正 DFKI 类型(event→organization)`
- `7326b0e3 feat: 326 篇参考文献标注 affiliation`
- `bc3ed742 feat: 补充 93 篇参考文献 affiliation 标注`

**可机器化**：高。
- L0：BibTeX 字段直接映射（`@book`→book；`@article/@inproceedings/@misc`→paper；`@interview/@movie`→无标签）
- L1：描述/title 关键词字典（"出版社"/"教材"/"专著"→book；"Proceedings of"/"Journal of"/"IEEE/ACM"→paper）

**与前两篇对比**：独有。古典文学/史书没有现代学术参考文献体系。

---

### 1.9 标题中错误 wikify（HTML→ML、图灵奖→图灵）

**症状**：bulk_wikilink 把已注册的短词 `[[图灵]]` `[[ML]]` 当成子串无差别匹配，结果：
- `HTML（超文本标记语言）` → `H<a>ML</a>...`（ML 被链到机器学习）
- `图灵奖` → `<a>图灵</a>奖`（图灵被独立链，丢失奖项整体）

**baojie 触发**（fd03adb4，2026-05-12 01:03/04）：

> "HTML（超文本标记语言） 错误标记了 ML"
> "HTML（超文本标记语言） 错误标记了 ML /why"
> "图灵奖 不应标注图灵 /why **请系统 lint 类似问题**"

`/why` skill 触发系统化诊断。01:04:30 紧接："（003-040）。（003-040） 出现一个段落的重复 PN 引用 /why"——一次性派发 3 个 lint 任务。

**修复**：
- `bulk_wikilink.py` 增加「子串匹配前检查整体词」：若候选 anchor 是更长已知词的子串，跳过
- 加 `EXCLUDED_TERMS` 白名单（"ML 在 HTML 内部"、"图灵在图灵奖内部"）
- 新增 `QUO7-pn-format-lint` 原子动作（commit `9d21ef0a`），全库巡检 PN 格式

**可机器化**：高。
- L0：维护「整体词优先」字典：`图灵奖` `图灵机` `图灵完备` `图灵测试` 都注册，匹配时优先长串
- L1：HTML/CSS/AI 等 2-4 字母英文缩写**单独维护**，与中文 wikify 流程隔离

**与前两篇对比**：tongjian 有类似的 `[[琅琊]]王` 应整体 `[[琅琊王]]` 的部分链接问题。**模式同构**：贪心子串匹配是各 wiki 通病，可一并机器化。

---

### 1.10 书名前缀匹配错误（`The fixation of belief` 案例）

**baojie 触发**（fd03adb4，2026-05-12 01:48）：

> "http://localhost:1956/#the-fixation-of-belief 书名匹配错误。**不能只匹配前缀** /why"

英文书名的 wikify 写了"前缀匹配 → 取第一条 hit"逻辑，导致 `The Fixation of Belief` 被错误关联到某本以这几词开头的更长书名。

**修复**：英文文献匹配应**完全匹配 title 字段**（含大小写归一），或对部分匹配走 disambiguation 列表。

**可机器化**：完美。脚本逻辑修一次即可。

---

### 1.11 章节页 type 混乱 / 前言计入 chapter

**症状**：butler 把前言、参考文献、人名表的 type 设为「未知」或随机字符串；目录里也没有这三个非正文页。

**baojie 触发**（dd8852b1，2026-05-08 19:35）：

> "所有章节的 type 都是章节"
> "有 3 个章节的 type 是未知"
> "非正文的序言、参考文献，人名表也要建页面，也 type=章节"

19:48：

> "前言, 参考文献和人名也要加入书的次序"
> "前言，参考文献和人名也算 chapter"

**关键判断**：在 ai-history 的概念里**「非正文页也算 chapter」**——这与文学 wiki（红楼梦 120 回 = 120 个 chapter）完全不同。原因是：

- 前言/参考文献/人名表的 PN 也按 chapter 颗粒度走（P01-P03 / 017-001+ / 018-001+）
- 章节导航需要把它们排进书序，否则读者找不到入口

**修复**：扩展章节构建脚本（commit `7bd3c346` "支持提取非章节页面（前言、参考文献、人名对照）"）+ frontmatter `book_seq` 字段（`b7725def`）。

**可机器化**：中。需要项目级 `chapter` type 白名单 + book_seq 连续性校验。

**与前两篇对比**：honglou 严格 1 回 1 chapter；tongjian 1 卷 1 chapter。ai-history 把「**全书结构性单元**」都视作 chapter——这是科普书/教材类的常见结构。

---

### 1.12 PN 在 P01-P03 的特殊编号

**症状**：前言（第 1/2/3 版各一篇）需要 PN，但 NNN 不能写 000。

**baojie 触发**（dd8852b1，2026-05-08 22:00）：

> "请为第 1 版前言 加 PN 它的 NNN 应该是什么？"
> [Claude 回 P01] "好"
> "为其他前言加 PN"

定下 P01=第 1 版 / P02=第 2 版 / P03=第 3 版前言。后来发现 W6 标注规范里映射写错，专门 commit `70a378d8`：

> "修正 W6 标注规范中前言 PN 前缀映射：P01=第 1 版前言，P03=第 3 版前言"

**可机器化**：完美。NNN 字段允许 `P\d{2}` 或 `\d{3}`，并对 `P01-P03` 维护语义映射。

**与前两篇对比**：独有。古书没有「版次前言」概念。

---

### 1.13 PN 引注格式（重复 PN、半角括号、表格里裸 PN）

**典型问题**（来自 git log `ac8a3844 fix: PN 格式自动修复（逗号分隔/半角括号/表格裸PN/括号内空格）`）：
- `（003-040）。（003-040）` 同段落连续重复 PN 引用
- 半角 `(003-040)` 应改全角 `（003-040）`
- 表格中裸 `003-040` 不带括号
- 括号内空格 `（ 003-040 ）`

**baojie 触发**（fd03adb4，2026-05-12 01:04）：

> "（003-040）。（003-040） 出现一个段落的重复 PN 引用 /why"

8fe32e50，2026-05-11 18:11：

> "http://localhost:1956/#undecidability 这一批加的很多页面引用不规范"
> "应该用 (PPP-NNN) 格式"

注意末句**用户自己把 NNN-PPP 说反了**——这是常见笔误，Claude 应该理解为 NNN-PPP。

**修复**：QUO7 原子动作（`9d21ef0a`）+ 全库格式自动修复（`ac8a3844`）。

**可机器化**：完美。正则全库可清洗。

---

### 1.14 PN 在图像/表格块上的归属（`:::image` `:::table` 语义块）

**症状**：早期 PN 加在图片 caption 行上、导致一个图占两个 PN。

**baojie 触发**（dd8852b1，2026-05-08 20:47）：

> "001-002 没有渲染"
> "001-004 不应该在图像 caption 上。caption 不需要被编号"
> "图和 caption 作为一个整体被编号。如何让 wiki 知道图和 caption 是一体的？"
> "可以把图+caption 定义为 semantic block ？这种 block 需要居中"

→ 引入 `:::image` 语义块，图+caption 合一编一个 PN。22:11：

> "image block 应该有一个自己的 PN"
> "麦卡锡肖像（24-1.png）应该有 PN 后面的都重新排"
> "类似的，以后表格也应该有 PN"
> "设计 `:::table pn=NNN-PPP` 语法"

——一次性扩展到表格 semantic block。22:13：

> "把 PN 编号的关于 image 和 table 的约定写到哪里？**PN 的约定之前是在哪里？**"

baojie 关心**文档归宿**：约定文档应在固定位置，不能散落。最终落到 `docs/PN编号操作规范.md` + `wiki/local/` 插件 CSS/JS。

后续标准化（dd8852b1，2026-05-09 00:18）：

> "从正确语法的角度，要不要有空格"
> "在规范里明确要求区块在 ::: 后有空格"

→ 项目 CLAUDE.md 写明：「`:::` 块前必须空行」否则 markdown-it 渲染失败。

**可机器化**：完美。`:::image` 块结构 + PN 字段校验。

---

### 1.15 数据集 wikilink 时的「anchor 文字」陷阱

**症状**：butler 对 sentence_index 做 wikify 后，用户要求回滚。Claude 第一反应是直接删 `[[anchor|surface]]` 中的 `[[ |]]` 包裹，但**保留 surface 形式**，结果 anchor 原文字丢失。

**baojie 触发**（8fe32e50，2026-05-11 17:22）：

> "现在去掉 sentence_index 的里标注，恢复文字状态，但是**不得修改任何原文，不得把标注里的 anchor 文字删掉，不得用 surface 文字替代 anchor 文字**"

——一句话三个否定，把 Claude 容易踩的三种错误全部钉死：

1. 不许改原文
2. 不许丢 anchor（即 `[[图灵|阿兰·图灵]]` 中的 "图灵"）
3. 不许 surface 替代 anchor（不能简化为 "阿兰·图灵"）

正确做法：`[[anchor|surface]]` → `anchor`（保留 anchor 原字）；`[[anchor]]` → `anchor`。

**可机器化**：完美。回滚 wikify 应有标准的 unwikify 函数。

---

### 1.16 butler 设计：通用 vs 项目特定 + 入口路径

**症状**：Claude 把 butler 的人物角色 / 项目特定行为写在 `skills/butler/SKILL.md` 主体里。

**baojie 触发**（8fe32e50，2026-05-11 10:31）：

> "butler 的人物角色设计，应该在 butler 的 local 中，也参考前面几个 wiki 的人物分工"

10:35 / 10:36 连续四句：

> "./claude 下可以没有这个乱扯人、"
> "./claude 下可以没有这个 launcher, launcher 放在 CLAUDE.md"
> "butler 本身的设计应该是通用的，所有和具体 wiki 有关的内容必须放在 local"

**规则**：通用 skill 走仓库共享，项目特定走 `local/`。CLAUDE.md 是 launcher 入口（baojie 11:34："butler 的入口定义在 CLAUDE.md"）。

10:43 还有一个 meta 问题：

> "**那为什么我 call /butler 你不知道**"
> "skill 的 launcher 只能在 ./claude 下面吗"

——Claude/skill 工具的发现机制混乱，必须在 SKILL.md 顶部明确 launcher。

**可机器化**：低（属于项目结构约定）。但 boot/grow QC agent 应检查：butler skill 内是否含项目特定字符串（角色名、PN 范围）→ 应迁出到 `local/`。

---

### 1.17 错误 PN 引用 case（butler enrich 阶段产生）

**baojie 用 /why 工具检查 PN 引用**（8fe32e50，2026-05-11 14:24）：

> "/why （006-062，006-065）再次出现了错误的 PN 引用"
> "（002-035，002-037，002-038，002-060）"

butler 在 enrich 时引用了**不存在或错位**的 PN（因为 PN 分配过程中出现过重编号——见 §1.18）。

**修复**：`/why` 触发系统诊断；后续需要 PN registry 强一致性 + butler 引用 PN 前必查。

**可机器化**：完美。维护 PN → 原文映射 dict，引用时校验。

---

### 1.18 PN 分配过程中段落顺序错乱、重复 PN

**典型 case**（来自 `pn-chapter-logs.md` 第 1 章）：
- `001-017` 段落内容**重复**（建库时两次写入同一段）→ 合并去重
- `001-024` 被拆分（人工智能词共同体认可 + 德雷弗斯批评） → 合并
- `001-027~001-035` 多个 PN 错位 → 全局重编号（一次性映射表）
- `001-061` 麦克达克段内容重复 → 合并

**baojie 触发**（dd8852b1，2026-05-09 00:11，PN 分配后清查）：

> "第一章的 PN 乱了，好多段落都没有了 PN 1 和 corpus 里的原文检查，**段落分段有没有被篡改** 2 完成 1 后，重新分配 PN"

——立法：**先校原文、再编 PN**，不能盲目重排号。00:23：

> "001-006 是错误的分段"
> "001-009 也是错误分段，**在人工智能简史3版定.md 就错了，包括源头一起改**"

→ 双源同步修：corpus 源头 + wiki 章节页一起改，绝不只改一边导致漂移。00:38：

> "修正 corpus 原文 md 的类似问题"
> "**不要改 > 和 quote 里的**"——blockquote 内容是原文引语，不可改（与 honglou §1.10、tongjian §1.5 一致）

**沉淀**：`docs/PN编号操作规范.md` 13 节；`pn-chapter-logs.md` 各章修复记录。多轮迭代工作流：

| 轮 | 任务 | 典型问题 |
|---|---|---|
| 第 1 轮 | 初步编号 + 包裹图表 | 编号不连续、图片漏包 |
| 第 2 轮 | 断行修复 + 同步重编号 | 合并后需重编号 |
| 第 3 轮 | 跨页假分段 + 多余空行 | PN 减一/减多 |
| 第 4 轮 | 公式 OCR + 渲染验证 | 符号错、HTML 转义 |
| 第 5 轮 | 最终连续性 + 渲染检查 | 遗漏 |

**可机器化**：高。PN 连续性 / 重复 / 错位、`[NNN-PPP]` 出现在 `>` blockquote 内、与 corpus 段落数对照——都可脚本化。

---

### 1.19 进阶阅读指南：semantic query 化 vs 手写

**症状**：Claude 给「进阶阅读指南」按 20 个方向手写了 20 段长文。

**baojie 触发**（fd03adb4，2026-05-11 23:38）：

> "你搞错了，我是要你把进阶阅读指南**变成一个 semantic query 页面，列表所有的进阶阅读指南**。而把原来手工写的各个方向的进阶阅读指南，**分解到各个页面去**"

随即 23:39：

> "**禁止 git restore，从 revision 历史里找**"

——Claude 想用 git restore 回滚，被禁。要从 record_revision.py 维护的 revision history 取——**因为 git restore 会丢掉中间状态，而 revision 系统保留**。

**可机器化**：中。可检查页面 type 是否符合 list 模板；revision 系统覆盖 git restore 操作。

---

### 1.20 wiki 通用变量化（597 人 / 1952 页 / 264 本书）

**症状**：导读中硬编码 `1952 页` `597 人` `264 本书`，更新后过期。

**baojie 触发**（fd03adb4，2026-05-11 23:13）：

> "目前共收录 1952 页 应用变量"
> "（597 人）这个也应该是一个变量"

→ 引入模板变量机制（参 commit `d20f7f1a feat: 新增和替换首页卡片图片` 期间引入）。

**可机器化**：完美。所有计数应来自 registry 实时统计。

---

## 2. 一次完整的 curation 工作流：PDF→MD 十轮预处理全程复盘

honglou 报告 case 是「破折号爆雷的代码层制度化」（修辞洁癖）；tongjian 是「PN 颗粒度反思」（颗粒度纪律）；ai-history 的标志性 case 是 **PDF→MD 十轮预处理**——它展示了**当语料源不洁时，curator 如何带着 Claude 做"考古"式清洗，直到不能再做、才动 wiki 词条**。

时间线全在 2026-05-06 → 05-09。

### 时刻 0：工序错误 + 整盘重来（05-06 20:51）

> "你在工序上犯了错误，你没有重新复制整个管线的 skill。也没有先把 pdf 转化为清理过有正确段落的 md，就开始了操作。请记录这个错误到 docs/"
> （30 秒后）"你已经建立的页面都删除，历史也删除"

奠基教训：先工序、再产出。

### 时刻 1：定下 4 步工序 + 双路径校对（05-06 20:55 → 05-08 12:33）

工序：PDF→TXT/MD 双路径 → 清理 → 分章 → 建词条。**TXT 校文字、MD 留结构**。

### 时刻 2：第一轮 Lint，5236→5147 行（05-07 → 05-08 早）

按严重度三级（严重 7 / 中等 16 / 轻 ~40），批量修复 45 项。书名 H1 截断、伪 H2 目录页码、外部公开信碎片、TCPDF 水印、表格"续"标注全清。

### 时刻 3：第二轮 OCR + 分段（05-08 03:31 → 15:01）

> "录人的冯诺伊曼 有没有错误"

一个例子触发全文 27 处形近字修复 + 220 处错误分段修复 + 引入"行末无标点 + 后行不缩进 = 错误分段"规则。

baojie 多次发出"**请反思更多这种**"指令——一例归纳出模式去扫全文，是本周高频句式。

### 时刻 4：第三轮 结构规范化（05-08 13:02 → 15:02）

> "所有标题都是 ## 应该有章节的层级结构"
> "图像后面如果有一个简短的说明，是 caption，和下一行之间应该分段"
> "WordNet 那里，缩进都丢了，应该有缩进"
> "[ Lawfirm\subseteq … ] 所有这些表达式都应该是代码块。他们是 latex 的表达式，**以后要被渲染的**"
> "It is not our aim … 中文和英文之间应该换行。**所有章节开头的引语都应该是**"

7 类结构规范一次性立法：H1/H2/H3/H4 映射、Caption 空行、代码块缩进、LaTeX `\[...\]`、章节引语双语分段（18 处）。

### 时刻 5：第四轮 TXT 全面比对补漏（05-08 15:36 → 16:14）

> "对比 txt 和 md，还有什么遗漏的"
> "再仔细一个段落一个段落地检查，从 txt 到 md 还有什么遗漏"

发现：第 16 章标题完全缺失、41 个脚注全部丢失、目录跳号。**ppx 转换的隐性丢失只能靠 TXT 反查**。

### 时刻 6：第五轮 图像处理（05-08 16:30 → 17:00）

> "88-1.png 不应该旋转，应该文字向上"
> "87-1.png 方向不对"
> "222-1.png 这个图不对"
> "292-1.png 这一段俄文的识别不全"

逐张人眼 vs PDF 原图对照。87/391/392/393 旋转修复；85 重新高清裁剪；66 张通过 pdfimages 高清替换（最大提升 85 倍）。

### 时刻 7：第六轮 图表→Markdown 表（05-08 17:00 → 17:30）

> "原文有如果还有其他的图形式的表格，还没有识别的，都做识别"

87-1（赫布兰奖 33 行）、364-1（麻省教授）、327-1（德雷弗斯批评 4 层）、359-1（教科书对照）共 4 张图被转 Markdown 表。

### 时刻 8：第七轮 三遍独立校对（05-08 16:07 → 17:00）

> "你再进行一次独立的文字校对，发现可能的错别字、漏字、多字"
> "继续做一次独立于 txt 的语法校对"
> "**你还能找到更多的校对错误吗**"

逐遍递减发现：第一遍 6 处（如「最为知」→「最为人知」、「故意悉心」→「故意恶心」），第二遍 1 处（`Sammual`→`Samuel`），第三遍无新发现——**baojie 的标志性句"还能找到更多吗"是为了找校对的渐近线**。

### 时刻 9：第八+九+十轮 标点 / 英文 / 俄文（05-08 17:00 → 18:00）

引号配对（U+201D U+201D 不配对）、中文段 ASCII 标点转全角、双语引语分段 18 处、`Linnainmaa` 校对、俄文 OCR 校对（`Ратнике`→`Краткие`等）。

### 时刻 10：知识沉淀（05-08 17:43）

> "**请把我和 claude 的全部对话的 jsonl 通读一遍**，详细总结我是如何从 pdf 转到 txt，和另一路用 ppx 转到 md，在如何进行校对的详细过程。总结在 pdf 转 md 的工作链条中，发现了哪些问题，和我们如何修正的。最后，总结在正常校对后，我们发现的原文的表格和单词错误"
> "**把这类 searchable pdf 的转 md 校勘沉淀为 skill**"

→ `docs/PDF转MD工作链条总结.md` + `skills/SKILL_PDF校勘流程.md`，归档 commit `8738fd56`。

随后 17:54：

> "现在工作链条总结和校对过程详细记录有重叠"
> "合并" / "保留所有细节"

要求**留细节而非概览**——curator 偏好高密度记录。

### 时刻 11：PN 分配启动（05-08 19:13 → 22:04）

只有源头干净，才能开始建结构。22:04 commit `375a7265` 是第 1 章首次 PN 分配——比立项晚 50 小时。

### 复盘所得（ai-history 版 11 阶段）

| # | 阶段 | honglou/tongjian 同位 |
|---|---|---|
| 1 | 项目立项即踩坑（未先清洁源） | （无）|
| 2 | 双路径校对策略（TXT 文字 + MD 结构）| （无）|
| 3 | 一例→模式→扫全文（"请反思更多这种"）| honglou 破折号 5 模式分类 |
| 4 | 结构 / 公式 / 图像 / 表 / 校对分轮迭代 | （无类比）|
| 5 | 三遍独立校对找渐近线 | tongjian 让 Claude 重读 jsonl 找批评 |
| 6 | 知识沉淀为 skill + 合并细节文档 | honglou 沉淀 memory + SOP |
| 7 | PN 分配 = 源清洁后的第一个产物动作 | tongjian PN 反思 / honglou PN 分配 |

**这是个倒置的金字塔工序**：源越脏，词条越晚动。ai-history 给后人的最大启示：**对扫描书类语料，curator 第一周不应该见到任何 wiki 词条**——全用来抠源。

---

## 3. 质量判断的依据：科技史语境下的"事实严谨 > 文采"

### 3.1 事实严谨（人名 / 年代 / 机构 / 论文标题）

honglou 的标尺是「修辞洁癖」，tongjian 是「颗粒度纪律 + 文献完整性」——ai-history 的标尺是**事实严谨**：

- **人名不能错**：玻尔 ≠ 玻尔兹曼；图灵奖 ≠ 图灵；HTML 整词不可拆 ML；麦卡锡 ≠ 麦卡洛克
- **年代不能漂移**："AI"一词在 1956 达特茅斯会议前后语义不同；引用 1956 前文献不能称"AI 文献"
- **机构不能混**：DARPA 和 ARPA 是同一机构在不同年代的名字；CMU = 卡耐基梅隆，不是"卡内基"；DFKI 是 organization 不是 event（commit `4f2a725e` 修正过）
- **论文标题不能省**："the-fixation-of-belief" 不能匹配以此开头的更长书名

→ baojie 在 fd03adb4，2026-05-11 22:31 一句话点中：

> "所有的论文题目，**不要有省略号，要用全部名字**"

**这条标尺比文学/史书的修辞洁癖更需要 fact-check**——文学允许 "笔法"主观判断，科技史的人名年代是 binary right/wrong。

### 3.2 原文神圣（与前两篇一致 + 新一层：源 = 公开知识）

不许改 corpus，不许改 blockquote。**额外一层**：科技史中"原文"还包括引用的论文标题、人物对话、邮件——这些都是公开历史记录，错一处就丢公信力。

### 3.3 工具瓶颈强制（同 honglou/tongjian）

`add_page.py` / `edit_page.py` / `record_revision.py` 是必经路径。BIRTH 阶段被反复要求"参考 honglou 和 tongjian"。

### 3.4 双路径校对哲学

TXT 校文字、MD 留结构。当任一路径单独不可信时，**用双源比对找差**。这条只在 ai-history 出现，但可推广到任何"自动转换的语料"。

### 3.5 一例归纳模式（"请反思更多这种"）

baojie 经常给一个具体 case + 一句通用归纳指令，要求 Claude **不修补一个，而是用这个例子找出全文同模式**。这是科技史 wiki 高频指令。

### 3.6 校对的渐近线（"还能找到更多吗"）

文字校对反复三遍直到无新发现。这是**收敛准则**——不靠"我觉得够了"，靠"再做一遍没有发现"。

### 3.7 严禁 git restore，要用 revision 系统

> "禁止 git restore，从 revision 历史里找"

curator 哲学：**wiki 自身的 record_revision.py 是真相之源**；git 只是发布层。混用导致历史断层。

### 3.8 通用 vs 项目特定（butler 通用、local 定制）

「butler 本身的设计应该是通用的，所有和具体 wiki 有关的内容必须放在 local」——架构正交性。

---

## 4. 新人 curator 检查清单（do / don't）

### 启动一轮 review 前

- [ ] 确认 corpus 已通过 PDF→MD 十轮预处理（看 `docs/PDF转MD工作链条总结.md` 是否归档）
- [ ] `git status` + `git diff`：本轮 butler 是否直接 Write/Edit `wiki/public/pages/`
- [ ] 检查 `recent.lite.jsonl` 末尾是否与 git diff 一致（缺条 = 绕过脚本）
- [ ] 同步检查 `data/sentence_index/` 内是否被 wikify（污染）

### 必跑的脚本检测

```bash
# 1. PN 格式 lint（QUO7）
python3 wiki/scripts/butler/QUO7_pn_format_lint.py

# 2. PN 连续性（每章 NNN-001..NNN-NNN 不可跳号）
grep -oP '\[\d{3}-\d{3}\]|\[P\d{2}-\d{3}\]' wiki/public/pages/第*章.md | sort -u

# 3. sentence_index 是否含 [[wikilink]]
grep -rn '\[\[' wiki/data/sentence_index/ && echo "POLLUTION!"

# 4. blockquote 内 PN 引用（应为原文，不该有 PN 标注）
grep -rnE '^>.*（\d{3}-\d{3}）' wiki/public/pages/

# 5. 同名科学家混淆候选
grep -rn '\[\[玻尔\]\]' wiki/public/pages/ | grep -iE '统计|热力学|麦克斯韦' && echo "BOLTZMANN CONFUSION?"
grep -rnE '\[\[图灵\]\]奖' wiki/public/pages/  # 应是 [[图灵奖]]

# 6. 子串 wikify 反例
grep -rn 'H\[\[ML\]\]' wiki/public/pages/  # HTML 被错切
grep -rnE 'HTML（[^）]*\[\[' wiki/public/pages/

# 7. reference 分类
grep -rn 'type: reference' wiki/public/pages/ | xargs -I{} grep -L 'book\|paper' {} 2>/dev/null

# 8. 公式 HTML 转义陷阱
grep -rn '\\text{\\&}' wiki/public/pages/ corpus/  # 应是 \wedge

# 9. 章节 type 校验
grep -A1 '^---$' wiki/public/pages/第*章.md | grep -E 'type:' | sort -u  # 应只有 chapter
```

### 内容层面看（人眼）

- [ ] 抽查 5 个 reference 页：citation_type → book/paper 标签对应
- [ ] 抽查 3 个章节页：image 块、table 块、公式块都有 PN 且不与正文段共享 PN
- [ ] 抽查 5 个有图人物页：图主色不与首页绿幕底冲突（如「神经网络」要白色底）
- [ ] 抽查同名人物：玻尔 / 图灵 / 香农 / 麦卡锡 / 麦卡洛克 / 维纳 / 辛顿 / 韩丁 / 寒春 —— 链对了吗
- [ ] 抽查论文标题：是否全名、无省略号

### Don't

- ❌ 不要在 corpus 不洁时就建词条（项目立项最大教训）
- ❌ 不要直接 Edit/Write `wiki/public/pages/*.md` —— 走 add_page.py / edit_page.py
- ❌ 不要 wikify `wiki/data/sentence_index/` 或任何非 `pages/*.md`
- ❌ 不要用 `Sub` 子串贪心 wikify —— 整词优先（图灵奖 vs 图灵；HTML vs ML）
- ❌ 不要 git restore 找历史，用 record_revision.py 维护的 revision
- ❌ 不要把 butler 项目特定字符串写进通用 SKILL.md，要 `local/`
- ❌ 不要 reference 不分 book/paper 一刀切 book
- ❌ 不要 `\text{\&}` —— 用 `\wedge`（HTML 转义陷阱）
- ❌ 不要把前言 / 参考文献 / 人名表的 type 设为「未知」—— 也是 chapter
- ❌ 不要简化论文标题为前缀

---

## 5. 给未来 QC agent 的提示

### 5.1 分层

**L0 — 纯 regex 可机器全自动**：

- PN 格式合规（NNN-PPP / P01-03 / 半角全角 / 表格裸 PN / 括号空格）
- PN 连续性（每章 NNN-001..NNN-MAX 不跳号）
- PN 重复检测（同段连续两个 `（NNN-PPP）`）
- blockquote 内禁含 PN 引注标注（应为原文）
- 直接 Edit/Write 写 `wiki/public/pages/` 的 trace
- wikify 写入 `pages/*.md` 以外路径（特别是 `data/sentence_index/`）
- 子串 wikify 反例：`H[[ML]]`、`[[图灵]]奖`、`[[Pascal]]ine` 等
- 论文标题省略号（结尾 `...`）
- `\text{\&}` 出现（应 `\wedge`）
- 章节 type ≠ chapter
- reference 缺 book/paper 标签
- `:::image` / `:::table` 块前缺空行

**L1 — 字典 / 类型敏感**：

- OCR 形近字字典（人/入、几/儿、悉/恶、楼/棱、土/士……）→ 双源 diff 触发
- 易混人名对字典（玻尔/玻尔兹曼、图灵/图灵奖、麦卡锡/麦卡洛克、辛顿/韩丁、麦克达克/麦卡洛克）
- 整体短语词典（图灵奖、图灵机、图灵测试、图灵完备；HTML、CSS、AI；冯诺伊曼架构 …）
- citation_type → tag 映射表
- 章节白名单（含 P01-P03 前言 + 017/018 附录）

**L2 — 语义 / LLM 必需**：

- 人名错链的语境检测（玻尔在统计力学段；图灵在奖项段；先主/无忌型时代谬误）
- 公式 OCR 对 PDF 原图的语义校对
- 同名人物消歧的领域常识（Wiener / Wiener Process / 维涅尔）
- 校对的渐近线判定（多遍后是否真无新错）
- 双语段落配对完整性（每段中英都齐）

### 5.2 QC agent 的固定豁免

- frontmatter 块
- `>` blockquote（原文，不可改、不可加 PN）
- ` ``` ` 代码块（含伪代码、WordNet 树、目录列表、LaTeX 长公式）
- `:::image` / `:::table` 块内 caption（不单独占 PN）
- corpus 文件本身的写入受**只读保护**——除非 baojie 显式触发"同步源头"修复

### 5.3 监督 boot / grow / butler 的关键位点

- **boot**：corpus 必须先经过 PDF→MD 十轮预处理（检查 `docs/PDF转MD工作链条总结.md` 存在 + corpus 行数稳定）；不许在源不洁时建词条。
- **grow**：检查 chapter 白名单 + image/table 语义块 PN 归属。
- **butler**：
  - enrich 时引用 PN 必须存在于 PN registry
  - wikify 前 assert 路径 = `wiki/public/pages/*.md`
  - bulk_wikilink 优先长词、跳过整体短语已含子串
  - reference 标签必走 citation_type 字典
  - 任何 Write/Edit 经 `wiki/public/pages/` 强阻断 → 必须改 add/edit_page.py
- **publish**：
  - record_revision.py 必走（recent / history 同步）
  - 严禁 git restore 作为撤销手段

### 5.4 「请反思更多这种」是 QC agent 的核心句式

curator 给一个例子时，QC agent 应理解为「**扫全文同模式**」而非「修这一个」。这是 ai-history 反复出现的指令模式。

---

## 6. 本阶段局限：哪些 honglou / tongjian 已成熟的工具还没移植

ai-history 是**婴儿期**，很多 honglou/tongjian 已成熟的工具尚未到位：

### 6.1 数据/历史目录缺失

来自 `project_migration.md`：

- `wiki/public/data/` 不存在 → wanted_pages / fts 报错
- `wiki/public/history/` 不存在 → 修订历史报错
- `record_revision.py` **未移植** → 每次 edit 无法自动记录
- `backfill_recent.py` **未移植** → recent.lite.jsonl 不存在

这导致 `feedback_wiki_page_edit.md` 的强制条款只能靠手工跑——脚本链条不完整时铁律是空的。

### 6.2 edit_page.py 没有铁律 4/5

honglou 把破折号、200 字段下放到 edit_page.py 退出码拦截。ai-history 的 edit_page.py 目前只承担"基本写入 + 体积保护"，**没有内容质量闸**。原因：科普书段落本来就长，照搬 200 字闸会大量误报；公式/代码块也需要豁免。需要 type-aware 调阈值——这是下一步工程。

### 6.3 PN 颗粒度反思尚未启用

tongjian 提出 PN 颗粒度反思方法论后（RFC-tongjian-0005），ai-history 还没启用。本周 butler 主要做 enrich 和 wikify，没做"逐 PN 反思发现遗漏实体"。

### 6.4 同名混淆字典还很小

`fix_bohr_boltzmann.md` 只记录了一对。第二章后多处人名（巴贝奇、香农、麦卡锡、麦卡洛克、辛顿、韩丁、寒春……）的混淆模式没全收。**这份字典应该由 QC agent 持续扩**。

### 6.5 OCR 双源 diff 还是一次性脚本

第 1-5 章用过的 OCR 校对脚本没沉淀为可重跑的 atomic action。第 6 章及以后若有补刀，需要重写。应升级为 `OCR1-double-source-diff.md` 一类。

### 6.6 公式 vs PDF 原图人眼对照尚无 UI

公式审计完全靠 Claude 逐行说 + baojie 翻 PDF 校对。理想工具是 wiki UI 中给每个公式提供"显示原图"按钮，方便复查。

### 6.7 进阶阅读指南 + semantic query 体系仍在搭

23:13 baojie 要求"目前共收录 1952 页 应用变量"，但变量机制尚不完善；进阶阅读指南被多次重设计（fd03adb4 末段反复）。

### 6.8 BIRTH 阶段「先复制全部 skill」习惯未形成

立项第一晚的工序错误本质是**"复制不全"**——只抄了 add_page.py 等内容生产 skill，没抄 record_revision、build_registry、PDF 校勘等基础设施 skill。memex 应在 `egg` skill 顶部强制 "**boot 必须先克隆并验证完整工具链**"。

---

## 7. 附录：关键对话原文索引

数据源：`/home/baojie/.claude/history.jsonl`（jq 过滤 sessionId）。无独立 jsonl 文件——所有 ai-history 项目早期 session 的 jsonl 已被回收。下表「时间」是 `display` 字段对应的 timestamp 转换。

| 主题 | sessionId | 时间 | 原话 |
|---|---|---|---|
| **立项 + 复制 skill** | 623c100e | 05-06 20:16 | "现在借鉴之前的 honglou wiki，我们把人工智能简史变成 wiki" |
| **工序错误奠基教训** | 623c100e | 05-06 20:51 | "你在工序上犯了错误，你没有重新复制整个管线的 skill。也没有先把 pdf 转化为清理过有正确段落的 md，就开始了操作" |
| 整盘重来 | 623c100e | 05-06 20:51 | "你已经建立的页面都删除，历史也删除" |
| 新挑战定义 | 623c100e | 05-06 20:38 | "AI简史遇到的新挑战是 1 原文是pdf要先转化成文本并清理 2 原文有图像和公式" |
| 全文 lint 开始 | dd8852b1 | 05-08 03:31 | "现在对 corpus 中的 md 再做一次 lint" |
| OCR 形近字嗅探 | dd8852b1 | 05-08 03:43 | "录人的冯诺伊曼 有没有错误" |
| **双路径校对策略** | dd8852b1 | 05-08 12:34 | "人工智能简史3版定_fixed.txt 是从 pdf 转的 text…用这个版本校对 md 版本" |
| **错误分段一例归纳** | dd8852b1 | 05-08 12:33 | "麦克达克（Pamela McCorduck）曾是费根鲍姆（Edward Albert\n\nFeigenbaum）…**请反思更多这种**" |
| 错误分段判定准则 | dd8852b1 | 05-08 12:35 | "**特征是一行的最后没有任何标点符号**" |
| 诗歌例外 | dd8852b1 | 05-08 12:37 | "这个是例外，是诗歌，应该逗号句号换行，但是不要分段" |
| Caption 空行 | dd8852b1 | 05-08 13:02 | "图像后面如果有一个简短的说明，是 caption，和下一行之间应该分段" |
| WordNet 缩进 | dd8852b1 | 05-08 13:02 | "WordNet 那里，缩进都丢了，应该有缩进" |
| LaTeX 表达式代码块 | dd8852b1 | 05-08 13:20 | "所有这些表达式都应该是代码块。他们是 latex 的表达式，**以后要被渲染的**" |
| 标题层级重建 | dd8852b1 | 05-08 13:31 | "现在所有标题都是 ## 应该有章节的层级结构" |
| TXT/MD 对比补漏 | dd8852b1 | 05-08 15:36 | "对比 txt 和 md，还有什么遗漏的（刚才目录里漏了是我没想到的）" |
| 逐段检查 | dd8852b1 | 05-08 15:46 | "再仔细一个段落一个段落地检查，从 txt 到 md 还有什么遗漏" |
| 总结分段纠正反思 | dd8852b1 | 05-08 15:48 | "总结我对分段的所有纠正每，再反思是否还有不合理的分段" |
| 校对错别字 | dd8852b1 | 05-08 15:51 | "做文字的校对，看有没有错别字" |
| KaTeX 公式 | dd8852b1 | 05-08 15:02 | "加上 KaTeX" / "我们应该有公式插件的" / "从 shiji wiki 时代就有" |
| 图像方向 | dd8852b1 | 05-08 16:01 | "88-1.png 不应该旋转，应该文字向上" |
| 87 / 222 / 292 | dd8852b1 | 05-08 16:42 | "87-1.png 方向不对" / "222-1.png 这个图不对" / "292-1.png 这一段俄文的识别不全" |
| **第二遍校对** | dd8852b1 | 05-08 16:06 | "你再进行一次独立的文字校对，发现可能的错别字、漏字、多字" |
| **第三遍校对** | dd8852b1 | 05-08 16:43 | "继续做一次独立于 txt 的语法校对" |
| **第四遍校对** | dd8852b1 | 05-08 17:12 | "你还能找到更多的校对错误吗" |
| 缩进与伪代码 | dd8852b1 | 05-08 16:24 | "这一段原始 pdf 里有缩进，伪代码也要保持缩进" |
| **沉淀 skill** | dd8852b1 | 05-08 17:43 | "请把我和 claude 的全部对话的 jsonl 通读一遍…把这类 searchable pdf 的转 md 校勘沉淀为 skill" |
| 报告位置 | dd8852b1 | 05-08 18:01 | "报告保存在哪里" / "校对细节就保存在上面那个文档就可以" |
| **章节页生成** | dd8852b1 | 05-08 18:07 | "我们现在开始把每个章节建立最初的 wiki 页面，每章一个，附图要转移过去，要能支持公式渲染" |
| 借鉴 honglou 目录 | dd8852b1 | 05-08 18:18 | "参考 honglou wiki，建立目录" |
| 主页可点章节 | dd8852b1 | 05-08 18:42 | "主页应该像 honglou 和 tongjian 一样，可以点击直接到章节阅读" |
| **黑客帝国风首页** | dd8852b1 | 05-08 19:05 | "hero 应该重新设计，黑客帝国风" |
| **PN 体系启动** | dd8852b1 | 05-08 19:27 | "现在为每个章节增加 PN" |
| 借鉴 PN skill | dd8852b1 | 05-08 19:30 | "请借鉴通鉴和红楼的 skill 系统，设计你的 butler。请继续使用 NNN-PPP 编号体系" |
| 第 1 章首次 PN | dd8852b1 | 05-08 20:08 | "现在给 001 章加 PN" |
| **PN 加在段开头** | dd8852b1 | 05-08 20:25 | "错，应该加在段的开头" |
| 参考红楼渲染 | dd8852b1 | 05-08 20:26 | "请参考红楼 wiki 对 PN 的渲染" |
| PN 约定文档归宿 | dd8852b1 | 05-08 20:29 | "PN 的定义是 [NNN-PPP]…要做一下这个约定在 skill 里" |
| **图+Caption 一体编号** | dd8852b1 | 05-08 20:47 | "图和 caption 作为一个整体被编号" / "可以把图+caption 定义为 semantic block ？这种 block 需要居中" |
| 表格 PN | dd8852b1 | 05-08 21:53 | "类似的，以后表格也应该有 PN" / "设计 :::table pn=NNN-PPP 语法" |
| **禁止 Edit 直接改页面** | dd8852b1 | 05-08 22:55 | "你的修改是不是都是通过 edit 做的？**永远禁止直接使用 edit，必须使用 wiki 本身的编辑脚本**" |
| 自学规范 | dd8852b1 | 05-08 22:56 | "你去红楼和三体的 wiki 找找相关规范" |
| 移植 revision 系统 | dd8852b1 | 05-08 23:04 | "移植 revision 系统，recent 系统" / "移植 backlink 系统" |
| **前言 PN = P01** | dd8852b1 | 05-08 22:00 | "请为第 1 版前言 加 PN 它的 NNN 应该是什么？" |
| 非正文计入 chapter | dd8852b1 | 05-08 19:35 | "非正文的序言、参考文献，人名表也要建页面，也 type=章节" |
| 前言计入书序 | dd8852b1 | 05-08 19:48 | "前言, 参考文献和人名也要加入书的次序" |
| **PN 乱了 + 双源校对** | dd8852b1 | 05-09 00:11 | "第一章的 PN 乱了…1 和 corpus 里的原文检查，段落分段有没有被篡改 2 完成 1 后，重新分配 PN" |
| 同步源头修复 | dd8852b1 | 05-09 00:23 | "001-009 也是错误分段，**在人工智能简史3版定.md 就错了，包括源头一起改**" |
| blockquote 豁免 | dd8852b1 | 05-09 00:38 | "**不要改 > 和 quote 里的**" |
| 公式 OCR 错误 | dd8852b1 | 05-09 02:51 | "∗11.26. 卡.:(∃x):(y):Φ(x,y):⊇:(y):(∃x):Φ(x,y) 有公式识别错误" |
| 公式与 PDF 比对 | dd8852b1 | 05-09 03:03 | "原书的公式，是图片吗？需要逐一检查 ocr 是不是正确" / "要和 pdf 里的比较" |
| **全章扫公式** | dd8852b1 | 05-09 03:11 | "全章再检查一遍表达式" |
| **跨页假分段** | dd8852b1 | 05-09 15:08 | "005-092-005-093 应该是一段，这是原文在 pdf 不同页所带来的跨页分段错误。这种应该处理修复？" |
| 升格为 SOP | dd8852b1 | 05-09 15:09 | "处理，并且**总结修复这种类错误的方法**" |
| **butler 通用 vs local** | 8fe32e50 | 05-11 10:31 | "butler 的人物角色设计，应该在 butler 的 local 中" |
| skill 通用 / local 分离 | 8fe32e50 | 05-11 10:35 | "butler 本身的设计应该是通用的，所有和具体 wiki 有关的内容必须放在 local" |
| skill launcher 入口 | 8fe32e50 | 05-11 11:34 | "butler 的入口定义在 CLAUDE.md" |
| **PN 引用错** | 8fe32e50 | 05-11 14:24 | "/why （006-062，006-065）再次出现了错误的 PN 引用" |
| **sentence_index 不该被 wikify** | 8fe32e50 | 05-11 17:14 | "sentence_index 不应该做标注" |
| **澄清** | 8fe32e50 | 05-11 17:16 | "**理解错误**！我是说，sentence_index 这个数据集的文本自己不应该被 wikify 标注" |
| wikify 边界立法 | 8fe32e50 | 05-11 17:20 | "标注应该只发生在 pages/*.md 上，**其他文件都不得 wikify 标注**" |
| **三道护栏回滚** | 8fe32e50 | 05-11 17:22 | "现在去掉 sentence_index 的里标注…**不得修改任何原文，不得把标注里的 anchor 文字删掉，不得用 surface 文字替代 anchor 文字**" |
| **PN 格式 (NNN-PPP)** | 8fe32e50 | 05-11 18:11 | "这一批加的很多页面引用不规范" / "应该用 (PPP-NNN) 格式"（用户口误，正确为 NNN-PPP）|
| **reference 分类** | fd03adb4 | 05-11 22:13 | "对类型和标签进行反思 1 reference 中是书籍的，加 book 标签" |
| **paper 标签定义** | fd03adb4 | 05-11 22:14 | "在会议或者期刊发表的，就是 paper" |
| 进阶阅读 semantic 化 | fd03adb4 | 05-11 23:38 | "我是要你把进阶阅读指南**变成一个 semantic query 页面**" |
| **禁止 git restore** | fd03adb4 | 05-11 23:39 | "禁止 git restore，从 revision 历史里找" |
| 论文标题全名 | fd03adb4 | 05-11 22:31 | "所有的论文题目，不要有省略号，**要用全部名字**" |
| 1952 页变量化 | fd03adb4 | 05-11 23:13 | "目前共收录 1952 页 应用变量" / "（597 人）这个也应该是一个变量" |
| **HTML/ML 错链** | fd03adb4 | 05-12 01:03 | "HTML（超文本标记语言） 错误标记了 ML /why" |
| **图灵奖 vs 图灵** | fd03adb4 | 05-12 01:04 | "图灵奖 不应标注图灵 /why **请系统 lint 类似问题**" |
| 重复 PN | fd03adb4 | 05-12 01:04 | "（003-040）。（003-040） 出现一个段落的重复 PN 引用 /why" |
| **书名前缀匹配错** | fd03adb4 | 05-12 01:48 | "书名匹配错误。**不能只匹配前缀** /why" |
| 大学打 tag | fd03adb4 | 05-12 00:14 | "对大学加大学 tag" |
| 书加封面 IMG2 | fd03adb4 | 05-12 00:11 | "现在对 tag 是 book 的每一本书，去 amazon 或者其他网站找这本书的封面图像" / "把书补全封面也定义为一个原子动作" |
| **玻尔 ≠ 玻尔兹曼** | d12bc1ca | 05-12 03:26 | "波尔这个不能重定向到玻尔兹曼，这个页面就不要建立，也不要链接。**记住**" |
| 项目主线定义 | a44eefc2 | 05-12 23:38 | "ai 简史的核心进步是**原子动作的系统整理和汇总**，总结了所有过去 5 个 wiki 的所有原子动作，并实现了 wiki js 代码的**整体插件化**，这是主线" |

**关键 memory 文件**（`~/.claude/projects/-home-baojie-work-knowledge-ai-history/memory/`）：

- `MEMORY.md` — 索引
- `feedback_wiki_page_edit.md` — wiki 页面写入铁律（add/edit_page.py 强制）
- `feedback_sentence_index.md` — wikify 仅限 `pages/*.md`
- `feedback_paper_tag.md` — reference 分 book/paper
- `fix_bohr_boltzmann.md` — 玻尔/玻尔兹曼消歧（同名混淆奠基案例）
- `project_migration.md` — H0 移植清单（哪些已继承、哪些缺失）
- `project_mainline.md` — 项目主线：原子动作 + JS 插件化

**关键项目文件**：

- `/home/baojie/work/knowledge/ai-history/CLAUDE.md` — PN 范围 / type 表 / `:::` 块空行规则 / 工作流
- `/home/baojie/work/knowledge/ai-history/CONSTITUTION.md` — wiki 项目宪法
- `/home/baojie/work/knowledge/ai-history/ref/PN分配前预处理工作记录.md` — 十轮预处理全程
- `/home/baojie/work/knowledge/ai-history/ref/pn-chapter-logs.md` — 各章 PN 范围 + 断行/公式修复明细
- `/home/baojie/work/knowledge/ai-history/skills/SKILL_PDF校勘流程.md` — 沉淀的可复用 skill
- `/home/baojie/work/knowledge/ai-history/docs/PDF转MD工作链条总结.md` — 全过程文档
- `/home/baojie/work/knowledge/ai-history/docs/PN编号操作规范.md` — PN 13 节规范
- `/home/baojie/work/knowledge/ai-history/skills/SKILL_H0_移植清单.md` — 从 honglou/tongjian 移植的清单

---

## 8. 三句话总结

1. ai-history 阶段最大的 curator 教训是：**当语料源是扫描 PDF 时，前一周不应该见到任何 wiki 词条**——必须先做 PDF→MD 十轮预处理（lint / OCR 形近字 / 错误分段 / 标题层级 / Caption / 代码块 / 公式 / 图像旋转 / 表格 / 三遍独立校对 / 标点 / 英文 / 俄文），源不洁则下游所有"修辞洁癖"和"颗粒度纪律"全部失效。
2. 与 honglou 的"修辞洁癖"、tongjian 的"文献洁癖 + 颗粒度纪律"相对，ai-history 的标尺是**事实严谨**——人名（玻尔 ≠ 玻尔兹曼、图灵奖 ≠ 图灵、麦卡锡 ≠ 麦卡洛克）、年代、机构、论文标题、公式符号都是 binary right/wrong，比文学的修辞主观更需要 fact-check 字典 + 双源比对 + 整体短语优先于子串。
3. ai-history 还处于**婴儿期工具链不全**——record_revision.py / backfill_recent.py 未移植、edit_page.py 没有铁律 4/5、PN 颗粒度反思尚未启用、同名混淆字典只有 1 对——下一步若蒸馏 QC agent，**首要任务是把"OCR 双源 diff + 同名人物消歧 + 子串 wikify 反例 + reference 分类字典 + `\text{\&}` HTML 转义陷阱"五项做成 add_page.py/edit_page.py 的退出码拦截**，并把 boot 阶段升级为"先克隆并验证完整工具链才能建词条"。
