# Memex Wiki 框架

> Memex 是一个可移植、自包含的 Wiki 框架，基于纯静态 SPA 前端构建。适用于任何知识库——书籍注解 Wiki、研究索引、项目知识图谱——无需数据库或后端服务。

---

## 1. 设计原则

| 原则 | 说明 |
|------|------|
| **内容即文件** | 每个 Wiki 页面是 `docs/wiki/pages/` 下的 Markdown 文件，带 YAML frontmatter |
| **零依赖前端** | SPA 纯浏览器运行，插件动态加载 |
| **Butler 自动化** | AI 驱动的管家持续通过双队列（内容 / 内务）丰富页面 |
| **原子 Skill 库** | 每个 butler 动作对应 `skills/gene/` 中的一个单职责原子文件 |
| **Git 原生** | 所有内容为纯文本提交到 git，发布即 `git push` |

---

## 2. 目录结构

### 2.1 引擎层（$MEMEX_ROOT）

```
$MEMEX_ROOT/
├── CONSTITUTION.md / CLAUDE.md / BIRTH.spec.md / TODO.md
├── ref/
│   ├── spec/        # 技术规范文档
│   ├── rfc/         # RFC 文档
│   └── summary/     # 架构演化、设计决策记录
├── wiki/            # 共享引擎
│   ├── public/      #   SPA 前端（含 plugins/、js/、css/）
│   ├── scripts/     #   引擎脚本（butler/、build_*.py、add_page.py 等）
│   ├── server/      #   开发服务器
│   └── wiki.sh      #   本地预览
├── skills/          # Skill 文档
│   ├── gene/      #   基因
│   └── SKILL_*.md   #   复合 SKILL
├── logs/            # 运行日志
├── local/           # 本地配置
├── data/            # 数据资产
├── .claude/         
└── .gitignore
```

### 2.2 子 Wiki 层

以宪法 `CONSTITUTION.md §0.2` 为准，详见 `ref/spec/directory-structure.md`。

---

## 3. 组件说明

### 3.1 前端 SPA

基于 hash 路由的 SPA，无需构建步骤。页面以原始 Markdown 获取，在浏览器中由 `renderer.js`（markdown-it + Shiki 语法高亮）渲染。插件通过 `plugins.json` 动态加载。

关键约定：
- `:::` 语义块（`::: infobox`、`::: query`、`::: image`）**必须**前接空行，否则不渲染
- Wiki 链接使用 `[[Slug]]` 或 `[[Slug|显示名]]` 语法
- 路由使用 URL hash 片段：`#/page/SLUG`

### 3.2 页面注册表

`build_registry.py` 扫描 `docs/wiki/pages/（含分桶子目录）/*.md`，读取 frontmatter，生成：
- `pages.json` — 完整注册表（含所有字段）
- `pages.lite.json` — 轻量版（id / label / type / aliases），用于快速自动补全

两个文件均被 gitignore，构建后使用。

### 3.3 脚本铁律

**禁止直接用 Write/Edit 工具操作 `docs/wiki/pages/（含分桶子目录）/*.md`。**

必须使用：
- `python3 wiki/scripts/add_page.py SLUG - --summary "MESSAGE" << 'EOF' ... EOF` — 创建
- `python3 wiki/scripts/edit_page.py SLUG - --summary "MESSAGE" << 'EOF' ... EOF` — 更新

这些脚本自动处理修订记录、历史和注册表失效。

### 3.4 Butler 系统

Butler 是一个 AI agent，在永续循环中运行：从队列选任务 → 执行基因 → 自评质量 → 记账。双队列：

| 队列 | 职责 |
|------|------|
| **内容队列**（`logs/butler/queue.md`） | 创建 stub、富化页面、补充引文 |
| **内务队列**（`logs/butler/housekeeping_queue.md`） | 修复格式、修理 wikilink、审计引文 |

#### 周期调度

| 轮次条件 | 任务 |
|----------|------|
| round % 11 == 0 | discover_by_broken_link + housekeeping scan |
| round % 13 == 0 | H20 wikilink-pass |
| round % 17 == 0 | `/wiki` 发布 |
| round % 29 == 0 | W5 反思，更新 rules.md |
| round % 37 == 0 | H17 覆盖率扫描 |
| round % 37 == 19 | H18 stub-triage |

#### 批次模式

Butler 每轮以 **1000 WU** 为目标批量处理，非逐页单做。batch_n = ceil(1000 / 单动作 WU)。

#### 多实例并发锁架构

多个 Butler 实例可完全并发运行（如 create / enrich / housekeeping 各跑一个 agent），通过两层锁保证安全：

**轮次锁** — `claim_round.py` 保证每个轮次编号全局唯一。底层用 `O_CREAT|O_EXCL` 自旋创建 `round_counter.lock`（极短持有），原子递增 `round_counter.txt`，创建 `round_<N>.lock`。

**页面锁** — `lock_manager.py` 在候选准备完成后为每个页面注册并检测冲突。冲突页从候选移除、从缓冲池补充，**不重新搜索**。

```
claim_round     → 创建 round_N.lock（pages=[]）
set-page        → pages 追加候选 slug
check-page      → 每个候选写前检测（冲突则跳过）
add/edit_page   → 实际写入页面
record_action   → 写 actions.jsonl（验证锁仍有效）
release_round   → 删除 round_N.lock（即使失败也必须释放）
```

**命名实例**：实例名通过 `--instance` 传入，职责通过 `--focus` 限定（create / enrich / housekeeping / publish / discover / all）。同名实例重复启动由 `claim_round.py --check-only` 拦截。

**周期任务豁免**：`/wiki` 发布、W5 反思等周期任务不走 claim_round → release 流程，使用 `--skip-lock-check` 跳过锁验证。

### 3.5 质量等级

页面通过 frontmatter 的 `quality:` 字段追踪质量等级：

| 等级 | 标准 |
|------|------|
| stub | 正文 < 100 字 |
| basic | 正文 ≥ 100 字 |
| standard | 正文 ≥ 200 字 + ≥ 2 节 |
| featured | 正文 ≥ 200 字 + ≥ 3 节 + ≥ 3 个 PN 引注 |
| premium | 正文 ≥ 1000 字 + 图片 + ≥ 5 节 + ≥ 8 个 PN 引注 |

详细标准见 `ref/spec/prose-quality.md`。

### 3.6 原子 Skill

`skills/gene/` 包含 180+ 单职责原子任务文件，每个定义：
- 任务 ID（如 `HKP29`、`FIX6`、`BLK5`）
- 前置条件
- 分步执行
- 预期输出 / 验证

项目专用覆盖放在 `skills/gene/local/`。`_context.md` 是 Butler 必须读取的执行上下文文件。

详细标准见 `ref/spec/skill-standards.md`。

---

## 4. 新 Wiki 初始化

按以下步骤从框架引导新 Wiki：

### 4.1 初始化 git

```bash
cd /path/to/my-wiki
git init
git remote add origin https://github.com/USER/REPO.git
```

### 4.2 填写配置占位符

| 文件 | 填写内容 |
|------|---------|
| `CLAUDE.md` | 项目名、描述、PN 范围、页面类型 |
| `skills/gene/local/_context.md` | 项目根路径、PN 格式、页面类型、质量等级 |
| `skills/butler/local/config.md` | 项目根目录、语料文件位置 |
| `wiki/public/index.html` | 页面标题、项目名 meta |
| `wiki/public/local/local.css` | 项目颜色、字体等 CSS 覆盖 |

### 4.3 添加语料

```bash
# 将源文本复制到 corpus/raw/
cp /path/to/source.txt corpus/raw/

# 如有需要，构建句子索引
python3 wiki/scripts/build_sentence_index.py
```

### 4.4 创建首批页面

```bash
python3 wiki/scripts/add_page.py my-first-page - --summary "add: my-first-page" << 'EOF'
---
id: my-first-page
type: concept
label: My First Page
aliases: []
tags: []
description: The first page in my wiki.
quality: stub
---

## Overview

Content goes here.
EOF
```

### 4.5 启动本地预览

```bash
bash wiki/wiki.sh
# 打开 http://localhost:1453
```

### 4.6 发布到 GitHub Pages

```bash
# 配置 GitHub Pages 从 main 分支 /docs 或 / 发布
bash wiki/scripts/publish.sh
git add wiki/public
git commit -m "wiki: initial publish"
git push
```

### 4.7 启动 Butler

拥有约 10 个页面和语料后，激活 Butler：

```bash
# 在 Claude Code 中：
/butler
```

---

## 5. 配置清单

以下文件含 `{{placeholder}}` 值，**必须在 Wiki 运行前填写**：

| 文件 | 必填内容 |
|------|---------|
| `CLAUDE.md` | 项目名、描述、PN 范围、页面类型 |
| `skills/gene/local/_context.md` | 项目根路径、PN 格式、页面类型、质量等级 |
| `skills/butler/local/config.md` | 项目根目录、语料文件、Butler 实例配置 |
| `wiki/public/index.html` | 页面标题、项目名 |
| `wiki/public/local/local.css` | CSS 覆盖（字体、颜色等） |

以下文件**开箱即用**，无需修改：

- `wiki/scripts/*.py` — 通用、路径无关
- `wiki/scripts/butler/*.py` — 通用、路径无关
- `wiki/server/serve.js` — 通用 Node.js 服务器
- `wiki/wiki.sh`、`wiki/scripts/publish.sh` — 使用相对路径
- `skills/gene/*.md` — 通用原子任务库（按需适配）
- `CONSTITUTION.md` — 通用宪法（勿修改）
- `.claude/settings.json` — 安全默认权限策略

> 详细初始化流程见 `ref/spec/workflow-book-to-wiki.md`。
