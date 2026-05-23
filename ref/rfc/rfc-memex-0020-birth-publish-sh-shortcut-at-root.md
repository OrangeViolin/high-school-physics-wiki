# RFC-memex-0020: BIRTH 初始化 publish 脚本时在 wiki 根目录创建 publish.sh 快捷方式

- **Status**: implemented
- **Date**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/135
- **Source wiki**: memex
- **Target**: genes/BIRTH/ 或 skills/boot（BIRTH 流程相关基因/脚本）

---

## Problem

BIRTH 流程在初始化 wiki 时会生成 `wiki/scripts/publish.sh`，但该脚本路径较深，用户每次发布都需要输入完整路径 `bash wiki/scripts/publish.sh`。

按惯例，项目根目录应有一个 `publish.sh` 快捷方式（软链接或简短包装脚本），使用户可以直接在 wiki 根目录运行 `bash publish.sh` 完成发布，而无需记忆或输入深层路径。

目前 BIRTH 流程未在 wiki 根目录（`$WIKI_ROOT`）创建此快捷方式，导致每个新建 wiki 都缺少这一便利入口。

## Root cause

BIRTH 初始化脚本（genes/BIRTH/ 或相关基因）在生成 `wiki/scripts/publish.sh` 后，没有后续步骤在项目根目录创建对应的 `publish.sh` 快捷入口。

## Proposed change

在 BIRTH 流程的 publish 脚本初始化步骤完成后，额外在 wiki 根目录（`$WIKI_ROOT`）创建一个 `publish.sh` 快捷方式，内容为：

```bash
#!/usr/bin/env bash
# Shortcut: delegates to wiki/scripts/publish.sh
exec "$(dirname "$0")/wiki/scripts/publish.sh" "$@"
```

并赋予执行权限：

```bash
chmod +x "$WIKI_ROOT/publish.sh"
```

同时确保该文件被加入 `.gitignore` 或纳入版本控制，视项目策略而定（建议纳入版本控制，方便协作者直接使用）。

## Implementation

**Review**: faithful
**Date**: 2026-05-24
**Commits**:
- baojie/memex@636801a6e50d416f3cef2661baeed21910991633: implement RFC-memex-0020: BIRTH Phase 0-D 新增根目录 publish.sh 快捷方式
