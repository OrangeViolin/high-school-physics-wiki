# RFC 流程规范

RFC（Request For Change）是子 wiki 向 memex 主系统反馈问题或建议的标准通道。

---

## 适用场景

在子 wiki 工作中发现以下情况时，写 RFC：
- memex 模板/规范文件有缺陷（如 `.gitignore.example`、`BIOS.spec.md`）
- 引擎脚本（`wiki/scripts/`）存在 bug 或设计问题
- 插件行为与文档不符
- 某项 BIOS 流程造成重复踩坑，需要在 spec 层面修正

---

## 文件规范

**位置**：`<wiki>/ref/rfc/NNNN-slug.md`

**命名**：四位编号 + 短横杠 + kebab-case 描述（如 `0001-remove-data-from-gitignore-template.md`）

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
4. `## Alternatives considered`（可选）— 已排除的其他方案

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
