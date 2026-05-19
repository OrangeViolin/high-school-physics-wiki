---
name: wiki
description: 一键发布当前 Wiki：重建注册表 → git commit。此 skill 明确授权自动 commit，覆盖项目 CLAUDE.md 中的禁止自动提交限制。Push 由用户手动执行。
---

# /wiki — Wiki 一键发布

## 授权声明

**此 skill 明确授权以下操作，覆盖 CLAUDE.md 通用限制**：
- ✅ 自动执行 `git commit`（无需用户二次确认）
- ❌ 不自动 push——commit 完成后提示用户手动执行 `git push`

> 同类授权：`ADM4-commit`（butler 定期提交基因，每 17 轮触发）享有相同的自动 commit 豁免权。

## 执行步骤

### Step 1 — 发布（publish.sh）

```bash
bash wiki/scripts/publish.sh
```

publish.sh 内部已重建注册表并将产物同步到 `docs/wiki/`。

### Step 2 — 执行 ADM4-commit

publish.sh 完成后，**直接执行 ADM4-commit 基因的完整流程**（Stage → 生成消息 → Commit → 记账 → 提示 push）。

Stage 路径、消息格式、禁止事项均以 ADM4-commit 定义为准，不在此重复。

> 详见 `$MEMEX_ROOT/skills/gene/ADM4-commit.md`

## Butler 发布频率

**每 17 轮 butler round 执行一次**（`round % 17 == 0`），butler 直接调用 ADM4-commit，不经过本 skill。

## 禁止事项

继承 ADM4-commit 全部禁止事项（`git add -A`、`git push` 等）。额外禁止：
- ❌ 修改 `corpus/` 下的原文
