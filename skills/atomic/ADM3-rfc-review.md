---
name: ADM3-rfc-review
description: review ADM2 的实施结果是否忠实于原始 RFC，然后在 RFC 文件和 GitHub issue 回复 review 结论与 commit 链接，关闭 issue，更新 RFC status 为 implemented 或 partial。
wu: 20
scope: memex-admin
sources: [memex]
---

# ADM3: RFC 实施 Review

验证 ADM2 的实施结果是否完整、忠实地落实了原始 RFC 的每项要求。通过后关闭 issue，更新 RFC status。

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行
- 输入：RFC 文件路径 + ADM2 产出的 commit SHA 列表

---

## 执行步骤

### 1. 读取原始 RFC

读取 RFC 文件，提取 `## Proposed change` 的完整要求列表。

---

### 2. 逐项 review

对 RFC Proposed change 的每一项要求，检查 ADM2 的实施：

```
Review 清单：
✅ 1. 脚本 wiki/scripts/xxx.py — 创建，按 RFC Algorithm 完整实现
✅ 2. 原子动作 skills/atomic/PRE12-xxx.md — 创建，命名符合规范
⚠️ 3. BIOS.spec.md Phase 3-B — 已更新，但描述比 RFC 简化（说明差异）
❌ 4. ref/spec/yyy.md — RFC 要求更新，ADM2 未实施
```

评级：
- **faithful**：每项均完整实施，与 RFC 无偏差
- **partial**：大部分实施，有遗漏或简化（列出）
- **diverged**：实施偏离 RFC 方向（需返工）

---

### 3. 构造 GitHub issue 评论

**commit 链接格式**（GitHub 自动点击规范）：

```
baojie/memex@<full-sha>
```

完整 SHA（40位）才能在任意页面自动渲染为可点击链接；短 SHA 仅在同仓库 issue 内有效。

评论格式：

```markdown
## RFC 实施 Review

**结果**: faithful ✅ | partial ⚠️ | diverged ❌

### 实施清单

| # | RFC 要求 | 实施状态 | 说明 |
|---|---------|---------|------|
| 1 | 创建脚本 xxx.py | ✅ | baojie/memex@<sha> |
| 2 | 原子动作定义 | ✅ | baojie/memex@<sha> |
| 3 | BIOS.spec.md 更新 | ⚠️ | 描述简化，见下 |
| 4 | ref/spec/yyy.md | ❌ | 未实施 |

### 差异说明
<若有 partial/diverged，具体说明每处差异>

### Commits
- baojie/memex@<full-sha-1>: <commit message 首行>
- baojie/memex@<full-sha-2>: <commit message 首行>
```

---

### 4. 更新 RFC 文件

在 RFC 文件末尾追加（或更新已有的 `## Implementation` 节）：

```markdown
## Implementation

**Review**: faithful | partial | diverged
**Date**: YYYY-MM-DD
**Commits**:
- baojie/memex@<full-sha>: <描述>

[若 partial] **未实施项**:
- <列出遗漏项>
```

更新 `Status` 字段：
- `faithful` / `partial`（次要遗漏）→ `implemented`
- `partial`（重要遗漏）→ `partial-implemented`（保持 issue open，ADM2 补实施）
- `diverged` → 保持 `accepted`，issue 留评论说明需返工，不关闭

---

### 5. 关闭 issue

仅当 review 结果为 `faithful` 或次要 `partial` 时关闭：

```bash
gh issue close <N> --repo baojie/memex \
  --comment "RFC 实施完成。baojie/memex@<full-sha>"
```

`diverged` 或重要 `partial` 时不关闭，留评论后等待 ADM2 补做。

---

## 完成条件

- [ ] RFC Proposed change 每项均有明确的 review 结论
- [ ] GitHub issue 已有包含 commit 链接的 review 评论
- [ ] RFC 文件已追加 `## Implementation` 节
- [ ] RFC Status 已更新
- [ ] faithful/partial 的 issue 已关闭（附 commit 链接）
