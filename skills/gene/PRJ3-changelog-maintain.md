---
name: PRJ3-changelog-maintain
group: PRJ
description: CHANGELOG维护——编写和维护CHANGELOG文档，记录版本间的核心变更和里程碑。
wu: 15
scope: general
applicable: true
sources: [shiji-kb]
tags: []
born: 2026-05-14---

# PRJ3: CHANGELOG维护

记录项目可见的重要变更，供团队成员和外部贡献者快速了解项目演进。

## 适用范围
- **scope: general** — 适用于任何项目

## 基本格式

```markdown
# Changelog

所有重要变更记录于此。

格式：`YYYY-MM-DD | 类型 | 描述`

---

## YYYY-MM-DD

- `类型` 简明的变更描述，聚焦"为什么"而非"做了什么"
```

## 变更类型

| 类型 | 含义 |
|------|------|
| `feat` | 新功能/新页面 |
| `fix` | 修复 |
| `docs` | 文档/规范变更 |
| `refactor` | 重构 |
| `skill` | 技能变更 |
| `gene` | 基因变更 |
| `chore` | 杂项（构建、依赖、配置等非功能性变更） |
| `meta` | 项目基础设施 |

也可按 Keep a Changelog 风格使用 Added/Changed/Fixed 分类。

## 原则

1. **记"为什么"，不记"做了什么"**（后者看 git log）
2. **一条变更一行**，不要一段话
3. **只记录项目可见的变更**，不记录内部 git 细节
4. **每次提交前检查**是否需要追加 CHANGELOG
5. **版本号按语义化版本**（major.minor.patch），里程碑单独标注

## 参见

- `CHANGELOG.spec.md` — 新项目初始化模板
