# Memex Skills — 共享 Skill 注册表

本目录是多 wiki 项目的 **skill 共享中心**。各子 wiki 应通过 symlink 引用此处的 skill，避免副本分歧。

## 使用方式

```bash
# 在子 wiki 中创建 symlink（以 evolve 为例）
ln -s /home/baojie/memex/.claude/skills/evolve \
      /path/to/wiki/.claude/skills/evolve
```

目前只有 **aima** 完整使用 symlink；其余 wiki 为本地副本，存在版本漂移风险。

---

## 技能速查表

| Skill | 触发 | 功能简述 | 有参数 | 自动 commit |
|-------|------|---------|--------|------------|
| `beaver` | `/beaver` | 文本转结构化 wiki 页面 | 文件路径 / `--loop` | 否 |
| `boot` | `/boot` | 执行 BIRTH.md 推进 wiki 建设 | `phaseN` / `init phaseN` | 否 |
| `butler` | `/butler` | 管家永续 loop（两队列系统） | 无 | 是（每 17 轮） |
| `chapter-scan` | `/chapter-scan` | 逐章扫描发现遗漏实体 | 章节号 / `--reset` | 否 |
| `commit` | `/commit` | 分组生成中文 commit 消息 | `--auto` | 是（auto 模式） |
| `comply` | `/comply` | 语义合规检查（T/L/V + C1-C9） | 文件路径 / `--fix` | 否 |
| `daily` | `/daily` | 补齐缺失的每日工作日志 | `YYYY-MM-DD` | 否 |
| `editor` | `/editor` | 编委审稿（butler 质量检查） | 数量 / 页面名 | 否 |
| `enrich` | `/enrich` | 升级页面质量一档 | PAGE / 目标档位 | 否 |
| `evolve` | `/evolve` | 读取 memex 通知同步变更 | N / URL / 文件路径 | 是 |
| `grow` | `/grow` | 推进 GROW 增长流程 | `phaseN` / `status` / `init` | 通过脚本 |
| `msg` | `/msg` | 生成中文 commit 消息草稿 | `X`（关键词） | 否 |
| `open` | `/open` | 用系统编辑器打开文件 | 路径 | 否 |
| `rfc` | `/rfc` | 提交 RFC 到 memex GitHub | 文件路径 / 文字描述 | 是 |
| `rfc-process` | `/rfc-process` | 处理 RFC issue（ADM1→2→3） | `N`（issue 号） | 是 |
| `serendipity` | `/serendipity` | 随机抽种子页，发现缺口并补齐 | 关键词 | 否 |
| `why` | `/why` | 系统性诊断和纠正错误 | 错误描述 | 否 |
| `wiki` | `/wiki` | 一键发布（重建注册表→commit） | 无 | 是（授权） |

---

## 技能使用指南

### /beaver — 文本转 wiki 页面

将任意文本来源（书籍、文档、笔记、语料）转化为结构化 wiki 百科页面。

**调用方式：**
- `/beaver <文件路径>` — 单次处理完整输入（适合 <10 万字符）
- `/beaver --loop <文件路径>` — 永续迭代模式，分批处理长文本

**核心规则：**
- 识别三种知识类型：narrative（叙述型实体页）、fact（列表/表格型）、skill（程序型 how-to 页）
- 三层查重策略：精确匹配 → 别名匹配 → 模糊匹配
- 超过 10 万字符必须按段落边界切分，每批 ≥2 万字符
- 每批执行三次扫描（narrative → fact → skill）
- 每轮结束时将反思追加到 CHANGELOG.md
- 禁止捏造内容

**依赖：** `wiki/scripts/add_page.py`、`wiki/scripts/edit_page.py`、`wiki/public/pages.json`

---

### /boot — 执行 BIRTH.md

启动或继续 BIRTH 流程以建立 wiki。

**调用方式：**
- `/boot` — 读取 BIRTH.md，找到第一个未完成的 Phase 继续执行
- `/boot phase3` — 强制执行指定 Phase
- `/boot init phase2` — 初始化模式（先补全前面 Phase，再实例化目标 Phase）

**核心规则：**
- `init phaseN` 三步按序：补全 Phase 0 至 N-1 → 实例化 Phase N → 合规检查
- 遇到需人工确认的步骤时暂停
- 补全先前 Phase 时保留本地已有的实际记录

**依赖：** `BIRTH.md`、`$MEMEX_ROOT/BIRTH.spec.md`、`LAW.md`、`CONSTITUTION.md`、`local/config.md`

---

### /butler — 管家永续 loop

两队列系统（content/housekeeping），自主运行无需逐轮确认。

**调用方式：** `/butler` — 启动后持续运行

**循环节律：**
- 每轮：W1 选任务 → W2 执行 → W3 自评 → 记账
- 每 11 轮：discover + housekeeping-scan
- 每 17 轮：ADM4-commit（自动提交）
- 每 29 轮：W5 反思
- 每 37 轮：H17 覆盖扫描

**核心规则：**
- 每轮只选一个基因，对一组页面（通常 1-5 页）执行处理
- 基因表达日志：`logs/gene-express/YYYY-MM-DD-R{N}-{GENE}-{target}-{detail}.md`
- 轮次计数器：`logs/butler/round_counter.txt`

**依赖：** `local/config.md`、`$MEMEX_ROOT/skills/`（W0-W10 规范）

---

### /chapter-scan — 逐章扫描

一次只扫一章，发现遗漏的实体页面和改进建议。

**调用方式：**
- `/chapter-scan` — 处理进度文件中的下一章
- `/chapter-scan 5` — 强制扫描第 5 章（不推进进度）
- `/chapter-scan --reset` — 重置进度到第 1 章

**核心规则：**
- 扫描维度：人物姓名、系统/程序名、概念/技术、事件/会议、机构/实验室
- 按 corpus 命中数定优先级：≥3 次 → P1（完整页面），1-2 次 → P2（stub），0 次 → 跳过
- 只写队列不建页（建页由 /butler 执行）
- 进度文件：`wiki/logs/chapter_scan_progress.json`

**依赖：** `wiki/public/pages.json`、`wiki/scripts/butler/corpus_search.py`

---

### /commit — 分组提交

把项目所有变更按内容领域分组，逐组生成提交消息。

**调用方式：**
- `/commit` — 交互模式：每组输出 `git commit` 命令，用户确认后执行再继续下一组
- `/commit --auto` — 自动模式：依次对所有组自动 git add + git commit

**分组优先级：** skills > scripts > frontend > pages > history > logs > config > ref > local > other

**核心规则：**
- 禁止 `git add -A` / `git add .`
- 消息文件写入 `/tmp/gitmsg_*.txt`

---

### /comply — 语义合规检查

对任意项目文件执行三类语义检查。

**调用方式：**
- `/comply <文件路径>` — 检查并报告
- `/comply <文件路径> --fix` — 检查并自动修复机械性问题

**检查项目：**
- **T（过时错误）：** 不符合项目现状的陈述
- **L（逻辑错误）：** 文件内部自相矛盾
- **V（违宪违法）：** 违反 CONSTITUTION.md 或 LAW.md
- **C1-C9（格式检查）：** wiki 页面额外执行（破折号滥用、巨型段落、AI 链式表达等）

**--fix 修复范围：** 仅 C5（`:::` 块前空行）和 C9（`:::` 与类型名间空格），不做语义修改。

**依赖：** `skills/gene/CHK6-wiki-page-compliance.md`

---

### /daily — 补齐工作日志

对比 git 提交日期补齐缺失的每日日志。

**调用方式：**
- `/daily` — 补齐所有缺口（不补今天）
- `/daily 2026-05-23` — 补齐指定日期（允许补今天）

**核心规则：**
- 07:00 边界归属：`YYYY-MM-DD.md` 覆盖 07:00 到次日 07:00
- 日志包含：当日摘要 + 改动意义（为什么做？解决什么？影响什么交付物？）
- 不执行 git add/commit

---

### /editor — 编委审稿

检查近期 butler 工作是否违反质量规范，输出分级违规报告。

**调用方式：**
- `/editor` — 审查最近 20 条 actions.jsonl
- `/editor 50` — 审查最近 50 条
- `/editor <页面名>` — 审查指定词条

**评分体系：** 满分 100，违规扣分：严重 -10、重要 -5、一般 -2，低于 70 警告。

**直接修复项（无需确认）：** 别名过短、broken wikilink。

**依赖：** `wiki/logs/butler/actions.jsonl`、`wiki/logs/butler/queue.md`、`corpus_search.py`

---

### /enrich — 升级页面质量

将页面质量提升一档。

**调用方式：**
- `/enrich PAGE` — 升一档
- `/enrich PAGE standard` — 升至 standard
- `/enrich PAGE featured` — 升至 featured

**质量阶梯：** stub → basic → standard → featured → premium

**操作优先级：** 先补原文引用 → 再写散文 → 最后加节

**核心规则：**
- Append-Only：禁止删除或替换已有章节
- 禁止捏造原文引用
- 每段 prose ≤ 200 字，每段最多一个 `——`

**依赖：** `ref/散文质量强制规范.md`、`corpus_search.py`、`wiki/scripts/edit_page.py --enrich`

---

### /evolve — 跨 wiki 同步变更

读取 memex 变更通知，在本 wiki 中自动应用同步变更。

**调用方式：**
- `/evolve` — 自动查找本 repo issues 中最新的未关闭 memex 通知
- `/evolve 42` — 处理本 repo 的 issue #42
- `/evolve <GitHub URL>` — 处理任意 GitHub issue
- `/evolve <文件路径>` — 读取本地 .md 中的变更指令

**核心规则：**
- Step 3 预览是强制的：用户确认前绝不写入
- 不修改 `$MEMEX_ROOT` 下任何文件
- RFC 历史文件自动加入排除列表
- 只替换通知明确指定的内容

**依赖：** `gh` CLI、`git`、`wiki/scripts/skill_commit.sh`

---

### /grow — 推进 GROW 增长流程

BIRTH Phase 10 完成后调用，按 `GROW.spec.md` 推进。

**调用方式：**
- `/grow` — 读取当前阶段，执行下一步
- `/grow phase0` — 强制执行 Phase 0
- `/grow status` — 只展示状态，不执行
- `/grow init phase2` — 初始化模式

**前置条件：** BIRTH Phase 10 已完成（`local/memory/boot_summary.md` 存在）

**核心规则：**
- 禁止直接 `git commit`（通过 `skill_commit.sh`）
- 禁止写入 `$MEMEX_ROOT`（只读引用）
- 禁止用 Write/Edit 直接操作页面文件（须通过 `add_page.py`/`edit_page.py`）

**依赖：** `GROW.spec.md`、`local/config.md`、`docs/wiki/pages.json`、`logs/butler/round_counter.txt`

---

### /msg — 生成提交消息草稿

根据 git 缓存区内容生成中文提交消息。

**调用方式：**
- `/msg` — 只分析 `git diff --cached`，不执行 git add
- `/msg auth` — 先把与 auth 相关的改动加入缓存区，再生成消息

**核心规则：**
- 不执行 git commit，不主动询问是否 commit
- 消息全程中文
- 禁止 `git add -A` / `git add .`
- 消息文件写入 `/tmp/gitmsg_*.txt`

---

### /open — 打开文件

用系统编辑器打开文件。

**调用方式：**
- `/open` — 打开上次对话中产生或修改的文件
- `/open wiki/some-page.md` — 打开指定文件（支持相对/绝对路径、模糊描述）

**编辑器优先级：** subl > atom > zed > geditor > ghostwriter > glow > micro > nano > pico > marktext > typora > nvim > vim

**核心规则：**
- 只负责打开，不修改文件，不打开目录
- 编辑器缓存：`~/.cache/claude_open_editor`

---

### /rfc — 提交 RFC

提交 RFC 到 memex GitHub。

**调用方式：**
- `/rfc ref/rfc/my-rfc.md` — 提交已有 RFC 文件
- `/rfc 需要新增一个关于 X 的规范` — 自动起草 RFC 文件，保存到 `ref/rfc/`，再提交 issue

**核心规则：**
- 只处理 `status: proposed` 的 RFC
- issue 创建前必须展示标题和正文，经用户确认再执行
- 不同 wiki 有独立编号空间（`rfc-aima-NNNN` vs `rfc-shiji-NNNN`）

**依赖：** `gh` CLI，目标 repo 固定 `baojie/memex`

---

### /rfc-process — 处理 RFC issue

一次只处理一个 RFC issue。

**调用方式：**
- `/rfc-process` — 自动选最旧的 open RFC issue
- `/rfc-process 42` — 处理 issue #42

**处理流程：** ADM1 评审 → ADM2 实施 → ADM3 review → 写入 `logs/rfc/` 日志

**核心规则：**
- 仅限 memex 主仓库执行
- 非 RFC issue（标题不含 `RFC-`）自动跳过
- reject/defer 决策时关闭 issue，不进入 ADM2

**依赖：** `gh` CLI、`skills/gene/ADM1-*`、`ADM2-*`、`ADM3-*`

---

### /serendipity — 灵感发现

随机抽取 wiki 页面为种子，搜索网络发现内容缺口并补齐。

**调用方式：**
- `/serendipity` — 随机抽取 1-3 个种子页面
- `/serendipity 图灵` — 以关键词定向探索
- `/serendipity 神经网络 深度学习` — 多关键词定向

**核心规则：**
- 外部资料只提供选题灵感，词条正文须基于书中内容
- corpus 命中门槛：≥3 次 → 完整页面，1-2 次 → stub，0 次 → 不建页
- 候选话题须经 `corpus_search.py` 验证 + 对照 `pages.json` 查缺失

**依赖：** `wiki/public/pages.json`、`corpus_search.py`、WebSearch/WebFetch

---

### /why — 诊断错误

系统性诊断和纠正 bug、视觉异常、内容错误。

**调用方式：** `/why <错误描述>` — 诊断并修复

**四步思考框架（在任何检查前完成）：**
1. 找到根本原因
2. 找到其他类似错误
3. 反思为什么会发生
4. 确定未来如何避免

**快速分诊路径：**
- Step 1：系统崩溃（JS/CSS 语法、插件加载）
- Step 2：渲染/标注异常（引注、wikilink、插件渲染）
- Step 3：内容结构问题（冗余、位置错误）
- Step 4：内容完整性（缺引文、缺字段、缺链接）
- Step 5：视觉/交互问题（CSS 布局、可选中性）
- Step 6：工序/流程问题（步骤顺序）

---

### /wiki — 一键发布

运行 publish.sh 重建注册表 → git commit。

**调用方式：** `/wiki` — 完整发布流程

**核心规则：**
- 明确授权自动 commit（覆盖 CLAUDE.md 通用限制）
- 不自动 push，完成后提示用户手动 `git push`
- 禁止修改 `corpus/` 下的原文

**依赖：** `wiki/scripts/publish.sh`、`$MEMEX_ROOT/skills/gene/ADM4-commit.md`

---

## 未移植 Skills（子 wiki 专有）

以下 skill 因深度依赖特定 wiki 的数据体系，**不适合泛化到 memex**。

### `shiji-kb/map` — 谭图历史地图裁切

- **触发：** `/map PAGE`、`/map PAGE 时代`、`/map PAGE all`
- **功能：** 根据页面 `coords` 字段，从谭其骧《中国历史地图集》扫描图中自动裁切对应时代的地图截图
- **专有依赖：** 谭图扫描图源文件、`map/references/map_extents.json`、shiji-kb 的 `coords` 字段约定
- **不移植原因：** 地图源文件和坐标体系完全绑定 shiji-kb

### `shiji-kb/quote` — 史记引文补全

- **触发：** `/quote PAGE`
- **功能：** 搜索实体标注文件中对该页面的真实引用，将新引文追加到「史记引文」节
- **专有依赖：** `chapter_md/*.tagged.md`（shiji-kb 独有的标注语料）、`〖@人名〗`等标注格式
- **不移植原因：** 标注体系和语料完全专属于史记知识库

---

## 新增 Skill 流程

1. 在本目录新建 `skill-name/SKILL.md`（必须含 `name:` 和 `description:` frontmatter）
2. 在 README 的「技能速查表」和「技能使用指南」中登记
3. 在需要该 skill 的子 wiki 中创建 symlink
4. 若 skill 仅适用于单一 wiki，记录在「未移植 Skills」节，不创建 symlink
