# RFC-memex-0021: 共享 Skill 实例本地配置目录约定

- **Status**: proposed
- **Date**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/136
- **Source wiki**: memex
- **Target**: `$MEMEX_ROOT/.claude/skills/` 中各共享 SKILL.md，`$MEMEX_ROOT/skills/gene/`

---

## Problem

当前各共享 skill 和基因的实例配置路径没有统一约定，存在以下问题：

1. **路径混乱**：有的 skill 引用 `.claude/skills/<skill>/local/config.md`（skill 自身目录下的模板），有的引用 `local/config.md`（wiki 根目录下的一般配置文件），调用方和执行方对"实例配置到底在哪"理解不一致。

2. **配置耦合**：`$MEMEX_ROOT/skills/gene/local/` 目录存放了 memex 实例的基因覆盖文件，但该路径位于 memex 共享目录内，按架构不应包含任何 wiki 实例的专属配置。实例专属覆盖应放在 wiki 实例的 `local/gene/` 下。

3. **命名冲突**：多个 skill 公用一个 `local/config.md` 会导致配置内容混杂，无法按 skill 独立管理，也难以通过 `.gitignore` 或模板化手段分别处理。

4. **模板与实例不分**：各 skill 自带的 `local/config.md` 实际上是模板（含 `{{占位符}}`），但路径名上无任何标识说明其模板性质，容易被误用为实例配置。

## Root cause

多 wiki 共享 skill 架构在设计初期未明确定义"实例配置应该放在哪里"的约定。各 skill 各自为政，有的直接引用自身目录下的文件，有的依赖 wiki 根目录的单一配置文件，导致路径约定不统一。基因目录的 `local/` 层级最初用于本地覆盖，但被放在了共享区而非实例区。

## Proposed change

### 1. 实例配置目录结构

统一采用以下约定：

```
<wiki-root>/
├── local/
│   ├── config/
│   │   ├── beaver.config.md          # /beaver 的本地配置
│   │   ├── butler.config.md          # /butler 的本地配置
│   │   ├── chapter-scan.config.md    # /chapter-scan 的本地配置
│   │   ├── serendipity.config.md     # /serendipity 的本地配置
│   │   └── editor.config.md          # /editor 的本地配置
│   ├── gene/                         # 本 wiki 的基因覆盖
│   │   ├── HKP10-housekeeping-scan.md
│   │   └── ...
│   ├── memory/                       # 运行状态持久化
│   └── template/                     # 类型模板
```

### 2. 各共享 SKILL.md 引用路径

所有共享 skill 的 SKILL.md 中，涉及实例配置的地方统一引用 `local/config/<skill>.config.md`，例如：

| Skill | 旧路径 | 新路径 |
|-------|-------|-------|
| beaver | `.claude/skills/beaver/local/config.md` | `local/config/beaver.config.md` |
| butler | `local/config.md` | `local/config/butler.config.md` |
| chapter-scan | `.claude/skills/chapter-scan/local/config.md` | `local/config/chapter-scan.config.md` |
| editor | `.claude/skills/editor/local/config.md` | `local/config/editor.config.md` |
| serendipity | `local/config.md` | `local/config/serendipity.config.md` |

> **boot** 和 **grow** 不在此约定范围内。它们直接读取 wiki 层面的配置（BIRTH.md、GROW.md、LAW.md 等），不需要独立的 skill 配置文件。

### 3. Skill 自带模板说明

各 skill 自带 `local/config.md` 改为明确标注"此为模板，实例配置在 `<wiki-root>/local/config/<skill>.config.md`"。

### 4. 基因实例覆盖

从 `$MEMEX_ROOT/skills/gene/local/` 迁移到各 wiki 实例的 `local/gene/`。同名文件自动覆盖 `$MEMEX_ROOT/skills/gene/` 中的共享基因。butler 的基因发现优先级改为：

```
1. <wiki-root>/local/gene/       ← 本 wiki 独有的扩展基因（最高优先级）
2. <wiki-root>/local/gene/ 同名文件覆盖共享基因
3. $MEMEX_ROOT/skills/gene/      ← 共享基因库
```

### 5. 迁移计划

1. 更新所有共享 SKILL.md 中的路径引用（已执行）
2. 更新 skill 自带 `local/config.md` 模板说明（已执行）
3. 迁移 `$MEMEX_ROOT/skills/gene/local/` → `<wiki-root>/local/gene/`（待执行）
4. 更新 butler 基因路径优先级（已执行）
5. 清理旧的 `$MEMEX_ROOT/skills/gene/local/` 目录（待执行）
6. 各 wiki 实例按需创建 `<wiki-root>/local/config/` 下的配置文件
