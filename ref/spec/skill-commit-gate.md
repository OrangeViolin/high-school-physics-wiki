# skill-commit-gate — Skill 提交门控规范

每个 wiki 实例只允许以下授权 skill 执行 `git commit`：`/rfc`、`/evolve`、`/wiki`、`ADM4-commit`（butler 定期提交基因）。
Claude 直接发起的 `git commit` 会被 `settings.json` 的 deny 规则拦截。

---

## 机制原理

```
Claude Bash 工具
    │
    ├── git commit …          ← deny 规则拦截，报错
    │
    └── bash wiki/scripts/skill_commit.sh …   ← allow 规则放行
                │
                └── exec git commit …         ← 子进程，绕过 deny
```

`deny` 列表只拦截 Claude Bash 工具直接发出的命令，不拦截 shell 脚本内部的子进程。
因此包装脚本成为唯一合法的提交入口。

---

## settings.json 配置

每个 wiki 的 `.claude/settings.json` 必须包含：

```json
{
  "permissions": {
    "allow": [
      "Bash(bash wiki/scripts/skill_commit.sh*)",
      "Bash(bash wiki/scripts/wiki_commit.sh*)"
    ],
    "deny": [
      "Bash(git commit*)"
    ]
  }
}
```

`allow` 优先级高于 `deny`，但两个 `git commit*` 模式不会冲突：
`bash wiki/scripts/skill_commit.sh*` 匹配的是 `bash` 命令，不匹配 `git commit*` deny 规则。

---

## 授权包装脚本

| 脚本 | 用途 | 调用方 |
|------|------|--------|
| `wiki/scripts/skill_commit.sh` | 通用 skill commit 包装器 | `/rfc`、`/evolve`、`ADM4-commit` |
| `wiki/scripts/wiki_commit.sh` | commit + push 一体 | `/wiki` |

`wiki_commit.sh` 内部调用 `git commit`，同样以子进程方式绕过 deny。

---

## 各 Skill 的调用方式

### /rfc

```bash
git add ref/rfc/<RFC文件名>.md
bash wiki/scripts/skill_commit.sh -m "docs(rfc): <RFC-ID> 添加 issue 链接"
```

### /evolve

```bash
git add <变更文件> logs/evolve/YYYY-MM-DD-<slug>.md
bash wiki/scripts/skill_commit.sh -m "evolve: 同步 memex 变更——<简述>

来源: <issue URL>
变更: <描述>
日志: logs/evolve/YYYY-MM-DD-<slug>.md

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

### /wiki

```bash
bash wiki/scripts/wiki_commit.sh "<生成的消息>"
# 内部执行 git commit + git push
```

### ADM4-commit（butler 定期提交基因）

```bash
git add docs/wiki/pages/
git add logs/butler/
git add logs/gene-express/
bash wiki/scripts/skill_commit.sh -m "wiki: butler R<R_start>–R<R_now> 新建<X>页 更新<Y>页

Wiki:
- 新增 词条A（type）
- 更新 词条B（补充内容）

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## 新 wiki 接入步骤

1. 将 `wiki/scripts/skill_commit.sh` 复制到新 wiki（或从 memex symlink）
2. 在 `.claude/settings.json` 的 deny 加 `"Bash(git commit*)"` 、allow 加两个包装脚本路径
3. 在 `.claude/skills/` 下创建 `rfc`、`evolve`、`wiki` 三个 symlink 指向 `$MEMEX_ROOT/.claude/skills/`

---

## git add 白名单

提交前的 `git add` 同样需要在 allow 列表中明确列出路径，按 wiki 所需配置：

```json
"allow": [
  "Bash(git add ref/rfc/*)",
  "Bash(git add logs/rfc/*)",
  "Bash(git add logs/evolve/*)",
  "Bash(git add wiki/public*)",
  "Bash(git add .claude/skills/*)"
]
```

不在白名单内的路径需要用户手动 approve。
