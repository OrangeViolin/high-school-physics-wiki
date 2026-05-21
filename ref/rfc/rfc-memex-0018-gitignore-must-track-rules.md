# RFC-memex-0018: .gitignore 必须跟踪列表与 BIOS 初始化验证

- **Status**: implemented
- **Date**: 2026-05-21
- **Issue**: https://github.com/baojie/memex/issues/117
- **Source wiki**: memex
- **Target**:
  - `$MEMEX_ROOT/.gitignore.example`（新增 must-track 注释说明）
  - `$MEMEX_ROOT/BIOS.spec.md`（Phase 0-B 新增 .gitignore 验证步骤）

---

## Problem

`.gitignore.example` 只列出"应忽略"的文件，没有明确哪些路径**禁止出现在 .gitignore 中**（必须跟踪）。

实际 wiki 实例（如 investor）已出现以下问题：

```gitignore
logs/butler/       ← 包含 queue.md（任务队列），被误排除
logs/build/        ← 包含建库过程记录，被误排除
```

Claude agent 在排查问题或优化存储时，可能擅自将下列路径加入 .gitignore：
- `local/`（wiki 本地配置，CONSTITUTION §0.2 明确要求 git 跟踪）
- `ref/`（RFC 文件、规范文档）
- `logs/rfc/`、`logs/daily/`（工作日志）
- `corpus/`（原始语料）
- `data/`（句子索引等核心数据）

BIOS.spec.md Phase 0-B 仅说"从 .gitignore.example 复制 .gitignore"，没有任何验证或约束，导致后续修改无规则可依。

## Root cause

两处缺失：
1. `.gitignore.example` 没有 must-track 白名单节，缺少禁止规则
2. BIOS.spec.md 初始化步骤没有 .gitignore 合规验证，wiki 建立后随时可被随意修改

## Proposed change

### 1. `.gitignore.example` 新增 must-track 声明节

在文件末尾追加：

```
# ============================================================
# ⚠️ 以下路径禁止出现在 .gitignore 中（必须被 git 跟踪）
# ============================================================
# 如需排除其中的子路径（如 corpus/ 下特定文件），
# 须在 LAW.md 中写明理由，并使用精确路径规则（如 corpus/raw/secret.pdf）
# ============================================================
#
# 必须跟踪的路径（禁止 gitignore）：
#   local/                  — wiki 本地配置（CONSTITUTION §0.2 明确要求）
#   ref/                    — RFC 文件、规范文档
#   logs/rfc/               — RFC 实施日志
#   logs/daily/             — 每日工作日志
#   logs/butler/queue.md    — butler 任务队列
#   corpus/                 — 原始语料（除非 LAW.md 写明版权豁免）
#   data/sentence_index/    — 句子级索引（核心数据资产）
#   CLAUDE.md               — Claude 入口配置
#   LAW.md                  — 本地法律
#   CHANGELOG.md            — 变更日志
#   README.md               — 项目说明
#   BIOS.md                 — wiki 建设记录
#   .gitignore              — 本文件本身
```

### 2. BIOS.spec.md Phase 0-B 新增 .gitignore 初始化验证

将 Phase 0-B 中的 .gitignore 步骤由：

```
- [ ] 从 `$MEMEX_ROOT/.gitignore.example` 复制 `.gitignore`
```

扩展为：

```
- [ ] 从 `$MEMEX_ROOT/.gitignore.example` 复制 `.gitignore`
- [ ] 验证 .gitignore 合规：
  - **必须包含**（至少含以下模式，可额外添加）：
    `tmp/`、`private/`、`*.pyc`、`__pycache__/`、
    `.DS_Store`、`node_modules/`、`.claude/settings.local.json`
  - **禁止包含**（以下路径不得出现在 .gitignore 中）：
    `local/`、`local/**`、`ref/`、`ref/**`、
    `logs/rfc/`、`logs/daily/`、`logs/butler/`（整目录）、
    `corpus/`、`data/sentence_index/`、
    `CLAUDE.md`、`LAW.md`、`CHANGELOG.md`、`README.md`、`BIOS.md`
  - 如需豁免（如排除 corpus/ 下特定版权文件），须在 LAW.md 中写明，
    并使用精确路径规则（如 `corpus/raw/secret.pdf`），禁止通配排除整目录
```

## Alternatives

**方案 B**：用脚本自动校验 .gitignore（`check_gitignore.py`）。
- 优点：可在 CI 或 BIOS 步骤中运行
- 缺点：需要维护额外脚本；BIOS 文本中列清单已够用，优先文本规范

**方案 C**：只更新 CONSTITUTION，不改 BIOS。
- 缺点：BIOS 是 wiki 建立操作手册，规则放在那里执行效果最好；两者都应有
