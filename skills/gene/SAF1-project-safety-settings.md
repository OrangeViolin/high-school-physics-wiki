---
id: SAF1-project-safety-settings
group: SAF
wu: 5
diff_limit: 一次性设置
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb SKILL_10c1 禁止命令清单——史记标注项目运行中积累的 Git/文件操作安全规则；2026-05 移植
tags: []
born: 2026-05-14
---

# SAF1 project-safety-settings — 新项目安全配置

**定义**：为新建 wiki 项目配置 `.claude/settings.json` 中的 `deny` 列表，禁止可能导致数据丢失或不可逆后果的命令，同时推荐 Git 操作规范。

## 安全配置模板

在项目 `.claude/settings.json` 中设置：

```json
{
  "deny": [
    "Bash(git checkout *)",
    "Bash(git restore *)",
    "Bash(git reset --hard*)",
    "Bash(git push --force*)",
    "Bash(git push -f*)",
    "Bash(git commit --amend*)",
    "Bash(git rebase -i*)",
    "Bash(git filter-branch*)",
    "Bash(git add -A*)",
    "Bash(git add .*)",
    "Bash(rm -rf*)",
    "Bash(rm -fr*)",
    "Bash(sed -i*)"
  ]
}
```

## 各禁令说明

### Git 破坏性操作

| 命令 | 风险 | 替代方案 |
|------|------|----------|
| `git checkout <file>` | 覆盖工作区未提交修改 | `git stash` 暂存后再操作 |
| `git restore` | 同上 | 同上 |
| `git reset --hard` | 完全丢弃所有未提交修改 | `git reset --soft` 保留修改 |
| `git push --force / -f` | 覆盖远程历史，影响协作者 | `git push --force-with-lease`（仅在确认时用） |
| `git commit --amend` | 修改已推送的 commit | 新 commit |
| `git rebase -i` | 需要交互式输入，无法在非交互环境执行 | `git merge` |
| `git filter-branch` | 重写整个 git 历史 | —— |

### 文件操作

| 命令 | 风险 | 替代方案 |
|------|------|----------|
| `rm -rf / rm -fr` | 递归强制删除，不可逆 | `mv` 到临时目录 |
| `sed -i` | 直接修改原文件，无备份 | 先用 `sed`（无 `-i`）预览差异 |

## 推荐 Git 工作流

```bash
# 修改前暂存（而非 checkout/restore）
git stash save "描述"
git stash pop

# 安全重置
git reset --soft HEAD~1    # 撤销 commit，保留修改

# 强制推送（仅在用户明确要求时）
# → 手动执行，不在自动化流程中
```

## 其他安全建议

- **`claude.md`**（或 CLAUDE.md）中声明项目文件结构，防止误操作
- **frontmatter 校验**：在 edit 操作后自动检查 frontmatter 完整性（参见 HKP47）
- **commit 检查**：commit 前 `git diff --stat` 确认预期文件列表
- **备份**：批量改动前 `git stash` 或新建分支

## 检查清单

- [ ] 已创建 `.claude/settings.json` 并加入 deny 列表
- [ ] Git 工作区状态可随时查看（`git status`）
- [ ] 批量改动前确认 `git diff --stat` 列表
- [ ] 删除敏感文件前先 `mv` 到 `/tmp/` 暂存

## WU 说明

5 WU（配置 2 WU + 验证 2 WU + 文档 1 WU）。一次性设置，后续无需重复。
