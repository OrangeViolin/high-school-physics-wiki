---
name: ADM2-rfc-implement
description: 忠实实施一份已 accepted 的 RFC。逐条落实 Proposed change 的每项要求，按 memex 规范命名新产物（原子动作文件、脚本等），评估是否需要全部改动，commit 后移交 ADM3 review。
wu: 40
scope: memex-admin
sources: [memex]
---

# ADM2: RFC 实施

忠实执行已通过 ADM1 评审（status: accepted）的 RFC 所要求的每项变更。提交 RFC 的 wiki agent 可能不了解 memex 规范，ADM2 负责按规范正确落地。

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行
- 输入：RFC 文件路径或 RFC ID

---

## 执行步骤

### 1. 读取 RFC，建立实施清单

读取 RFC 文件，逐段解析 `## Proposed change`，将每项要求列为独立任务：

```
实施清单：
□ 1. 创建脚本 wiki/scripts/xxx.py
□ 2. 创建原子动作定义 skills/atomic/XXX-yyy.md
□ 3. 更新 BIOS.spec.md Phase N-X
□ 4. 更新 ref/spec/yyy.md
□ ...
```

若 RFC status 不是 `accepted`，报错退出。

---

### 2. 评估是否需要全部改动

逐项检查：
- 该改动是否已存在（避免重复实施）
- 该改动是否超出 RFC 描述的范围（不扩大，也不缩小）
- 若 RFC 为 `accept-modified`，按 `## Evaluation Note` 的调整方向修改实施方案

对每项标注：`✅ 需要` / `⚠️ 已存在，跳过` / `🔧 按调整方向修改`

---

### 3. 按 memex 规范落地

**新原子动作文件**（RFC 提议新增脚本时，必须同时建原子动作定义）：

- 文件位置：`skills/atomic/<PREFIX><N>-<slug>.md`
- 前缀选择（参考 SKILL_W2 前缀表）：
  - 源文本预处理/格式转换 → `PRE`
  - 格式 lint 修复 → `LNT`
  - 管理决策 → `ADM`
  - （其他按 SKILL_W2 定义选择）
- 编号：取该前缀下已有文件最大编号 +1
- frontmatter 必填：`name`、`description`、`wu`、`scope`、`sources`

**新 Python 脚本**：
- 位置：`wiki/scripts/<script_name>.py`
- 按 RFC 的 Algorithm / Normalization rules 完整实现，不简化
- 脚本顶部注释注明来源 RFC ID

**BIOS.spec.md 更新**：
- 严格按 RFC 指定的 Phase 和位置插入，不随意改 Phase 编号

**其他文档更新**：按 RFC 逐字落实，不添加未经 RFC 提议的内容。

---

### 4. 验证

每项实施完成后验证：
- 新脚本：语法检查（`python3 -m py_compile`），空跑确认无 crash
- 新原子动作文件：frontmatter 完整，描述准确
- BIOS/文档更新：与 RFC Proposed change 逐条对照，无遗漏

---

### 5. Commit

按逻辑分组 commit（一个 RFC 可拆多个 commit，但不与无关变更混提）：

```bash
git commit -m "implement RFC-<wiki>-<NNNN>: <简短描述>

<分项说明>

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

记录所有 commit SHA，移交 ADM3。

---

### 6. 向用户汇报

输出实施摘要：
- 已实施：每项改动 + 对应 commit SHA
- 已跳过：原因
- 移交 ADM3：待 review 后关闭 issue

---

## 完成条件

- [ ] 实施清单每项均已处理（实施或有据跳过）
- [ ] 新产物按 memex 规范命名
- [ ] 所有 commit 已记录 SHA
- [ ] 未引入 RFC 未要求的额外变更
