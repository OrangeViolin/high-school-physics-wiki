# RFC-memex-0028: QUO7 文档修复——过时路径、错误引用、遗漏检测模式

- **Status**: implemented
- **Date**: 2026-05-25
- **Issue**: https://github.com/baojie/memex/issues/153
- **Source wiki**: memex
- **Target**: `skills/gene/QUO7-pn-format-lint.md`

---

## Problem

`/comply` 对 `skills/gene/QUO7-pn-format-lint.md` 执行合规检查时发现三处问题：

**问题 #1 — 过时路径 `site/wiki/pages/`**

line 34 前置条件中写：

```
- 页面文件位于 `site/wiki/pages/` 或 `docs/wiki/pages/`
```

`site/wiki/pages/` 是已废弃的路径格式，当前项目标准路径为 `docs/wiki/pages/`（CONSTITUTION 已全域迁移）。保留过时路径会误导 agent 使用旧目录结构。

**问题 #2 — CONSTITUTION 引用编号错误**

line 54 参考规则中写：

```
- CONSTITUTION.md §3.2：PN（段落号）引注系统
```

当前 CONSTITUTION.md 的 §3.2 是"覆盖 memex 基因"（本地基因规范），与 PN 引注无关。PN 引注规则实际位于 CONSTITUTION.md 的 **"七、PN（段落号）引注系统"**。引用编号不准确会导致 agent 查阅时跳到错误章节。

**问题 #3 — 检测模式表遗漏 G（斜杠合并）和 L（BQ 空行缺失）**

基因文档的检测模式表仅列出 A–K 共 10 种模式（跳过 G），但配套脚本 `pn_format_lint.py` 实际实现 A–L 共 12 种模式：

| 遗漏模式 | 脚本实现行 | 说明 |
|---------|-----------|------|
| G | line 103–106 | 斜杠/顿号合并多 PN `（001-038/002-001）`，需手工修复 |
| L | line 171–181 | 相邻含 PN 的 blockquote 之间缺少空行，需手工修复 |

文档与脚本不一致，导致 agent 依赖 gene 文档做判断时遗漏这两种已实现的检测能力。

## Root cause

1. 路径描述在项目迁移 `site/wiki/ → docs/wiki/` 后未同步更新
2. CONSTITUTION 重构编号体系后，QUO7 的引用未跟随更新
3. QUO7 从 three-body 迁移到 memex 共享时，文档的检测模式表未与当时脚本的完整能力对齐

## Proposed change

**修复 #1**：line 34 删除过时路径，仅保留当前标准路径：

```diff
- 页面文件位于 `site/wiki/pages/` 或 `docs/wiki/pages/`
+ 页面文件位于 `docs/wiki/pages/`
```

**修复 #2**：line 54 修正 CONSTITUTION 引用：

```diff
- CONSTITUTION.md §3.2：PN（段落号）引注系统
+ CONSTITUTION.md 第七节：PN（段落号）引注系统
```

**修复 #3**：检测模式表补充 G 和 L 两行：

```markdown
| G | 斜杠/顿号合并多 PN `（001-038/002-001）` | ❌ | 拆分为 `（001-038）（002-001）` |
| L | 相邻含 PN 的 blockquote 之间缺少空行 | ❌ | 在 blockquote 之间插入空行 |
```

插在现有 H 行之后（保持脚本中的字母顺序）。

---

## Alternatives considered

1. **三个问题分三个 RFC**：改动太小（共 3 行 diff），不值得拆分

---

## Implementation

**Review**: faithful
**Date**: 2026-05-25
**Commits**:
- baojie/memex@51ba92e970974d122f291ab0503238ac6f7428b5: fix(QUO7): RFC-memex-0028 QUO7 文档修复
