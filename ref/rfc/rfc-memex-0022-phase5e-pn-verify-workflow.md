---
id: rfc-memex-0022
title: 'Phase 5-E 全量 PN 验收工作流：新增 PRE22 + 更新 workflow-post-pn-lint + BIRTH.spec.md 5-E'
status: implemented
issue: 'https://github.com/baojie/memex/issues/138'
date: 2026-05-24
wiki: memex
---

# RFC-memex-0022 — Phase 5-E 全量 PN 验收工作流

## 问题

PN 赋予阶段缺少系统性的结构验收环节。已知错误类型（编号不连续、定义格式错误、语料残留问题）在多次实践反复出现，但既无专用检查基因、也无标准工作流在 Phase 5-E 做拦截。

具体问题：

1. **语料预处理无验证环节**：PRE6（断行修复）、PRE9（OCR QA）执行后，无检查基因确认 corpus 是否真达到可赋号状态，残留断行/空行直接进入 PRE7 导致 PN 错误。
2. **PN 定义格式无验收标准**：已分配的 `[NNN-PPP]` 和 `pn=NNN-PPP` 是否存在语法错误（前有空格、章节号非 3 位、`:::` 后缺空格等），5-E 当前只检查编号连续性，不检查格式。
3. **已有工作流阶段编号过期**：`workflow-post-pn-lint.md` 引用 Phase 4-E-4（旧编号），与当前 BIRTH.spec.md 的 Phase 5 编号不匹配。

## 方案

### 1. 新增 PRE22-corpus-pre-lint

在 `skills/gene/PRE22-corpus-pre-lint.md` 新增 corpus 预检查基因，定义 4 类 10 项检查：

- **A 类**（排版断行完整性）：A1 漏合并断行、A2 英文单词边界、A3 跨页假分段
- **B 类**（空行与段落边界）：B1 多余空行、B2 误插空行
- **C 类**（特殊块结构）：C1 `:::` 块完整性、C2 代码块完整性
- **D 类**（公式与符号）：D1 块公式边界、D2 行内公式

PRE22 **只报告不修复**。发现问题后引导用户返回执行 PRE6（断行修复）和 PRE9（OCR QA）。

执行顺序：`PRE9 → COR10 → PRE6 → PRE22（验证）→ PRE7（赋号）`

### 2. 重写 workflow-post-pn-lint.md

更新 `ref/spec/workflow-post-pn-lint.md`，改为 5 步工作流：

| Step | 内容 | 工具 |
|------|------|------|
| Step 1 | 语料预检查复核 | PRE22 |
| Step 2 | PN 定义格式与编号完整性 | grep 检查 + QUO10 |
| Step 3 | Wikilink 有效性验证 | lint 脚本 |
| Step 4 | Frontmatter 完整性验证 | lint 脚本 |
| Step 5 | Markdown 渲染质量检查 | 人工抽检 |

Step 2 新增格式检查（2A 行内定义 `[NNN-PPP]`、2B 块定义 `pn=NNN-PPP`、2C 编号连续性）。

### 3. 更新 BIRTH.spec.md

- **5-C-2**：更新对 workflow 的描述，匹配新流程
- **5-E**：替换为对 workflow 5 个步骤的逐一引用 + 提交命令

## 影响范围

| 文件 | 变更 |
|------|------|
| `skills/gene/PRE22-corpus-pre-lint.md` | **新增** |
| `ref/spec/workflow-post-pn-lint.md` | **重写**（阶段编号对齐 + 增加 Step 1/2 检查项） |
| `BIRTH.spec.md §5-C-2, §5-E` | **更新**（引用新工作流） |

## 不涉及

- FIX-PN-STRUCTURE（PN 定义格式自动修复基因）进入后续 RFC
- PRE22 配套脚本（`lint_corpus_pre_pn.py`）由各 wiki 按需本地实现

## Rationale

- 将 PRE22 定位为"检查基因"（只报告不修复）避免与 PRE6/PRE9 的修复职责重叠
- Step 2 当前用 grep 手工检查，待 FIX-PN-STRUCTURE 基因落地后自动化
- workflow 保持与 BIRTH.spec.md 的从属关系，不另建文件

## Implementation

**Review**: faithful
**Date**: 2026-05-24
**Commits**:
- baojie/memex@fdff86bb9c55ddd7a21c9e1728ae5194ac5d36e0: feat — Phase 5-E 全量 PN 验收工作流
- baojie/memex@93aa3ef4068a1293a46a6cbe3525fae10432cd2f: docs — PN 赋予阶段错误回顾报告
- baojie/memex@2315fa80a0a1d2f5e3cb5664b95406ac2aa553a6: docs(rfc) — RFC-memex-0021 处理日志

**差异说明**: 实际实现为 6 步工作流（比 RFC 原提案多 Step 3 "PN 索引完整性检查"），因 FIX26 基因同步落地后自然扩展了检查范围。
