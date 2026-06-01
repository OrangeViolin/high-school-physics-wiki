---
id: ADM4-commit
group: ADM
wu: 15
diff_limit: git commit（无页面 diff 上限）
sources: []
applicable: true
priority: H-P2（每17轮）
scope: general
tags: [commit, housekeeping, publish]
born: 2026-05-20
---

# ADM4 commit — 定期提交 Wiki 变更

**定义**：将自上次 commit 以来的 Wiki 页面变更、butler 日志、基因表达日志打包提交到 git。不执行 push，由用户决定发布时机。

## 授权声明

**此基因明确授权以下操作，覆盖 CLAUDE.md 通用限制**：
- ✅ 自动执行 `git commit`（通过 `skill_commit.sh`，无需用户二次确认）
- ❌ 不自动 push——commit 完成后输出提示，由用户手动执行

## 触发时机

- 每 17 轮自动触发（`round % 17 == 0`）
- 或距上次 commit > 15 轮
- 或手动触发

## 前置条件

- [butler 环境] 若但尔正在运行，检查 `logs/butler/round_counter.txt` 可读且无 fail 状态的未完成锁（非 butler 环境跳过此条件）
- `git diff --cached --stat` 或 `git status --short` 显示有实质变更

## 执行步骤

### Step 1 — 统计自上次 commit 以来的变更

```bash
# 起始轮次：从 actions.jsonl 最后一条 ADM4 记录读取；若无则取 butler 本次启动轮次
git log --oneline -1          # 上次 commit hash 与消息
git diff HEAD --stat          # 变更文件统计
```

解析以下指标：
- 起始轮次 `R_start`（上次 ADM4 时的轮次，或 butler 启动时的轮次）
- 当前轮次 `R_now`（`logs/butler/round_counter.txt`）
- 新建页面数（`docs/wiki/pages/` 下新增文件）
- 更新页面数（`docs/wiki/pages/` 下修改文件）

### Step 2 — Stage

只 stage 以下路径（禁止 `git add -A` / `git add .`）：

```bash
git add docs/wiki/pages/
git add logs/butler/
git add logs/gene-express/
git add docs/wiki/pages.json docs/wiki/pages.lite.json 2>/dev/null || true
```

确认缓存区非空：

```bash
git diff --cached --stat
```

若缓存区为空，输出"ADM4: 无变更，跳过"并终止（记 skip）。

### Step 3 — 生成提交消息

1. `git diff --cached --stat` — 文件列表
2. `git diff --cached -- docs/wiki/pages/` — 新增/修改的页面 slug
3. 撰写提交消息：

```
wiki: butler R<R_start>–R<R_now> 新建<X>页 更新<Y>页

Wiki:
- 新增 词条A（type）
- 新增 词条B（type）
- 更新 词条C（补充内容）
```

消息首行 ≤ 60 字。若页面数 > 8，只列代表性词条，末尾加"……等共 N 页"。

### Step 4 — Commit

```bash
bash wiki/scripts/skill_commit.sh -m "$(cat <<'EOF'
<生成的消息>
EOF
)"
```

### Step 5 — 记账与日志

```bash
python3 wiki/scripts/butler/record_action.py \
  --round "${R_now}" \
  --gene ADM4 \
  --page "(commit)" \
  --result accept \
  --desc "R${R_start}→R${R_now} 新建${X}页 更新${Y}页"
```

在 `logs/gene-express/` 写基因表达日志（格式见 butler SKILL.md §基因表达日志要求）。

### Step 6 — 提示 push

输出：

```
✓ ADM4 已提交：<commit hash> · <首行消息>
  覆盖轮次：R<R_start>–R<R_now>  新建 <X> 页  更新 <Y> 页
→ 运行 git push 发布到远端
```

## 后置检查

```bash
git log --oneline -1
# 确认新 commit 存在
```

## 禁止事项

- ❌ `git add -A` / `git add .` / `git add --all`
- ❌ `git push` / `git push --force`
- ❌ 修改 `corpus/` 下的原文
- ❌ 在 step 2 缓存区为空时强行提交空 commit

## 项目特定配置

各 wiki 实例如需覆盖 git add 路径或 record_action.py 参数，在 `local/gene/ADM4-commit.md` 中定义。
