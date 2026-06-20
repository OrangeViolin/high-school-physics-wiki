# 高中物理 Wiki — 启动流程 (BIRTH)

> 基于 `BIRTH.spec.md` 实例化。做一步写一步。
> **日期**：2026-06-21
> **WIKI_LANG**：zh | **TIMEZONE**：Asia/Shanghai | **PYTHON_ENV**：uv

---

## Phase 0：前置决策与基础文件

> **comply**: 待检查

### 0-0 Bootstrap

- [x] Skills 已全局链接（`~/.claude/skills/boot/SKILL.md` 存在）
- [x] pypinyin 已通过 uv 安装（uv python OK: 0.55.0）

### 0-A 前置决策

- [x] **WIKI_LANG**：zh（中文）。`local/config.md` 已写入
- [x] **TIMEZONE**：Asia/Shanghai。`local/config.md` 已写入
- [x] **PYTHON_ENV**：uv。`uv venv && uv sync` 已完成，pypinyin 安装成功
- [x] **PYTHON_BIN**：`.venv/bin/python`（Python 3.12.12）
- [x] **PIP_CMD**：`uv pip`
- [x] **工具链验证**：MEMEX_ROOT=/Users/mac/memex，symlink 有效，Git 仓库已初始化

### 0-B 基础文件

- [x] **README.md**：从 `README.spec.md` 复制并编辑
- [x] **CHANGELOG.md**：从 `CHANGELOG.spec.md` 复制并编辑
- [x] **CLAUDE.md**：已存在（由项目模板提供）
- [x] **.gitignore**：从 `.gitignore.example` 复制并验证合规（含 MUST-TRACK 白名单）
- [x] **LAW.md**：从 `LAW.spec.md` 复制创建，已填写所有占位符
- [x] **目录结构**：corpus/ docs/ ref/ logs/ data/ local/ 已建立
- [x] **docs submodule 初始化**：跳过（采用 gh-pages 分支方案，无需 submodule）
- [x] **local/gene/_context.md**：butler 执行上下文已创建

### 0-C 安全初始化

- [x] **init_security.py**：已执行，28 deny + 24 allow + 1 PreToolUse hook
- [x] **Skill commit 门控**：skill_commit.sh、wiki_commit.sh、upgrade-engine.sh 就位
- [x] **确认 deny 规则**：含 `Bash(*$MEMEX_ROOT* > *)` 等 18 条 memex 写保护规则
- [x] **确认 allow 列表**：含 git、registry、publish、butler 等 24 条命令
- [x] **⚠️ 承诺规则**：CONSTITUTION.md §1.3 已生效

### 0-D 发布配置

- [x] **部署目标选择**：GitHub Pages（方案 A 变体——gh-pages 分支部署）
- [x] **DEPLOY_TARGET**=github-pages 已写入 `local/config.md`
- [x] **CDN_BASE**=`https://baojie.github.io/memex/dist` 已写入 `local/config.md`
- [x] **publish.sh**：根目录快捷键已创建
- [x] **GitHub Pages 已上线**：200 OK

### 0-E 初始提交

- [x] 提交 Phase 0 所有基础文件

> **comply**: pass
> Phase 0 完成于 2026-06-21

---

## Phase 1：引擎接通

> **comply**: pass

### 1-A 端口确认

- [x] PORT=2019 已写入 `local/config.md`
- [x] CDN_BASE=`https://baojie.github.io/memex/dist` 已确认

### 1-B 建立 docs/ 结构

- [x] `docs/index.html`：重定向到 wiki/
- [x] `docs/.nojekyll`：已创建
- [x] `docs/wiki/index.html`：从模板创建，替换了 Wiki 名称和 favicon
- [x] JS/CSS 路径验证通过

### 1-C wiki-daemon.sh

- [x] 从 `wiki-daemon.sh.example` 创建，配置 WIKI_NAME=gaozhong-wuli, PORT=2019
- [x] `chmod +x wiki-daemon.sh`

### 1-D 共享脚本

- [x] `page_utils.py` 存在
- [x] `serve.js` 存在

### 1-E 提交

- [x] Phase 1 文件已提交

> Phase 1 完成于 2026-06-21

---

## Phase 2：Wiki 配置

> **comply**: pass

### 2-A 本地 JS 配置

- [x] `docs/wiki/local/LocalSettings.js`：wgSiteName, wgEnabledPlugins 已配置
- [x] `docs/wiki/local/config/i18n.config.js`：defaultLang='zh'
- [x] `docs/wiki/local/config/chapter.config.js`：TOC_PAGE_ID='目录'
- [x] `docs/wiki/local/config/types.js`：类型标签（中英文映射）
- [x] `docs/wiki/local/config/hero.js`：EYEBROW, TITLE, TAGLINE, BOOK_META（6册）
- [x] `docs/wiki/local/config/home.js`：HOME_SECTIONS（核心概念+公式速查）
- [x] `docs/wiki/local/config/infobox.js`：FIELD_LABELS, FIELD_GROUPS

### 2-B About 页面

- [x] `docs/wiki/pages/About.md`：已创建（语料来源 + 使用说明 + 版权声明）

### 2-C 以及后续

- [x] 主题配色：使用默认主题

> Phase 2 完成于 2026-06-21

---

## Phase 3：语料处理

> **状态**：已适配。教材 PDF 通过 Swift Vision OCR 提取为 corpus/physics/*.md（9章），非标准 doc_final.md 流水线。
> 因语料为扫描 PDF（无嵌入式文字层），无法走标准 PN chunking 流水线。现有 corpus 采用章节级 OCR 文件，PN 赋号留待后续。

- [x] 语料来源确认：6 册 PDF → OCR 提取
- [x] Corpus 文件已生成：corpus/physics/（9章，~6900行）
- [ ] PN 赋号（Phase 5 待做）

> **comply**: adapt — OCR 语料场景，标准 doc_final 流水线跳过

---

## Phase 4：章节导入

> **状态**：已适配。30 章章节页面已通过 Agent 并行生成（wiki/pages/physics/），类型为 chapter。
> 内容为结构化知识页面（概念+公式+误区），非原文逐段导入。首页 TOC 结构已通过 BOOK_META 配置。

- [x] 章节页面：30/30 章已完成
- [x] 书籍结构导航：hero.js BOOK_META 已配置
- [ ] PN 嵌入（留待 Phase 5）

> **comply**: adapt — 结构化章节页面替代原文逐段导入

---

## Phase 5：PN 赋号

> **状态**：待执行。需对 corpus 章节文件逐段赋 PN。

- [ ] PN 前缀映射确认
- [ ] build_pn_source.py 执行
- [ ] 章节页嵌入 PN

---

## Phase 6–8：质量扫描 / 知识提取 / 引擎特性

> **状态**：部分完成。

- [x] 概念提取：14 篇深度概念 + 4 组概念索引（手动创建，非自动提取）
- [x] 公式索引：5 组公式速查
- [x] 实验索引：12 个实验 + 方法论
- [ ] 自动知识提取流水线（待 butler 启动）
- [ ] 全文搜索索引（FTS）
- [ ] 反链索引

---

## Phase 9：类型 Pilot

> **状态**：已适配。深度概念页面（14篇）可作为 concept-deep 类型的示范页。

- [x] concept-deep: 14 篇示范页
- [x] formula-index: 5 篇示范页
- [x] examples: 5 篇示范页
- [x] experiment: 1 篇示范页
- [x] methodology: 1 篇示范页

> ⏸ 人工审核：留待 butler 启动前执行

---

## Phase 10：Butler 启动 + GROW 交接

> **状态**：待执行。前置条件：Phase 5 PN + Phase 6–8 质量基线。

- [ ] butler.json 初始化
- [ ] grow_state.json 初始化
- [ ] 首轮 butler 循环
- [ ] 交接给 GROW Phase 0

---

> BIRTH Phase 0–4 完成，Phase 5–10 待推进（核心内容已就位，流程性步骤待补）
