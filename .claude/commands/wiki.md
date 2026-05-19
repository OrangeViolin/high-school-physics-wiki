---
description: 一键发布 ai-history Wiki：publish.sh → git add site/ wiki/public corpus → commit（不自动 push）
---

# /wiki — ai-history Wiki 一键发布

## 授权声明

**此 command 明确授权以下操作，覆盖 CLAUDE.md 的通用限制**：
- ✅ 自动执行 `git commit`（无需用户二次确认）
- ❌ 不自动 push（由用户手动推送）

> 同类授权：`ADM4-commit`（butler 定期提交基因，每 17 轮触发）享有相同的自动 commit 豁免权。

## 执行步骤

### Step 0 — 重建注册表

```bash
bash wiki/scripts/publish.sh
```

脚本会重建 `pages.json` / `pages.lite.json` 并 rsync 到 `site/`。

### Step 1 — Stage

```bash
git add site/ wiki/public corpus
```

- `site/` — 静态发布目录（GitHub Pages 源）
- `wiki/public` — 源页面与注册表
- `corpus/` — PDF 转换的全文 md（若有新增）

确认缓存区非空（`git diff --cached --stat`）。若缓存区为空，输出"无变更，跳过"并终止。

### Step 2 — 生成提交消息

1. `git diff --cached --stat` — 查看文件列表
2. `git diff --cached` — 查看具体内容
3. `git log --oneline -5` — 了解 commit 风格
4. 撰写中文消息草稿：

```
首行：一句话总结（≤50字）

模块A:
- 新增/更新/修复/删除 具体内容
```

### Step 3 — Commit（不自动 push）

```bash
git commit -m "<生成的消息>"
```

输出 commit hash，提示用户手动 `git push`。

## 禁止事项

- ❌ 禁止 `git add -A` / `git add .` / `git add --all`
- ❌ 禁止 `git push --force`
- ❌ 禁止修改 `corpus/` 下的原文（PDF 或 md）

## 输出格式

```
✓ 发布完成：<commit hash> · <首行消息>
⚠️ 未 push，手动执行 git push 以发布到 GitHub Pages
```
