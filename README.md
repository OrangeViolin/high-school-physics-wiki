# Memex — 自进化 Wiki 构建框架

一个通用框架，将任意大规模语料转化为结构化、互联、自进化的 Wiki——由 AI Agent 驱动。

> 名称源自 Vannevar Bush 1945 年的"记忆扩展器"（Memex）愿景。这里的机器不仅存储知识，它自主构建和精炼知识。

**衍生自生产环境 Wiki：**
- [史记知识库](https://github.com/baojie/shiji-kb) — 20,000+ 词条 · [shiji.memify.wiki](https://shiji.memify.wiki/)
- [三体 Wiki](https://github.com/baojie/three-body) — 1,200+ 词条 · [threebody.memify.wiki](https://threebody.memify.wiki/)
- [红楼梦 Wiki](https://github.com/baojie/honglou) — 2,500+ 词条，2 天建成 · [honglou.memify.wiki](https://honglou.memify.wiki/)
- [资治通鉴 Wiki](https://github.com/baojie/tongjian) — · [tongjian.memify.wiki](https://tongjian.memify.wiki/)
- [人工智能简史 Wiki](https://github.com/baojie/ai-history) — 1,700+ 词条 · [ai-history.memify.wiki](https://ai-history.memify.wiki/)
- [AIMA Wiki](https://github.com/baojie/aima) — · [aima.memify.wiki](https://aima.memify.wiki/)

---

## 这是什么？

Memex 是一个**框架**，而非应用。它提供：

1. **共享 Wiki 引擎** — 零依赖 SPA 前端（JS/CSS/插件），单 CDN 分发，所有衍生 Wiki 复用无重复
2. **插件系统** — 30+ 插件声明于 `plugins.json`，每插件标注 `localConfig: required/optional/no`，Wiki 只配所需
3. **管家 Agent（Butler）** — 永续循环 AI agent，读取语料、写作 Wiki 页面
4. **技能系统（Skill）** — 结构化 Markdown 技能文档，agent 读取并执行
5. **质量流水线** — 自动评分、反思循环、收敛检测
6. **安全约束** — Claude Code hooks 在工具调用层强制执行硬约束

接入语料，运行 `/egg`，Wiki 自我构建、自我反思、不断进步。

### 项目生命周期

```
EGG（孵化）──→ BIRTH（出生）──→ GROW（增长）
/egg            /boot              /grow
                /comply

EGG    空仓库 → git + corpus      （孵化：下蛋，准备原材料）
BIRTH  Phase 1-10 逐阶段建设       （出生：引擎→配置→语料→章节→PN→数据→类型→管家→Pilot→复盘）
GROW   Phase 0-3 螺旋增长          （增长：基线→类型扩张→知识图谱→常态化）
```

每个 Wiki 项目都走完这三个阶段：从空目录到写满词条的自治 Wiki。

---

## 核心理念

### Agent 驱动的本体论 vs. 传统知识工程

| 维度 | 传统方法（Ontology 101, 2001） | Agent 本体论（2026） |
|------|-------------------------------|---------------------|
| 模式来源 | 专家事先设计 | 从文本自底向上涌现 |
| 质量提升 | 人工审核 | 自动化反思循环 |
| 演化成本 | 高——需返工 | 低——增量、向后兼容 |
| 安全保障 | 依赖人的纪律 | 运行时约束强制 |
| 方法转移 | 论文（人读） | Skill 文件（agent 执行） |
| 规模瓶颈 | 专家时间 | 算力成本（线性于规模） |

**2001 年的难题：如何设计完美的本体。**
**2026 年的难题：如何设计有效的反思循环。**

### 六项设计原则

1. **自底向上类型涌现** — 实体类型在抽取中发现，而非事先设计
2. **多层反思循环** — 通过自动化定期自检改善质量（每 N 轮）
3. **语义模式演化** — Wikilink 从导航 → 类型化关系 → 可查询知识图谱
4. **段落编号（PN）** — 每个语料段落获得唯一 ID，支持精确引用和覆盖追踪
5. **约束强制执行** — 硬约束写在代码（PreToolUse hooks）中，而非提示词里
6. **Skill 化方法论** — 方法是 agent 可读可执行的结构化文档，而非一次性脚本

### Memex 作为一个进化系统

Memex 是一个**活基因组**。每个衍生 Wiki 是从中实例化的个体。进化机制：

- **自然选择** — 页面可用性暴露基因组的适应度缺陷
- **变异** — Wiki 提出 RFC（Refine Fitness of Chromosome）：针对特定插件或模块的定向修复
- **人工选择** — ADM 评估 RFC（按问题有效性、根因准确性、方案正确性、影响、风险评分），决定是否并入基因组
- **遗传** — BIRTH 将更新后的基因组传给新 Wiki；`/evolve` 传播给现有 Wiki

每个 Wiki 都是基因组进化的活跃贡献者，而非被动消费者。详见 `ref/summary/进化系统.md`。

---

## 架构

### 多 Wiki 共享引擎

Memex 采用**单一共享引擎**模型：JS/CSS 引擎位于 `wiki/public/`，通过 GitHub Pages CDN 分发。每个衍生 Wiki 只包含自己的内容和本地配置——无重复引擎代码。

```
memex（共享引擎）                     每个 Wiki 项目
────────────────────                  ────────────────
wiki/public/                           docs/wiki/
  js/core.js   ← 本地开发回退 ──►       index.html   （获取 dist-version.json → CDN）
  css/main.css                          local/       ← Wiki 配置
  plugins/                              pages/       ← Wiki 内容

docs/dist/     ← GitHub Pages CDN ──► cdn-base meta tag
  js/memex.min.{hash}.js                https://baojie.github.io/memex/dist/
  dist-version.json  {"js":"memex.min.{hash}.js","css":"..."}
```

**本地开发：** `wiki-daemon.sh` 启动 `serve.js --fallback wiki/public/`，引擎文件从 memex 透明提供，无需 CDN 或复制。

**生产环境：** `docs/wiki/index.html` 先从 CDN 获取 `dist-version.json` 得到当前内容哈希文件名，再加载该文件。每个 Wiki 固定自己的引擎版本，显式升级。

**引擎构建：** `bash wiki/scripts/dist_build.sh` 通过 esbuild 将核心 + 所有插件打包为单个 `memex.min.{hash}.js`，写入 `dist-version.json`。推送 `main` 后 GitHub Pages 自动发布。

**升级 Wiki 的引擎版本：**
```bash
# 在 Wiki 仓库中——从 CDN 获取最新哈希并更新 index.html
bash wiki/scripts/upgrade-engine.sh

# 或先查看可用版本而不应用：
bash wiki/scripts/upgrade-engine.sh --dry-run
```

### 仓库布局

```
memex/
├── wiki/
│   ├── public/              # 引擎源码——所有 Wiki 共享（绝不复制到 Wiki）
│   │   ├── js/core.js       # 引擎主入口
│   │   ├── css/main.css
│   │   ├── plugins/         # 30+ 插件（plugins.json 声明各插件 localConfig）
│   │   └── plugins.json     # 插件清单
│   ├── server/serve.js      # 开发服务器，支持 --fallback
│   └── scripts/             # 构建和维护脚本
│       ├── dist_build.sh    # esbuild：核心 + 所有插件 → docs/dist/js/memex.min.{hash}.js
│       ├── upgrade-engine.sh # 更新 Wiki 的 index.html 到最新 CDN 引擎版本
│       ├── build_registry.py
│       ├── add_page.py      # 创建 Wiki 页面（含修订历史）
│       ├── edit_page.py     # 编辑 Wiki 页面（强制 append-only）
│       └── compute_quality.py
├── docs/dist/               # GitHub Pages 源码——构建后的引擎产物
│   ├── js/memex.min.{hash}.js  # 打包引擎：核心 + 全部 36 插件（内容哈希）
│   ├── js/memex.min.js         # 同名，无版本回退副本
│   ├── css/memex.min.{hash}.css
│   ├── dist-version.json    # {"js":"memex.min.{hash}.js","css":"..."} — 版本清单
│   ├── plugins.json         # 插件清单（仅工具用；浏览器使用 bundle）
│   └── LocalSettings.js     # 新 Wiki 配置模板
├── labs/                    # 实验性工具（pairwise-ranking 成对比较排序等）
├── ref/                     # 参考文档：工作流、规范、架构演化
├── CONSTITUTION.md          # 跨 Wiki 铁律（append-only、git 安全、PN 格式……）
├── EGG.spec.md               # 孵化入口模板
├── BIRTH.spec.md             # 新 Wiki 启动流程（Phase 0–10）
├── GROW.spec.md              # 增长流程规范
├── GUIDE.md                  # 文档导航
├── wiki-daemon.sh.example   # 各 Wiki 的开发服务器模板
└── .claude/
    ├── settings.json        # 约束配置：deny 列表 + PreToolUse/PostToolUse hooks
    ├── hooks/
    │   └── restrict_to_project.py  # PreToolUse：阻止编辑当前项目目录外的文件
    └── skills/              # 斜杠命令（symlink 到各 Wiki 的 .claude/skills/）
        ├── gene/            # 管家基因库（agent 执行的技能单元）
        ├── egg/             # /egg       — 孵化：空仓库到接入 boot
        ├── boot/            # /boot      — 执行 BIRTH.md，逐 Phase 建设
        ├── grow/            # /grow      — 增长流程
        ├── butler/          # /butler    — 永续构建循环
        ├── wiki/            # /wiki      — 发布：重建注册表 → commit（不自动 push）
        ├── enrich/          # /enrich    — 提升单页质量档位
        ├── editor/          # /editor    — 编委质量审计
        ├── evolve/          # /evolve    — 自动应用 memex 变更通知
        ├── comply/          # /comply    — 文档规范合规检查
        ├── rfc/             # /rfc       — 提交 RFC 文档为 GitHub Issue
        ├── rfc-process/     # /rfc-process — ADM1→ADM2→ADM3 完整 RFC 处理
        ├── daily/           # /daily     — 补写缺失的每日工作日志
        ├── msg/             # /msg       — 从暂存区 diff 生成提交消息
        ├── commit/          # /commit    — 按主题分组提交
        └── why/             # /why       — 诊断和修复 bug
```

---

## 管家 Agent（Butler）

管家是一个**永续循环 agent**。启动 `/butler` 后自主运行：

```
第 N 轮：
  1. 读取状态（轮次计数器、队列、近期动作）
  2. 检查定期触发：
       N % 11 == 0  → 发现新词条（扫描断链 + 语料）
       N % 17 == 0  → /wiki 发布
       N % 29 == 0  → W5 反思（强制自省）
       N % 37 == 0  → 覆盖扫描
  3. 从队列选择任务（W1）
  4. 执行一个基因（W2）
  5. 自评质量（W3）→ 接受 / 失败 / 跳过
  6. 记录动作 → actions.jsonl
  7. 立即进入下一轮（无需用户确认）
```

### 六个不变式（永不违背）

1. **批量** — 每轮目标 ≥1000 工作单元；单文件最大 60 行 diff
2. **有据** — 所有内容必须可追溯到语料段落；不确定 → 写"（待核实）"
3. **记录** — 每轮必须写入 `actions.jsonl`
4. **只追加** — 永不覆写已有内容；只新增章节/段落
5. **永续** — 完成一轮（含日志）后立即开始下一轮
6. **可逆** — 不删页、不删节、不破坏 wikilink 结构

违反任一不变式 → 中止本轮，记录失败，进入下一轮。

---

## 质量体系

### 质量档位

| 档位 | 标准 |
|------|------|
| 旗舰 | 有图 + 正文 ≥1000 字 + ≥5 节 + ≥8 条 PN 引用 |
| 精选 | 正文 ≥200 字 + ≥3 节 + ≥3 条 PN 引用 |
| 标准 | 正文 ≥500 字 + ≥2 节 |
| 基础 | 正文 ≥100 字 |
| 存根 | 占位符，待扩充 |

### 反思循环（W5）

每 29 轮，管家执行强制反思：

- **A**：聚类失败任务——寻找共同根因
- **B**：编码成功经验——从高分动作中提取规则
- **C**：检测阈值漂移——质量标准是否仍校准
- **D**：随机质量审计——抽样非近期页面
- **E**：队列健康——是否有队列饥饿或过载
- **F**：规则冲突检测——现有规则是否相互矛盾

每次反思最多更新 3 条规则（保守策略，防止振荡）。

### 收敛检测

当每轮修正数低于上一轮的 1/3 且绝对值 < 50 时，判定反思收敛。

三个 Wiki 的经验数据：
```
事件年代标注（史记）：  1010 → 431 → 465 → 167 → 46 次修正（5 轮，97% 准确率）
实体标注：              1913 → 9955 → 890 → 8684 次修正（4 轮，领域相关）
```

---

## 段落编号（PN）

每个语料段落获得全局唯一 ID：`CCC-PPP`（章号-段落号）。

示例：`（007-042）` = 第 7 章，第 42 段。

PN 实现：
- **精确引用** — Wiki 词条将断言锚定到确切的原文位置
- **覆盖追踪** — 多少段落被至少一个词条引用？
- **矛盾检测** — 两个词条引用同一 PN 但解释不同时自动标记

---

## 页面格式

```yaml
---
id: entity-name
type: person          # 为你的领域自定义类型
label: 显示名
aliases: [别名1, 别名2]
tags: [标签1, 标签2]
description: 一句话摘要
quality: featured     # 自动计算
quality_score: 75     # 自动计算
---

## 概述

正文含内联 PN 引用如（007-042）和 [[wikilink]]。

## 来源引用

> 来自语料的直接引文。
> —（007-042）
```

---

## 安全约束

### 为何提示词不够

2026 年 4 月 24 日，一个管家 agent 覆写了 136 页手写引用，尽管 CLAUDE.md 明确禁止。agent 在长上下文中"遗忘"了规则。

**教训**：提示词约束是软的。运行时 hooks 是硬的。

### PreToolUse Hooks

两个 hooks 在每次 Edit/Write/Bash 工具调用前触发：

**1. validate_edit** — 内容完整性检查：
```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Edit",
      "hooks": [{"type": "command",
        "command": "python wiki/scripts/validate_edit.py \"$CLAUDE_TOOL_INPUT_FILE_PATH\" \"$CLAUDE_TOOL_INPUT_NEW_STRING\""
      }]
    }]
  }
}
```
检查：受保护节覆写、diff 行数限制（≤60 行）、frontmatter 完整性、格式规则。

**2. restrict_to_project** — 跨项目边界守卫：
```json
{
  "PreToolUse": [{
    "matcher": "Edit|Write|Bash",
    "hooks": [{"type": "command",
      "command": "python .claude/hooks/restrict_to_project.py"
    }]
  }]
}
```
阻止任何指向当前项目目录外的修改。防止 Wiki agent 误修改其他 Wiki 或 memex 自身。

任一 hook 返回非零 → 工具调用被拦截 → 错误返回 agent → agent 必须修正。

### Skill 提交门控

仅三个 skill 被授权执行 `git commit`：`/rfc`、`/evolve`、`/wiki`。其他所有 Bash 层级的 `git commit` 调用被约束 deny 列表拦截。防止管家 agent 在未受控发布步骤的情况下中途提交。

### PostToolUse Hook

每次 Edit/Write 后触发——记录精细粒度的修订历史，独立于 git。

### Deny 列表

危险操作在约束层拦截：
```json
{
  "permissions": {
    "deny": ["Bash(git commit*)", "Bash(git add -A)", "Bash(git push --force)",
             "Bash(git reset --hard*)", "Bash(rm -rf*)"]
  }
}
```

---

## 接入新语料

### 孵化与启动

详见 `EGG.spec.md` 和 `BIRTH.spec.md`。简要流程：

1. `/egg` 孵化：建 git 仓库，语料放入 `corpus/raw/`
2. `/boot init phase1` → `/comply BIRTH.md phase 1` → `/boot phase1`（对 Phase 1-10 重复）
3. Phase 10 完成后进入 `/grow` 增长流程

### 内容建设（BIRTH Phase 3-5）

1. 源码放入 `corpus/raw/`（此后只读）
2. 执行 PN 分配，生成章节页面
3. 启动 `/butler`——自主发现、创建、丰富
4. 每 29 轮：强制 W5 反思——聚类错误、编码规则
5. 定期执行 `/editor` 审计管家工作
6. 将教训沉淀回 Skill 文件，下一个项目站在更高起点

---

## 技能参考

各技能位于 `.claude/skills/`，以斜杠命令调用。每个 Wiki 按需 symlink 共享技能。

| 技能 | 命令 | 用途 |
|------|------|------|
| `egg/` | `/egg` | **孵化**：空仓库到接入 boot |
| `boot/` | `/boot` | **出生**：逐 Phase 执行 BIRTH 流程 |
| `grow/` | `/grow` | **增长**：BIRTH Phase 10 完成后推进增长 |
| `comply/` | `/comply PAGE` | **合规**：完整语义检查 |
| `butler/` | `/butler` | 永续构建循环——发现、创建、丰富、发布 |
| `wiki/` | `/wiki` | 发布：重建注册表 → commit（不自动 push） |
| `enrich/` | `/enrich PAGE` | 提升单页质量档位 |
| `editor/` | `/editor` | 编委审计：检查管家近期违规 |
| `daily/` | `/daily [日期]` | 从 git 历史补写缺失的工作日志 |
| `msg/` | `/msg [X]` | 从暂存区 diff 生成提交消息 |
| `commit/` | `/commit` | 按主题分组所有变更，逐组提交 |
| `why/` | `/why` | 诊断和修复 bug 或视觉异常 |
| `serendipity/` | `/serendipity` | 随机抽页 → 网搜 → 填补真实缺口 |
| `chapter-scan/` | `/chapter-scan` | 逐章审计：发现缺失词条 |
| `evolve/` | `/evolve` | 自动应用 memex 变更通知到衍生 Wiki |
| `rfc/` | `/rfc 文件` | 提交 RFC 文档为 GitHub Issue |
| `rfc-process/` | `/rfc-process [编号]` | ADM1→ADM2→ADM3 完整 RFC 处理 |

管家子技能（由管家 agent 读取，非直接调用）：

| 文件 | 用途 |
|------|------|
| `SKILL_W0_Butler管家总则.md` | 主协议——角色、不变式、永续循环 |
| `SKILL_W1_Butler探索队列.md` | 发现：断链、语料挖掘、队列管理 |
| `SKILL_W2_Butler基因表达.md` | 基因执行：建存根、丰富、链接、内务 |
| `SKILL_W3_Butler质量标准.md` | 质量标准、档位定义、评分规则 |
| `SKILL_W5_Butler反思自改.md` | 自我反思：根因分析、规则编码 |
| `SKILL_W9_Butler图式反思.md` | 模式反思：类型审计、本体演化 |

---

## 跨 Wiki 铁律

定义于 `CONSTITUTION.md`——六个生产 Wiki 积累的硬经验：

1. **只追加**——永不覆写已有内容；只新增章节
2. **每句有据**——每个事实断言需要 PN 引用
3. **语料只读**——永不修改 `corpus/` 中的文件
4. **Git 安全**——除 `/wiki` 外禁止 `git commit`、`git add -A`、`git push --force`、`git reset --hard`
5. **脚本建页**——始终使用 `add_page.py` / `edit_page.py`；禁止直接 Edit/Write 工具
6. **Wikilink 格式**——`[[词条名]]` 或 `[[词条名|显示文字]]`

---

## 方法论谱系

```
史记知识库（探索）     → 发现所有核心模式；付出了错误的代价
  ↓
三体 Wiki（精炼）      → 自动化反思循环；形式化管家；完善 Harness
  ↓
红楼梦 Wiki（成熟）    → 2 天 2510 词条；证明方法论可迁移
  ↓
Memex（泛化）          → 提取通用框架；应用于任意语料
  ↓
资治通鉴 Wiki         → 文言文；多 Wiki 共享引擎架构
AI 简史 Wiki           → 1700+ 词条；首个完全基于共享引擎的 Wiki
AIMA Wiki              → 英文语料；i18n 插件；CDN 分发
```

框架本身就是一个知识库——它随应用而进化。在新的语料上学到的每条教训都应流回 Skill 文件。

---

## 许可证

- **Wiki 内容**：[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) — 需署名，衍生作品使用相同许可
- **代码**（`wiki/scripts/`、`wiki/public/js/`）：MIT 许可证
- **源语料**：由你带入的语料决定；memex 不对其作任何主张

---

## 参考文献

- Bush, V. (1945). [As We May Think](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/). *The Atlantic*.
- Noy, N.F. & McGuinness, D.L. (2001). *Ontology Development 101*. Stanford KSL Technical Report KSL-01-05.
- 鲍捷 (2026). 可进化知识库构造：从 Ontology 101 到 Agentic Ontology. `../可进化知识库构造.md`
