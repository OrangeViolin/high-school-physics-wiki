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
