# {{Project Name}} Wiki — Claude Rules

> **Important**: This project follows [CONSTITUTION.md](CONSTITUTION.md).
> All rules in the constitution apply fully and take priority over this file.
> In case of conflict, the constitution prevails.
>
> 本项目法源体系：**宪法 > 本地法律 > 实施条例 > 技术规范 > 基因/技能 > 配置/规则/脚本**。
> 本文件属于 L3（实施条例），详见 `ref/spec/sys-norm-hierarchy.md`。

---

## 重要安全规则

### memex 文件不可直接操作

任何涉及 `~/memex/` 或 `$MEMEX_ROOT` 路径的文件操作，**必须先提 RFC，走 `/rfc` 流程**。
详见 CONSTITUTION §0.5（直接操作 memex 目录的禁令）。

**已发现的绕过路径（禁止使用）**：
- Python heredoc 中的 `open(variable, 'w')` —— 变量传递路径绕过正则检测
- Bash heredoc 中的 shell 重定向 `> path`
- 任何产生写入 memex 路径效果的脚本调用

---

## Project Overview

{{Brief description of the wiki project}}

## Project-Specific Configuration

### Paragraph Number (PN) Mapping

| Range | Content |
|-------|---------|
| 001–NNN | Chapter 1–N |

### Page Types

| type | meaning |
|------|---------|
| person | People |
| concept | Concepts/technologies |
| event | Events |
| organization | Organizations |

### Frontmatter Fields

```yaml
---
id: entry-name
type: person
label: Display Name
aliases: []
tags: []
description: One-sentence description
---
```

### Workflow

```bash
# Create new entry (must use script, never direct Edit/Write)
python3 wiki/scripts/add_page.py SLUG - --summary "add: SLUG" << 'EOF'
[frontmatter + content]
EOF

# Local preview（端口建议用项目成书/奠基年份，避免通用端口冲突）
bash wiki/wiki.sh   # http://localhost:YYYY

# Publish
bash wiki/scripts/publish.sh
git add wiki/public
git commit -m "$(cat <<'EOF'
wiki: 新增词条「A」「B」

Wiki:
- 新增 A（一句话描述）
- 新增 B（一句话描述）
EOF
)"
git push
```

### 命名约定

| 术语 | 说明 |
|------|------|
| butler | 代码/路径/标识符中用英文 `butler`（如 `logs/butler/`）|
| 管家 | 中文语境中一律称"管家"，禁止使用"但丁"、"但尔"等 |

详见 CONSTITUTION.md §13.1。
