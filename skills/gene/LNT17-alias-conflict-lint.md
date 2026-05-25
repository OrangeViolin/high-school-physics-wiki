---
name: LNT17
group: LNT
description: alias 冲突检测与修复——扫描所有页面 frontmatter 中的 alias 冲突，支持 auto-fix 和人工决策
wu: 5
scope: general
applicable: true
sources: []
tags: [lint, fix, alias, frontmatter]
born: 2026-05-26
---

# LNT17: alias-conflict-lint — alias 冲突检测与修复

检测所有 wiki 页面的 frontmatter，发现跨页面的 alias 冲突。

**冲突定义**：alias A 被多个页面同时声明（含 slug、label、id、aliases 四个来源）。

**修复规则**：
- **Auto-fix**：若 alias A 等于某页面的 slug，则该页面"拥有"A；其他页面的 aliases 列表中移除 A。
- **Report**：若无页面 slug 等于 A，输出警告，需人工决策后手动修复。

对应脚本：`wiki/scripts/lint_alias_conflict.py`

## 触发时机

| 时机 | 条件 |
|------|------|
| GROW Phase 2 每 10 轮 | 与 EVV5 同批触发 |
| NEW1 执行后 | 新建页面数 ≥ 5 时触发 |
| 手动 | `python3 wiki/scripts/lint_alias_conflict.py [--fix]` |

## 执行命令

```bash
# 检查（只读）
python3 wiki/scripts/lint_alias_conflict.py

# 自动修复
python3 wiki/scripts/lint_alias_conflict.py --fix
```

## 输出格式

```
冲突 alias 总数：N
可自动修复：M 处，涉及 K 个页面
需人工决策：P 项

[需人工决策]
  'alias' → [slug_a, slug_b]

[自动修复计划]
  slug: 移除 aliases ['alias']

✓ 已修复 K 个页面。
```
