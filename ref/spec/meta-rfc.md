# RFC 流程规范

RFC（Request For Change）是子 wiki 向 memex 主系统反馈问题或建议的标准通道。

---

## 适用场景

在子 wiki 工作中发现以下情况时，写 RFC：
- memex 模板/规范文件有缺陷（如 `.gitignore.example`、`BIRTH.spec.md`）
- 引擎脚本（`wiki/scripts/`）存在 bug 或设计问题
- 插件行为与文档不符
- 某项 BIRTH 流程造成重复踩坑，需要在 spec 层面修正

---

## 文件规范

**位置**：`<wiki>/ref/rfc/rfc-<wiki>-NNNN-slug.md`

**命名**：`rfc-<wiki>-<四位编号>-<kebab-case描述>.md`（如 `rfc-aima-0001-remove-data-from-gitignore-template.md`）——文件名与 RFC ID 一一对应，跨 wiki 文件列表无歧义。

**RFC ID 格式**：`RFC-<wiki>-<NNNN>`（如 `RFC-aima-0001`）——wiki 名嵌入 ID，跨 wiki 全局唯一。

**必填字段**（文件头）：

```markdown
# RFC-<wiki>-NNNN: 标题

- **Status**: proposed | accepted | rejected | implemented
- **Date**: YYYY-MM-DD
- **Source wiki**: <wiki 名>
- **Target**: 建议修改的 memex 文件路径
```

**正文结构**：
1. `## Problem` — 问题描述 + 触发场景（Incident）
2. `## Root cause` — 根本原因
3. `## Proposed change` — 具体修改建议（含 diff）
4. `## Test case`（插件相关 RFC 必填）— 来自真实 wiki 实例的测试用例（见下节）
5. `## Alternatives considered`（可选）— 已排除的其他方案

---

## 插件 RFC 的附加要求

凡 RFC 的 `Target` 涉及 `wiki/public/plugins/` 下任何文件（新建插件、修改现有插件、修复插件 bug），**必须**在 Proposed change 旁同步提交来自真实 wiki 实例的测试用例。

**`## Test case` 节格式**：

```markdown
## Test case

**Wiki 实例**: <wiki 名>（如 aima、tongjian）
**测试页面**: <page-slug>（如 Chapter-1）
**测试场景**: <1-2 句话描述触发路径，如"Chapter-1 有 v2 history，打开 ?history=Chapter-1 验证行数显示"）
**预期结果**: <列举 1-3 条可观测的正确行为>
**实测结果**: <commit 或截图引用，证明预期结果已在真实 wiki 中验证>
```

**要求**：
- 测试必须在真实 wiki 实例（非 mock）中运行，引用具体页面 slug
- 新增插件：提交至少一个完整功能路径的测试
- 修改插件：提交覆盖被修改代码路径的测试
- 如果功能无法在本地实例验证（如仅在 CI 环境可用），须在 `## Test case` 说明原因，并由 ADM3 人工确认

---

## 工作流

```
wiki 发现问题
    ↓
在 <wiki>/ref/rfc/ 下创建 NNNN-slug.md（status: proposed）
    ↓
在 github.com/baojie/memex 建 issue：
  标题：[<wiki>] RFC-<wiki>-NNNN: <RFC 标题>
  正文：链接到 RFC 文件，简述问题和建议
    ↓
memex 维护者审阅
    ↓
  ├── 接受 → 修改对应文件，关闭 issue，更新 RFC status: implemented
  └── 拒绝 → 注明原因，关闭 issue，更新 RFC status: rejected
```

---

## GitHub Issue 格式

```
标题：[<wiki>] RFC-<wiki>-NNNN: <RFC 标题>

## 来源
Wiki: <wiki 名>
RFC 文件: [ref/rfc/NNNN-slug.md](<GitHub blob 链接>)

## 问题摘要
<1-3 句话说明问题>

## 建议
<简述 Proposed change，详见 RFC 文件>
```

---

## Wiki Agent 操作指南

以下步骤适用于在 wiki 工作中发现问题、需要向 memex 提交 RFC 的自动化 agent（Claude Code 等）。

**Step 1 — 确定编号**

查看 `<wiki>/ref/rfc/` 下已有文件，取最大编号 +1。

**Step 2 — 写 RFC 文件**

在 `<wiki>/ref/rfc/rfc-<wiki>-NNNN-slug.md` 创建 RFC 文件：
- `Status` 初始值：`proposed`
- `Issue` 字段暂填：`(to be filed)`
- 正文结构：Problem → Root cause → Proposed change → Alternatives considered

**Step 3 — 提交 GitHub issue**

```bash
gh issue create --repo baojie/memex \
  --title "[<wiki>] RFC-<wiki>-NNNN: <RFC 标题>" \
  --body "..."
```

issue 正文包含：问题摘要 + Proposed change 要点 + RFC 文件 GitHub blob 链接。

**Step 4 — 更新 RFC 文件 Issue 字段**

将 `(to be filed)` 替换为实际 issue URL。

**Step 5 — Commit**

RFC 文件连同当前阶段其他产物一起提交；不同 RFC 分开 commit，不与功能代码混提。

**Step 6 — 等待审阅**

issue 关闭后，将 RFC `Status` 更新为 `implemented` 或 `rejected` 并 commit。

---

## 编号原则

- 编号在各 wiki 内各自独立（aima 从 0001 起，honglou 也从 0001 起）
- **RFC ID = `RFC-<wiki>-<NNNN>`**，wiki 名嵌入 ID，跨 wiki 全局唯一，无需额外去重
- 编号一旦分配不可复用

---

## Status 定义

| Status | 含义 |
|--------|------|
| `proposed` | 已写入 RFC，issue 已创建，待 memex 审阅 |
| `accepted` | memex 决定采纳，尚未实施 |
| `implemented` | 已合并到 memex 主系统 |
| `rejected` | memex 决定不采纳，附原因 |
