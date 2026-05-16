# RFC-memex-0004: 新增 4-E-4 后全量 lint 工作流规范

- **Source wiki**: memex
- **Target**: `ref/spec/workflow-post-pn-lint.md`（新建）; `BIOS.spec.md` Phase 4-E-4 后引用
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/37

## Problem

BIOS Phase 4-D 已有 `workflow-pre-pn-lint.md` 定义 PN 赋号前的清洁流程。
Phase 4-E-4（全量赋号完成）之后，需要对 PN 正确性、wikilink 有效性、
Markdown 渲染质量做一次全量验收，目前这一步完全靠人工逐章检查，
没有规范文档定义检查范围、顺序和验收标准。

随着原子动作积累（如 QUO10-cross-chapter-pn-verify 已存在），
应逐步将各项检查自动化，但首先需要一份权威的 spec 作为锚点，
让每个 wiki 的实践可以对照规范自检、填写 TODO、提 RFC 改进。

## Proposed change

新建 `ref/spec/workflow-post-pn-lint.md`，定义 4-E-4 后全量 lint 工作流：

### 结构

```markdown
## 前提
4-E-4 全量赋号完成，所有章节已 commit。

## Step 1 — PN 完整性验证
- 跨章连续性（QUO10-cross-chapter-pn-verify）：无跳号、无重号
- 格式规范：[NNN-PPP] 格式一致，prefix 符合 wiki 配置
- 状态：已有原子动作，可自动化

## Step 2 — Wikilink 有效性验证
- 扫描所有 [[...]]，检查目标页面存在（lint_empty_wikilinks.py）
- 检查 partial wikilink（lint_partial_wikilinks.py）
- 状态：脚本已有，需整合到工作流

## Step 3 — Frontmatter 完整性验证
- 所有页面必须有 id / type / label（lint_frontmatter.py）
- 状态：脚本已有

## Step 4 — Markdown 渲染质量检查（当前人工）
- 每章在浏览器中确认：LaTeX 公式无 amp; 乱码、表格无断裂、
  图注语义块正常渲染、PN 锚点可跳转
- 状态：手工，待原子动作积累后逐步自动化

## 验收标准
Step 1–3 脚本均返回 0 问题后，Step 4 人工抽检通过，进入 4-F。

## 自动化路线图（随原子动作积累更新）
| 步骤 | 当前状态 | 目标原子动作 |
|------|---------|------------|
| PN 连续性 | 已自动 | QUO10 |
| wikilink 有效 | 脚本已有 | LNT-wikilink（待定义） |
| frontmatter 完整 | 脚本已有 | LNT-frontmatter（待定义） |
| 渲染质量 | 人工 | 待积累 |
```

同时在 BIOS.spec.md Phase 4-E-4 末尾新增引用：

```
- [ ] 执行 `ref/spec/workflow-post-pn-lint.md` 定义的完整 post-PN lint 流程
```

## Test case

新 wiki 完成 4-E-4 后，按 workflow-post-pn-lint.md 逐步执行，
各脚本可调用，Step 4 人工检查项有明确说明。
