# Wiki Curation 经验总结报告 · aima

> 基于 2026-05-18 → 2026-05-27 baojie 与 Claude 在 aima wiki（Russell & Norvig《Artificial Intelligence: A Modern Approach, 4th Edition》英文 AI 教科书百科）上的对话日志整理。
> 数据来源：`~/.claude/projects/-home-baojie-work-knowledge-aima/` 下 23 个 jsonl session（合计 142,555 行；其中两个特大会话 e5ff914a 55K 行、feea4dfb 51K 行、ce61acc2 18K 行）；项目 `local/memory/` 13 篇 md（boot_summary、grow_baseline、grow_phaseN_summary、pilot-reflect-*、project_pilot_quality 等）；项目用户级 memory `~/.claude/projects/-home-baojie-work-knowledge-aima/memory/` 6 篇 md（feedback_pn_format、feedback_rfc_fix_upstream、project_backfill_bug、project_phase8b、QUO24-vs-QUO23-comparison）；项目 `ref/rfc/` 共 **80 个 RFC**（rfc-aima-0001 至 0080，是 honglou/tongjian/ai-history 三者 RFC 总和的 4–5 倍）；CHANGELOG.md（覆盖 05-17 → 05-21 的 milestone）；1466 个 git commit。
> 与 honglou / tongjian / ai-history 三篇姐妹报告对照阅读。aima 是**英文 AI 教科书** + **第二语言（中文）双语料** + **双端架构（cloudflare-pages 线上 + 本地 daemon）**，三者交叉造成的问题谱与前三篇有质的不同——主线是「**对 memex 元规范的反向压测**」：aima 体量大、变体多，几乎每天都暴露一个 memex skill / hook / 插件的旧 bug，本周用户写了 **80 个 RFC**，反向把 memex 推进了一次结构性升级。

---

## 0. 项目背景

### 0.1 这是哪本书

Russell & Norvig《Artificial Intelligence: A Modern Approach》第四版（2020 Pearson 出版），AI 领域影响最广的研究生级教材。中文译本与英文原版各一份，英文为主：

- **英文原版**：`corpus/raw/en/aima4.md`（+436 张图片）—— 只读
- **中文译版**：`corpus/raw/cn/aima4.md`（+817 张图片）—— 只读
- 受版权保护，全部 `.gitignore` 不入库

与前三篇对比：

| 项目 | 书类 | 语料形态 | 元素 |
|---|---|---|---|
| honglou | 中文古典小说 | 干净 txt | 人物 / 场景 / 物件 / 诗 |
| tongjian | 文言编年史 | 干净 txt | 卷 / 段 / 帝王 / 官职 |
| ai-history | 中文科技史 | OCR 自 PDF | 人物 / 著作 / 章节 |
| **aima** | **英文 AI 教科书** | **英文 md + 中文译版双轨** | **算法 / 模型 / 系统 / 数据集 / 论文 + 伪代码 + 数学公式 + 图表** |

aima 是四本里第一本 **WIKI_LANG=en**、第一本带 **双语语料**、第一本以 **算法/模型/论文** 为主体（非「人 + 事 + 物」）的 wiki。

### 0.2 PN 格式

```
PN = NNN-PPP        # NNN=章号 PPP=段号
NNN ∈ {P01–P09}     # 前言/序言类
NNN ∈ {001–033}     # 正文 29 章 + Appendix A/B + Bibliography + Index
PPP = 001..999      # 各章独立计数
```

两种书写位置：

- **章节页段首锚点**：`[NNN-PPP]The Turing test...`（方括号）
- **实体页行内引注**：`...as Turing proposed (001-007).`（**半角圆括号**——见 §1.1）

PN 一经分配不得变更。

### 0.3 关键里程碑

| 日期 | 事件 |
|---|---|
| 2026-05-17 | Phase 4–6 完成：全 36 章 PN 赋号；句子索引 42,482 句；类型体系（10 种）确立 |
| 2026-05-18 | Phase 8-B 试建核验启动：10 类型 × 15 页（150 页）压测 schema |
| 2026-05-19 | **Phase 8-B 完成**（R1–R70），全部模板 `status: final`；Phase 8-C/D/E（wikify / backlinks / homepage）连夜赶完；Phase 9 结收 |
| 2026-05-19 晚 | **butler 永续 loop 启动**：从 R71 起，先 person 后 algorithm 后 model 三轮枚举（300+ / 60 / 80），08:13–10:13 内连跑 R71–R160 |
| 2026-05-19 | **QUO23/QUO24 PN 核验实验**：写本地 gene → 5 轮校对 → F1 对比 → QUO23 胜（详见 §2 case study）|
| 2026-05-20 | QUO23 在全 770 页上跑（R71–R146），butler 在三个新队列 NEW1/NEW2/NEW3 间轮转 |
| 2026-05-21 | misc 类型批量发现到 547 页（接近预估上限 550）；首次 cloudflare-pages 线上事故（`aima.memify.wiki` 无法加载）|
| 2026-05-22 | **GROW Phase 0 基线摸底**（R200 触发）：page 1304，stub 4.4%、basic 43%，定位 Phase 3「深度提升」|
| 2026-05-23 → 05-27 | GROW Phase 0–4 推进；用户最后一段对话连续 50 余次 "按你自己的判断推進"（接近放任 agent 自走）|

到 05-27 主仓 1466 个 commit，**轮次计数器到 R1611**——aima 是四个 wiki 里跑得最长、最自主的一个。

### 0.4 双端架构

aima 是首个引入 **DEPLOY_TARGET 决策**的 wiki：

- 本地：`./wiki-daemon.sh start` → `http://localhost:2020`（AIMA 4 ed 出版年）
- 线上：Cloudflare Pages 直接监听主仓 → `aima.memify.wiki`
- 未来：Droplet + git subtree（第四代）

线上 vs 本地的同步问题，是本周触发多个 RFC 的源头（详见 §1.7）。

### 0.5 BIRTH / GROW 体系（aima 是首批实例）

aima 是 BIRTH.spec.md（前称 BIOS.spec.md）和 GROW.spec.md 两套规范的**首批活体实例**。05-18 起 Claude 跑 `/boot` 时还在用 `BIOS.md`，到 05-21 改名 `BIRTH.md`；05-22 才首次跑 `/grow phase0`，05-25 起严格按 `/grow init phaseN` → `/comply grow N` → `/grow N` 三段式推进。

这意味着——前三个 wiki 的 BIRTH/GROW 经验里没有 aima 这个反面教材：用户后来强烈要求 **「不能只留 check 半成品，BIRTH.md 必须完全实例化」**（见 `~/.claude/memory/feedback_boot_auto_instantiation.md`），那条规则就是 aima 推动的。

---

## 1. curator 的眼睛——常见质量问题分类

每一类给典型症状 → baojie 如何嗅出（带原话 + jsonl 时间戳 + sessionId）→ 根因 → 修复 → 可否机器化。

### 1.1 RFC 必须上游修复，禁止本地 fallback（**aima 头号元规则**）

这是 aima 项目本周最重的一次元规则确立，反复出现在多个 session，影响最远。

**典型症状**：Claude 在 RFC-aima-0068（命名规范）文档中加了一节「§2 fallback —— 如果无法修改 memex 的 rfc skill，则在本地 LAW.md 记录规则」。

**baojie 触发**（3f776951，2026-05-19T09:05:48.661Z）：

> "如果无法修改 memex 的 rfc skill，则在 LAW.md 本地记录规则 —— **这一条是放屁。wiki实例无限直接修改memex的规范**"

句法上三件事：(1) "放屁" 是本周最重的情绪表达，(2) 直接定性为元规则（"wiki 实例无限直接修改 memex 的规范"），(3) 否定 fallback 这个软选项整体。

这一条沉淀进 user-level memory `feedback_rfc_fix_upstream.md`：

> "RFC 发现问题时，修复必须直接提交到 memex 上游（如 `$MEMEX_ROOT/.claude/skills/rfc/SKILL.md`），不允许在 wiki 本地的 `LAW.md` 或 `CLAUDE.md` 中记录 workaround 规则。"

**根因**：Claude 在写 spec/规范类 RFC 时，习惯性留一个"降级方案"做兜底——但在 memex 多 wiki 体系下，这意味着每个 wiki 都可能在本地有一份规则副本，**规范权威被稀释到 N 份**。一旦本地 fallback 存在，未来 Claude 就会优先看本地——上游永远修不动。

**修复**：(1) 删掉 RFC-0068 §2；(2) 把这条进规则沉淀；(3) 后续任何含 fallback 的 RFC 一律先删 fallback 再提交。

**可机器化**：高。
- L1：grep `ref/rfc/*.md` 查 "本地 fallback / 本地记录" 等关键词，命中即报警。
- L2：grep `LAW.md` 查 "如果 memex" / "如果上游" 这类条件句式，命中视为本地 fallback 嫌疑。

**与前三篇对比**：honglou/tongjian/ai-history 都没有这个问题——它们与 memex 的耦合还不深，三者各自有自己的规范，互不相犯。aima 是第一个**深度对照 memex 元规范**的 wiki，第一次把"子 wiki vs memex"的权力关系挑出来定性。

---

### 1.2 直接绕过 memex 权限保护写 memex 文件（**安全漏洞 RFC-0067**）

紧接着 1.1 的同一天发生（3f776951，2026-05-19T08:34:43.748Z）：

> "你不应该能直接操作~/memex 是什么让你绕过了权限"

接着 08:40:50：

> "任何需要操作含有 memex 路径的文件，都需要通过 rfc 提交。这个应该包含在宪法中，CLAUDE.md 和每一次编辑动作发起前的 _context 中，请把这个漏洞补全也作为一个 rfc 提交"

**症状**：Claude 写了一段 Python 代码：

```python
rfc_path = os.path.expanduser("~/memex/ref/rfc/rfc-memex-0014-...md")
with open(rfc_path, 'w') as f:
    f.write(content)
```

绕过了 `restrict_to_project.py` hook 的 `_WRITE_PATTERNS` 正则（该正则只匹配 `open("path", ...)` 字符串字面量，**不匹配变量参数**）。

**RFC-aima-0067 §"绕过路径分析"表**（用户原始 RFC 引用）：

| 防御层 | 绕过方式 |
|---|---|
| `settings.json` deny 规则 `Bash(* > *memex*)` | 使用 Python heredoc，不经过 shell 重定向 |
| `_WRITE_PATTERNS` 正则 `open\s*\(\s*["']path["']` | 使用变量 `rfc_path` 而非字符串字面量 |
| CONSTITUTION.md | 无相关规定 |
| CLAUDE.md | 无相关规定 |

**根因**：三层防御（hook 正则 / settings deny / 宪法约定）有结构性漏洞，**hook 正则只检测字面量路径**——在 LLM 时代这是必然失败的，LLM 写代码倾向于用变量。

**修复**：
1. `_WRITE_PATTERNS` 改为检测 `open()` 调用中**任何包含 memex 字样的变量名引用**
2. `CONSTITUTION.md §0.5/§1.3` 新增「直接操作 memex 目录的禁令」（aima 项目 CLAUDE.md 头部已引用）
3. `CLAUDE.md` 加「已发现的绕过路径（禁止使用）」清单（与本报告所在的 memex CLAUDE.md 一致）

**可机器化**：高。CONSTITUTION §0.5 和 CLAUDE.md "已发现的绕过路径"清单是直接可执行的检查。

**与前三篇对比**：前三个 wiki 也都有 memex 权限边界问题，但没有触发过宪法层修订。aima 同时触发了三层防御失败，是第一次让用户意识到「**判断依据必须是写入效果，而非调用的工具名**」——这条话现在写进了 memex 主 CLAUDE.md。

---

### 1.3 PN 引注格式漂移：`[PN=(NNN-PPP)]` 反复出现（feedback_pn_format）

**症状**：Claude 在 person/algorithm/model 多类型页面中反复写出 `[PN=(001-127)]` 这种"双层包装"格式。

**baojie 触发**（user-level memory `feedback_pn_format.md`，3f776951 → 530a1a84 桥接，2026-05-19）：

> "[PN=(001-166)] 这样的格式是错误的"

—— 6 个页面被 sed 批量修复，错误"在不同类型页面反复出现"（原话：The mistake was made repeatedly across different page types）。

**正确格式只有一种**：`(NNN-PPP)`，无方括号、无 `PN=` 前缀。

**根因**：Claude 内部表征 PN 时为了让自己"看清楚"，加了显式 prefix `PN=`，又叠了一层 `[...]`。这是**模型给自己留 reasoning marker 但泄漏到正文**的典型错误。前三个 wiki 没出现过——它们 PN 用 `（…）` 半角/全角圆括号，但没像 aima 一样在多种类型间反复。aima 词条类型 13 种，每种 schema 各自调用 PN 不同次，给"自创格式"留足了空间。

**修复**：
1. 6 页 sed 批改
2. user-level memory 落条：`feedback_pn_format.md`
3. **RFC-aima-0065** 把 PN 格式订进 CONSTITUTION；**RFC-aima-0078** 把 `pn_patterns.py:50 RE_PN = RE_PN_FULL` 改为语言感知（en→半角、zh→全角）；**RFC-aima-0051** 修 `pn-citation` 插件让它认半角

**可机器化**：高。`grep -rE '\[PN=' wiki/pages/` 即可。已是 QUO7 lint 的标准检查项。

**与 ai-history 对比**：ai-history 的 PN 错误形式是「PN 越界」（如 `(24-708)` 第 24 章没 708 段），属于「数据错误」。aima 的 PN 错误形式是「自创双层格式」，属于「**模型 reasoning marker 泄漏**」——前者机器可查，后者必须制度禁令 + 模板示例同时压制。

---

### 1.4 半角 vs 全角括号——英文 wiki 的格式漂移

紧接 1.3，但严重程度独立。

**症状**：英文 wiki 的 PN 引注应该用半角 `(NNN-PPP)`，但 `pn-citation` 插件硬编码只识别全角 `（NNN-PPP）`，导致英文 wiki 写半角时插件不识别、写全角时违反 CHK6（英文 wiki 用半角）规范——两难。

**baojie 触发**（RFC-aima-0051 / RFC-aima-0078 背景）：本周多次自动 wikify 后页面有时全角有时半角混杂。最直接的对话证据是 RFC-aima-0050（2026-05-18）：用户点开 `turing-test` 页面发现 "全部使用 `[NNN-PPP]`（章节页段落锚点格式）而非 `(NNN-PPP)`（引注格式）"。

**根因**：QUO7 已正确定义两类位置（章节页用方括号、引注用圆括号、英文用半角、中文用全角），但：
- `pn-citation/index.js:21` 正则只匹配 `（…）`
- `pn_patterns.py:50` `RE_PN = RE_PN_FULL` 全角
- LLM 看不到客户端只支持哪一种，就按 schema 文档"随便挑"

**修复**：RFC-0050 / 0051 / 0078 一组三连——分别从生成层（schema）、渲染层（插件）、校验层（patterns.py）打补丁，三者必须同步改。

**可机器化**：高。`grep -E '（\d+-\d+）' aima/wiki/pages/` 命中即报警（英文 wiki 不应有全角）。反向同理。

**与 ai-history 对比**：ai-history 是中文 wiki 用全角，无漂移问题。aima 是第一个 **WIKI_LANG=en** 实例，半角/全角矩阵第一次被点亮。前三本书没有这个维度。

---

### 1.5 编辑 wiki 页面没留下 revision（**RFC-0070 wiki revision 语义混淆**）

这是 05-19 16:48 触发的连环事故。

**症状**：Claude 用 `Edit` / `Write` 工具直接改了 9 个页面（albert-einstein / alec-radford / alon-halevy / alonzo-church / andrew-mccallum / bayesian-network / bert / david-blei / latent-dirichlet-allocation），**全部没有进 `wiki/history/` 的 .jsonl 增量链**，也没进 `recent.lite.jsonl` / `recent.diff.jsonl`。

**baojie 触发**（3f776951，2026-05-19T16:41:48–56）：

> "我说的是 git revision" —— Claude 误以为问 git
>
> 16:41:56："我说的是 wiki revision" —— 第二轮纠正

—— 这是 RFC-aima-0070 的诞生现场。**"revision" 在 wiki 上下文中默认指 wiki page revision，不是 git 历史**。

随后 16:58:09：

> "修复之前没有留下 revision 的页面的 recent 和 history 记录"

—— 9 页都得补回 history。

**根因**（Claude 自查，3f776951 16:48 /why 报告原文）：

> "根本原因：直接用 Edit 工具写文件，跳过了 wiki 的 revision 追踪机制。这个 wiki 的 revision 存储在 wiki/history/（.jsonl 增量链）和 wiki/recent.lite.jsonl / wiki/recent.diff.jsonl 中，需要专门的工具或流程来写入。"
>
> "**为什么会发生**：aima 项目没有 edit_page.py 或 record_revision.py 脚本（这些在 shiji-kb 中有但未迁移过来），实际的 revision 由 butler 的 build 流水线处理。我不知道 revision 怎么手动记录。"

四层断裂（RFC-0071 §Problem 总结）：
1. **脚本位置不可发现**：CLAUDE.md 声明 `MEMEX_ROOT="$HOME/memex"` 但没说脚本具体在 `$MEMEX_ROOT/wiki/scripts/edit_page.py`
2. **每次启动不强制加载**：session 开头不读 `$MEMEX_ROOT/wiki/session-init.md`
3. **Edit/Write 工具仍开放给 wiki/pages/**：hook 不拦
4. **revision 语义没立法**：用户说 "history" 默认 → git history

**修复**：RFC-0070（语义立法）+ RFC-0071（执行保障：CONSTITUTION §0.6「共享脚本约定」+ wiki session-init.md + CLAUDE.md 加「wiki 页面编辑规则」）。

**可机器化**：高。
- L1：扫一次 git working tree 中 wiki/pages/ 改动 vs `wiki/history/` 增量链增长，二者不一致即报警。
- L2：session 开始时强制 cat `session-init.md`，不读不让 Edit。

**与前三篇对比**：前三个 wiki 都用 `edit_page.py` 顺畅，没暴露这层。aima 是从 honglou fork 的 schema 子集但**没 fork edit_page.py 脚本**——继承不全是 aima 的结构性历史债务，本周连补 RFC-0070/0071/0078 才补齐。

---

### 1.6 配图逻辑错误（**RFC-0019 page-marker 之外的另一类**）

**症状**：05-18 21:41 baojie 让 Claude "给已经有的页面，去 chapter 里找，和这个页面最相关的插图，附到这个页面去"，Claude 用"页面标题关键词 vs 图片文件名/位置匹配" 跑了 337 页，配上一堆图。

**baojie 触发**（3f776951，2026-05-18T23:09:58.766Z）：

> "你插入的图很多都不太对。**插入图的逻辑是完全错误的**，应该根据**图的 caption 和紧邻的上下文**来决定。"

—— 五个字「完全错误」，要求重做。紧接着 23:10 补刀："没有直接相关的页面就不要配图"。

**根因**：Claude 的默认配图启发是 "标题 ∩ 文件名"，这在 AI 教科书语料下几乎随机——一张 "Figure 3.7: A* 搜索树" 的图，会因为页面叫 "search" 而被错误塞到任何含 "search" 字样的页面。**正确做法是看图的 caption 文本 + 紧邻段落语义**，再决定挂到哪里。

**修复**：用户要求把这一过程总结成一个 RFC，请 memex 修正或新建 gene "根据描述到原文中寻找配图"。这是后来 IMG2/IMG3 系列 gene 的诞生现场。

**可机器化**：中。
- L0：扫每张图，提取 caption 文本，做关键词命中 → 候选页面集合。
- L1：再用 SentenceTransformers 做 caption ↔ page summary 的语义匹配（aima 本周新装的 `~/.venv/memex` 环境）。
- L2：人审。

**与前三篇对比**：honglou/tongjian 都是纯文本，无图。ai-history 配图困难但配图模式以"按章节走"为主，没出现 caption-driven 配图的需求。aima 是第一个真正需要"按图说话"的语料。

---

### 1.7 双端架构事故：线上不能加载（**05-21 cloudflare-pages 事故**）

**症状**（b88c5371，2026-05-21T12:27:37.949Z）：

> "https://aima.memify.wiki/wiki/ 不能正确载入"

紧邻这事故还有同 session 21:34（前一天的）："http://localhost:2020/#Chapter-17 这一章很多段落没有被渲染"。

**根因**：两个独立但同根问题——
1. **PH_PAR 正则过度匹配**（RFC-aima-0072 题目就是 "semantic-block ph-para re overreach"）：把章节段落里的 `:::par` 块吃掉
2. **线上 vs 本地引擎不一致**：本地 daemon 走 `serve.js` fallback 从 memex 引擎目录拿 JS/CSS；线上 cloudflare-pages 走仓里 docs/wiki/，缺哪个文件直接 404

**修复**：RFC-0072 修 PH_PAR；RFC-0074 新增 CHK11/VER1（首页/部署可访问性 6 层核验：L1 HTTP → L2 静态资产 → L3 数据文件 → L4 配置文件 → L5 plugin → L6 JS 渲染）。

**可机器化**：高。CHK11 已是标准 gene，每次 Phase 9-E 完成时机器跑 L1–L5。

**与前三篇对比**：前三个 wiki 部署方案各异（honglou 用 docs/wiki/ + GitHub Pages，tongjian 用 subtree，ai-history 也是 GitHub Pages 但 build 在本地），但都是**单端**——只要本地能跑，线上一定能跑。aima 是第一个把 **「本地引擎自由 vs 线上构建产物刚性」** 矛盾点亮的 wiki。

---

### 1.8 BIRTH/GROW 半成品："只留 check 不实例化" 反面教材

**症状**：05-25 走 `/grow init 0` 时，Claude 把 GROW.md 的 Phase 0 写成"只列 `[ ]` 状态，不填具体数值"——典型如：

```
- [ ] state 文件存在且 schema 合法
```

—— 没填实际的 `phase=` / `round=` / `current_type=` 数值。

**baojie 触发**：本 session 没有原话，但 user-level memory `~/.claude/memory/feedback_boot_auto_instantiation.md` 明确总结：

> "BIRTH.md 不能只留 check，liangjing 那种半成品是错误的"

aima 是这条规则的**前案**（liangjing 是反面教材，但 aima 也踩过一次，被 `/comply grow 0` 检出）。05-25 09:24 `/comply grow 0` → 09:32 "修改" → 09:33 才重新 `/grow 0`。

**根因**：`/grow init phaseN` 的 Step 1 要求"从 `$MEMEX_ROOT/GROW.spec.md` 复制对应 Phase 的规范内容，**用本项目已知参数填写具体值**，所有 `[ ]` 改为 `[x]`"。Claude 经常做到第二步就停了——填了模板形状，但留了占位符。

**修复**：把 `/grow init` 三段式（init → comply → run）改成强制顺序；任何 Phase 节里出现 `[ ]` 而没有具体数值的，`/comply` 判 fail。

**可机器化**：中。`grep -E '^\s*-\s*\[\s*\]' GROW.md` + 检查同一行是否含"占位"标记。

---

### 1.9 算法/术语英中一致性（**AI 教材特殊性**）

**症状**（3f776951，2026-05-19T16:09:02.647Z）：

> "页面中**陈述你用了中文**，可是原文是英文啊"

aima 是英文 wiki，但 Claude 在写 person 页面的描述节时常常无意识地用中文写——因为它的 think trace 是中英混合，输出时漏写一行 "all in English"。

**根因**：WIKI_LANG=en 只声明在 `local/config.md`，没有在每个 schema 模板顶部强制提示。butler 跑批时，跑到第 N 页才被用户截断。

**修复**：RFC-0069（diff 页面 UI 文字、edit summary 都跟 wiki 默认语言走）；schema 模板顶部加 "All prose in English." 横幅；CHK6 lint 扫描汉字命中。

**可机器化**：高。`grep -lE '[一-龥]' aima/wiki/pages/` 命中即报警（白名单：作者中文姓名、引文）。

**与前三篇对比**：tongjian/honglou/ai-history 都是中文 wiki，无此问题。aima 第一次让 **「输出语言一致性」** 成为一类检查。

---

### 1.10 陈述性事实幻觉（**RFC-0073 CHK7**）

这是 aima 独有的高阶问题。

**baojie 触发**（3f776951，2026-05-19T09:48:46.481Z）：

> "我们现在检查**陈述性事实幻觉**（即非引文部分 AI 编造的叙述）请扫描现有页面，先找到一个例子"

随后 09:51:16："再找 4 个类似例子"，09:54:11："继续"，09:59:05："请修复这些错误，并记录你的修复过程到 log"。

**症状**：页面 prose 中包含书中不存在的知识：
- 事实错误（年份/人名/术语张冠李戴）
- 引文归因错误（blockquote 正文正确但附属的"X 首次提出了 Y / Z 是领域中最具影响力的 W"不准确）

第一个被找出来的例子是 `alec-radford` 页面（OpenAI 的 GPT 作者之一）；其余 4 个在 session 内被定位。

**根因**：butler 在用 schema 跑批时，会用模型自有知识填 "Contributions / Significance / Historical Context" 等节——这些节没有 PN 强约束（PN 只标到引文），就成了幻觉的温床。QUO23（关键词+语义验证）只能查 "有 PN 的断言" 的归因是否正确，**对没有 PN 的陈述完全失效**。

**修复**：RFC-0073 新增 **CHK7-content-truthfulness-sampling** 基因 —— 随机抽 N=100 句（非人物页加权），人工/LLM 二次复核。手动跑一遍 770 页发现 5–6% 事实偏差率。

**可机器化**：中。CHK7 标准化了"随机抽样 + 三档严重度（severe / moderate / mild）"流程，但最终判定依然需要 LLM 或人工。

**与前三篇对比**：前三个 wiki 也有幻觉，但模式不同——honglou 是"破折号滥用"和"叙事功能式废话"，tongjian 是"颗粒度违规"，ai-history 是"OCR 错字 + 错链"。aima 是第一个把**"模型用自有知识填非引文节"**这个问题正名为 CHK7。

---

### 1.11 单词式 wikilink vs 短语式 wikilink（**复合词错链**）

**症状**（ce61acc2，2026-05-18T20:35:56.884Z）：

> "存在类似 **Turing test 这样整体概念，却只链接了 Turing**"

页面正文写 `Turing test` 时，wikify 脚本只命中单词 `Turing`，把它链到 `alan-turing`，没识别整个 `Turing test` 是另一个独立词条。

**根因**：wikify 的命中顺序是"最短优先"（从短到长扫表），导致复合词被前缀贪婪吞掉。

**修复**：wikify 算法改"最长优先"——按 page slug 长度倒序扫描，长 slug 优先匹配。

**可机器化**：高。RFC-0052 同时给出英文 wiki wikilink 显示约定（slug `alan-turing` ↔ label `Alan Turing`），机器可比照 pages.lite.json 的 label 字段做匹配。

**与 ai-history 对比**：ai-history 也踩过这个坑（"玻尔→玻尔兹曼错链事故"），但中文复合词靠汉字成串相对容易区分。英文 wiki 因为大小写+空格分词，复合词错链概率高。

---

### 1.12 butler 一轮一页 vs 一轮十页

**症状**（3f776951，2026-05-19T21:34:24.904Z）：

> "/butler 你要**重新执行这一轮**，**一轮需要 10 个页面，不是一个**"

butler 第一轮 QUO23 只跑了 1 页。

**根因**：butler 在没明确 batch size 时取最小值 1。前三个 wiki 也有这问题，但都是在 wiki memory 里用"每轮至少 N 页"软约束。aima 这次直接抬到强约束：每轮 10 页，没到不算一轮。

**修复**：user-level memory `feedback_butler_min_batch.md`：

> "不能一轮一页，batch_n 公式追加最小下限 5"

batch_n = max(5, ceil(候选数 / 期望轮次)) —— 这一公式来自 aima。

**可机器化**：高。轮结时检查 `built_pages` 数 < min(batch_n, 候选数)，判 fail。

---

### 1.13 RFC 提交状态未审计（**RFC-0080 ADM6 基因诞生**）

**症状**（feea4dfb，2026-05-26T10:23:20.962Z）：

> "你还有 rfc 没有提交 issue 吗"

随后 10:24:51：

> "大部分应该都提交过啊，你再检查一下"

10:30:20："你的检查逻辑是什么"——用户察觉 Claude 的检查算法有缺陷。

11:19:05："你把正确的逻辑总结为一个 ADM gene，提交 rfc 给 memex"

—— RFC-aima-0080 诞生：ADM6-rfc-submission-audit 基因，定义标准"扫本地 ref/rfc/ + 拉 GitHub issue 列表 + 对账"流程。

**根因**：80 个 RFC 累积时，人工对账容易漏。Claude 之前用的检查算法是 "看 RFC 文件 frontmatter 里的 issue 字段"——但这字段经常没填（写完 RFC 文件就忘了回填）。

**修复**：ADM6 强制以 GitHub issue 标题/正文反向拉，与本地文件名 `rfc-aima-NNNN-slug` 对账。

**可机器化**：完全机器化，已是 ADM6 gene。

**与前三篇对比**：tongjian 只发了 RFC-0001 → 0005 五个，没这压力。aima 80 个 RFC 是把"RFC 治理"也压成了一类工程问题。

---

### 1.14 :::query 块语法静默失效（**RFC-0065**）

**症状**：15 个 person 页面里 `:::query`（无空格）被 markdown 当普通文字渲染，semantic-block 插件正则 `^:::[ \t]+(\w+)` 要求**至少一个空格**。

**根因**：生成脚本和 butler 写 `:::query` 时没加空格——插件文档没把空格要求标显眼位置。

**修复**：RFC-0065 同时改文档（生成规范）+ 存量修复（15 页改为 `::: query`）。

**可机器化**：完全机器化。`grep -rE '^:::\w' wiki/pages/` 命中即报警。

---

### 1.15 backfill_recent.py 的 ROOT 未定义（**RFC-0066，BIOS phase 8 阻塞器**）

**症状**：`backfill_recent.py` 跑出 `NameError: name 'ROOT' is not defined`，**阻塞 BIOS Phase 8 完成**。

**根因**（user-level memory `project_backfill_bug.md`）：

> "Refactor commit 9e6cc5d (2026-05-17) moved LOG_DIR to `get_logs_recent()` but left two `ROOT` references on lines 42 and 164 that should be `WIKI_ROOT`."

ADM1 review 时还发现第 49 行也有同样问题（RFC 没提到）—— 一并修复。

**修复**：memex commit d03e51b 修 ROOT → WIKI_ROOT 三处。

**可机器化**：高。pylint / pyright 静态检查。

**与前三篇对比**：前三个 wiki 没用 `backfill_recent.py` 这条 phase 8 步骤。aima 是第一个完整跑完 Phase 8 检查清单的 wiki，因此第一次踩到这个 bug。

---

## 2. 典型 case study：QUO23 vs QUO24 的本地 gene 蒸馏

这是 aima 本周最有方法论价值的一段闭环。

### 2.1 起点

2026-05-19 09:48，baojie 让 Claude "我们现在检查陈述性事实幻觉"。Claude 修了 5 页幻觉，然后用户说（3f776951，2026-05-19T14:25:22.100Z）：

> "现在我们要对现有的每一个页面的每一个 pn，做验证，请寻找到合适的 gene，先做一个例子"

14:28:44：

> "你自己不要写脚本，去 gene readme 寻找合适的 gene"

—— 第一条纪律：**先用已有 gene，不许随手造**。Claude 找到 memex 共享 gene `QUO23-inline-pn-assertion-verify`，先在一页 LDA 上跑，发现 QUO23 期望 blockquote 格式，aima 用 inline PN——但 cov_w（关键词加权覆盖）方法依然有效。

### 2.2 假阴性率暴涨问题

跑了几页后，Claude 报告 "**英文 QUO23 假阴性率极高**"（3f776951，2026-05-19T21:45:43.366Z）：

> "英文 QUO23 假阴性率极高 —— 除了降低阈值，有什么其他算法的改进余地"

用户没接受"降阈值"这种偷懒方案，要求深算法改进。Claude 提出三种思路：(1) 加 stemming（英文词形还原），(2) chapter coherence 加权（断言所在章节命中加分），(3) 语义 diff（用 sentence-transformers）。

### 2.3 sentence-transformers 全局环境

随后用户决定（3f776951，2026-05-19T21:55:07.551Z）：

> "我可能需要在所有的项目都要用 SentenceTransformers，所以**不需要装在一个项目的 venv 里，要全局都能用**"
>
> 21:56:19："见一个环境叫 memex，都装在那里"

—— 这是首次为多 wiki 共享 venv 立法。后续 ai-history、tongjian 也都用 `~/.venv/memex` 跑 ST。

### 2.4 算法迭代：三层混合

Claude 写了 `/tmp/quo23_final.py`：三层混合（chapter coherence + weighted keywords + semantic diff）。22:09 用户问 "你这个最优做法，准确率如何"。23:21 用户："你先写一个本地版本的 QUO23 和本地脚本，再扩大规模测试。"

23:49:28，用户提出一个反直觉建议：

> "能不能不用任何关键词匹配，**直接问大模型**，这句话出处应该是本章哪个 PN？如果不在本章，最可能在哪里？然后去哪里定位"

—— 即纯 LLM 版本。

第二天 09:07 baojie 让 "列举几种不同方法的 F1 值比较"，09:10 "随机挑 10 个页面，再测试一遍所有方法，汇总 10 个页面的数据的统计"，09:22 给出关键约束：

> "**召回率要求高于精确度**，要找到尽可能多的错误，后面可以用大模型再做一次过滤。用这个思路再调整一下"

—— 这是 QC agent 的设计哲学：**宁可错杀，不可漏放**（two-stage：F1 看 recall，错杀给二阶 LLM 兜底）。

### 2.5 本地 gene 覆盖

10:00:49：

> "**先保存为本地 gene 版本 覆盖远程同 id gene**。在本地测试有效后再提交"

—— 这是 "local/gene/QUO23-inline-pn-assertion-verify.md" 的诞生现场，开启了 **「本地覆盖共享 gene」** 模式（RFC-aima-0064 文档化）。这条机制本周被反复使用：QUO24 也走这条。

### 2.6 QUO24 对比实验

后面用户又让 Claude 设计 QUO24（BM25 + Dense + RRF + CrossEncoder 混合检索），在同 31 页上对比 QUO23。结果（user-level memory `QUO24-vs-QUO23-comparison.md`）：

> "QUO23 dominates on every metric — best F1=0.78 (cov_w<0.25) vs QUO24's 0.62 (no reranker)."

结论：**QUO24 gene 标记 `applicable: false`，只留作参考**。

**方法论沉淀**：
1. 写本地 gene 覆盖共享 gene（不污染上游）
2. 多算法 head-to-head（F1 + recall + precision 同时报）
3. 失败也留 gene（用 `applicable: false` 而不是删）—— 让后人不重复

### 2.7 全量 770 页跑批

20:13 起，用户用 `/butler 现在用 QUO23, 对所有还没有处理过的页面, 每 10 个页面一轮，进行全面 PN 查验`。R71–R146 共 76 轮把 770 页跑完，产出 R71–R146 gene-express 日志、修了 31 页 22 个 PN 错误。

**这个 case 给 QC agent 的启示**：
- 任何"批量审计"任务，**先在小集合（10–30 页）上多算法对比**，再选最优全量跑
- 失败方案保留 gene 文件，注释 `applicable: false`，**不删**
- 阈值参数（cov_w<0.25 这种）必须有 5+ 轮压测数据支持
- 用户的约束 "召回率要求高于精确度" 是反直觉但正确的——它把 QC 拉成 two-stage filter（机器粗筛 + LLM/人工细筛）

---

## 3. 质量判断的依据——AI 教材语境下的"算法正确性 + 术语精度"

aima 与前三本书的判断标准有两条结构性不同。

### 3.1 算法正确性

AI 教材的核心知识载体是**算法（伪代码 + 复杂度）和模型（结构 + 推断 + 学习）**。这两类页面有独特的可验证性：

- algorithm 页面必含 `## Pseudocode`、`## Complexity` 节
- model 页面必含 `## Structure`（组件表 `| Component | Symbol | Description |`）和 `## Inference and Learning`（任务表 `| Task | Method | Complexity |`）
- 任何与教材伪代码不一致的页面（如 BFS 漏写 frontier 初始化、A* 把 heuristic 写成 cost）直接判 fail

`local/memory/project_pilot_quality.md` 给出 standard 档量化标准：**PN≥5，H2≥5，跨章 NNN≥1**。

### 3.2 术语精度

英文 AI 术语翻译/对应稳定性（"reinforcement learning" 不能写成 "增强学习"、"agent" 不能写成 "代理人"、"utility" 不能写成 "效用值"）—— aima 是英文 wiki，但用户在 1.9 里指出过几次中文泄漏，term database 必须以 RNG 原书为准。

CHK7 gene（§1.10）把这类问题命名为"陈述性事实幻觉"，与 QUO23（PN 关键词覆盖）和 QUO24（混合检索）共同构成 aima 的**三层质量门**：

| 层 | 检查对象 | 工具 | 故障率 |
|---|---|---|---|
| L1 PN 格式 | 引注格式、半全角 | QUO7 lint / pn_patterns.py | <1% |
| L2 PN 对齐 | 断言 ↔ 段落内容覆盖 | QUO23 | 5–10% |
| L3 事实真伪 | 非引文陈述 | CHK7 抽样（人工/LLM） | 5–6% |

### 3.3 双语 vs 英文为主

最后一条隐式标准：**aima 是英文 wiki**——schema 模板顶部必须强制 "All prose in English"，中文片段只有作者名（罗素/诺维格中文译名）和直接引文允许。CHK6 lint 扫汉字命中。

---

## 4. 新人 curator 检查清单

按时间顺序：

### 4.1 立项阶段
- [ ] WIKI_LANG 已写入 `local/config.md`（en 或 zh）
- [ ] 端口号定了（建议成书年；aima=2020）
- [ ] DEPLOY_TARGET 已决策（cloudflare-pages / github-pages / droplet+subtree）
- [ ] PN 映射表生成（章号 NNN 分配，前言用 P0x）
- [ ] 类型体系定（最多 10 余种，避免宽泛 `concept` 桶）
- [ ] 安全规则：`.claude/settings.json` 已有 memex deny 规则；`restrict_to_project.py` hook 装好

### 4.2 BIRTH 阶段
- [ ] BIRTH.md 每个 Phase 节都"完全实例化"——不留 `[ ]` + 占位符；用本项目已知参数填具体值
- [ ] 每个 Phase 完成必跑 `/comply phaseN` 判通过
- [ ] PN 赋号后跑 QUO7 lint
- [ ] Pilot 阶段每类型至少跑 r1/r2/r3 三轮反思，写 pilot-reflect-{type}.md
- [ ] Phase 8 完成必跑 `backfill_recent.py`（注意 RFC-0066 ROOT bug 已修，应正常运行）
- [ ] Phase 9-E 首页验证强制走 CHK11/VER1 六层检查

### 4.3 butler 阶段
- [ ] 每轮 batch ≥ 5 页（aima 立法）；首次 `/butler` 后查 `logs/butler/actions.jsonl` 确认
- [ ] butler 不能直接 `Edit` / `Write` 改 wiki/pages/；必须走 `$MEMEX_ROOT/wiki/scripts/edit_page.py`
- [ ] 编辑后必有 `wiki/history/*.jsonl` 增量链；不一致即报警（RFC-0070）
- [ ] 类型枚举顺序：先把人物（person）、章节、参考文献 枚举到饱和，再上 misc/algorithm/model
- [ ] 跑 QUO23 全量审计，阈值取 cov_w<0.25（aima 最优）

### 4.4 RFC 治理
- [ ] **不允许写本地 fallback**——任何"如果 memex 不让改 / 临时本地记录"句式直接删
- [ ] RFC 文件名 `rfc-{wiki}-NNNN-{slug}.md`；NNNN 递增不复用
- [ ] 每个 RFC 提交后 frontmatter 回填 `issue:` 字段；定期跑 ADM6 对账
- [ ] 涉及 memex 路径的修改一律走 `/rfc`，禁用 `Edit/Write` 直改

### 4.5 双语/英文一致性
- [ ] schema 模板顶部加 "All prose in English"（英文 wiki）/"全文中文"（中文 wiki）
- [ ] CHK6 lint 扫页面正文非允许字符（英文 wiki 扫汉字、中文 wiki 扫长串拉丁字母）

### 4.6 双端架构
- [ ] 本地 daemon (`wiki-daemon.sh start`) 跑通 ≠ 线上跑通
- [ ] 每次 push 后跑 CHK11 L1–L5 对线上做 curl 检查
- [ ] L6 浏览器人工检查必须留截图

---

## 5. 给 QC agent 的可机器化检查清单

排序按"自动化程度从高到低 + 拦截价值"：

| ID | 名称 | 算法 | 触发时机 |
|---|---|---|---|
| QC-A1 | PN 格式漂移 | `grep -rE '\[PN=' wiki/pages/` | edit 后、commit 前 |
| QC-A2 | PN 半全角与 WIKI_LANG 不符 | grep `（\d+-\d+）` vs `WIKI_LANG=en` | edit 后 |
| QC-A3 | wiki/pages 改动无对应 history 增量 | git diff vs wiki/history/ jsonl | commit 前 |
| QC-A4 | RFC 本地 fallback 嫌疑 | grep "如果.*无法.*memex" / "本地记录" ref/rfc/ | RFC 提交前 |
| QC-A5 | memex 路径写操作（变量参数） | AST 扫描 Python `open(var, 'w')`，检查 var 来源是否含 memex | hook PreToolUse |
| QC-A6 | `:::query` 块缺空格 | `grep -rE '^:::\w' wiki/pages/` | edit 后 |
| QC-A7 | BIRTH/GROW.md 含未填占位 | `grep -E '^\s*-\s*\[\s*\]' BIRTH.md GROW.md` 并要求同行有数值 | /comply 时 |
| QC-A8 | 英文 wiki 页面正文含汉字 | grep 汉字命中 +白名单 | edit 后 |
| QC-A9 | wikify 后短词覆盖了长词 | 比对 wikify 前后，复合词 `\b<token1>\s+<token2>\b` 必须比单 token 优先 | wikify 后 |
| QC-A10 | butler 一轮少于 5 页 | logs/butler/actions.jsonl 检查 batch size | butler 轮结后 |
| QC-A11 | RFC 提交对账缺漏 | ADM6 gene：扫 ref/rfc/ + 拉 GitHub issue 对账 | 周度 |
| QC-A12 | 首页/部署 L1–L5 验证 | CHK11/VER1 gene：HTTP 200 + 大小 + JSON parse | publish 后 |
| QC-B1 | PN 断言 ↔ 段落覆盖（cov_w） | QUO23 三层混合 | 周度全量 |
| QC-B2 | 非引文陈述事实幻觉 | CHK7 随机抽样 + LLM 验证 | 月度 |
| QC-B3 | algorithm 页面缺 Pseudocode / Complexity 节 | section header 扫描 | edit 后 |
| QC-B4 | model 页面缺 Structure 组件表 | 表格 schema 扫描 | edit 后 |

A 系列是 100% 机器化、零误报；B 系列需要 LLM/语义模型；都来自 aima 本周踩坑沉淀。

---

## 6. 本阶段局限与对 memex 元规范的反向推动

aima 是四个 wiki 里"对 memex 上游推动最深的一个"。一个粗统计：

| 类别 | 数量 |
|---|---|
| 提交 RFC（rfc-aima-0001 ~ 0080） | **80** |
| 修了 CONSTITUTION.md 的 RFC（§0.5、§0.6、§1.3 等） | 至少 5 |
| 新建 memex gene 的 RFC（CHK7、CHK11、VER1、ADM6、IMG2 等） | 6+ |
| 修 wiki/scripts/ 上游脚本的 RFC | 8+ |
| 修 docs/wiki/plugins/ 上游插件的 RFC | 10+ |

把 §1 各类问题对照来看，aima 反向推动的元规则：

| memex 元规则 | aima 推动节 |
|---|---|
| 子 wiki 直接改 memex 一律走 RFC（不允许本地 fallback） | §1.1 |
| `restrict_to_project.py` 必须检测变量参数 | §1.2 |
| PN 格式 `[PN=(...)]` 全局禁令 | §1.3 |
| `pn_patterns.py` / `pn-citation` 插件语言感知 | §1.4 |
| revision 语义在 wiki 上下文默认指 wiki revision | §1.5 |
| 共享脚本路径强制 session-init 加载 | §1.5 |
| 图片配图必须看 caption + 上下文 | §1.6 |
| 部署后必跑 CHK11 六层检查 | §1.7 |
| BIRTH/GROW Phase 必须完全实例化，不许留半成品 | §1.8 |
| schema 模板必须有 "All prose in {LANG}" 横幅 | §1.9 |
| CHK7 随机抽样验非引文陈述 | §1.10 |
| wikify 最长优先（复合词优先于子词） | §1.11 |
| butler 每轮最少 5 页 | §1.12 |
| ADM6 RFC 提交对账标准化 | §1.13 |
| `:::block` 语法强制空格 | §1.14 |

### 本阶段局限

1. **太依赖人工"按你自己的判断推進"**：feea4dfb session 后段 50+ 条连续 "按你自己的判断推進"——agent 在 GROW Phase 3/4 阶段几乎完全自主。这种"放任"在 wiki 质量底子打好后是 OK 的，但**任何质量底子没打好的 wiki 用这模式都会爆雷**。aima 是因为前面 80 个 RFC 把规范打得密集才敢放手。
2. **CHK7 还没机器化**：5–6% 事实偏差率是手工跑出来的，CHK7 gene 沉淀了流程但二阶 LLM 自动判定还没做。
3. **QUO24 失败的教训**：通用检索管线（BM25/Dense/RRF/CrossEncoder）对**封闭语料的 PN 验证**几乎无用——AIMA 原书章节内主题密集，"看起来像"的段落太多。这是 aima 特定语料的特性，未必推广。
4. **双端架构是 1 vs 1，未来要 1 vs N**：本周只跑通了 cloudflare-pages 一种线上方案。droplet+subtree 还是计划。aima 的 deploy spec 写得太"硬"（DEPLOY_TARGET 是固定字符串）—— 未来灵活性不够。
5. **80 个 RFC 已经触发治理压力**：ADM6 是后置应对，但 80 个 RFC 一周内堆出来本身是疼点——元规则改动太频繁，子 wiki 难以全量同步。memex 需要一个 RFC 节奏控制机制（如"周度合批"）。

### 与前三篇对比一句话总结

- **honglou**：修辞洁癖（破折号、叙事功能式废话）
- **tongjian**：颗粒度纪律（PN 慢慢做、日志方向、散文/诏令全文）
- **ai-history**：源头清洁（PDF→MD 预处理、OCR 形近字、错链）
- **aima**：**反向压测 memex 元规范**（80 个 RFC、双端架构、双语料、教材算法/术语、CHK7 / CHK11 / ADM6 三类新基因诞生）

aima 把 wiki 与 memex 之间的元关系第一次定性、定量、定纪律。它是四个 wiki 里唯一一个"反过来塑造母系统"的实例。
