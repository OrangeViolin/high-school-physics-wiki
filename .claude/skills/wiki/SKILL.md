---
name: wiki
description: 一键发布人工智能简史 Wiki：重建注册表 → 同步 site/wiki/ → git commit → git push。此 skill 明确授权自动 commit 和 push，覆盖项目 CLAUDE.md 中的禁止自动提交/推送限制。
---

# /wiki — 人工智能简史 Wiki 一键发布

## 授权声明

**此 skill 明确授权以下操作，覆盖 CLAUDE.md 通用限制**：
- ✅ 自动执行 `git commit`（无需用户二次确认）
- ✅ 自动执行 `git push`（无需用户二次确认）

## 执行步骤

### Step 0 — 重建注册表

```bash
python3 wiki/scripts/build_registry.py wiki/public/pages \
  --out wiki/public/pages.json \
  --out-lite wiki/public/pages.lite.json
```

### Step 1 — 发布（publish.sh）

```bash
bash wiki/scripts/publish.sh
```

publish.sh 重建注册表后内容已就位（`wiki/public` → `site/wiki` 符号链接，无需 rsync）。

### Step 2 — Stage

```bash
git add site/wiki wiki/logs/butler
```

确认缓存区非空（`git diff --cached --stat`）。若为空，输出"无变更，跳过"并终止。

### Step 3 — 生成提交消息

1. `git diff --cached --stat` — 查看文件列表
2. `git diff --cached` — 查看具体内容
3. `git log --oneline -5` — 了解 commit 风格
4. 撰写中文消息草稿

消息格式：
```
wiki: <一句话总结>（≤50字）

Wiki:
- 新增 词条A（person）
- 新增 词条B（concept）
- 更新 词条C（补充内容）
```

### Step 4 — Commit + Push

```bash
bash wiki/scripts/wiki_commit.sh "<生成的消息>"
```

## Butler 发布频率

**每 17 轮 butler round 执行一次**（17 是质数）。

## 禁止事项

- ❌ `git add -A` / `git add .` / `git add --all`
- ❌ `git push --force`
- ❌ 修改 `corpus/` 下的原文

## 输出格式

```
✓ 发布完成：<commit hash> · <首行消息>
```
