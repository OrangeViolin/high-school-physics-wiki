---
name: ADM3-rfc-review
group: ADM
description: review ADM2 的实施结果是否忠实于原始 RFC，然后在 RFC 文件和 GitHub issue 回复 review 结论与 commit 链接，关闭 issue，更新 RFC status 为 implemented 或 partial。
wu: 20
scope: memex-admin
applicable: true
sources: [memex]
tags: []
born: 2026-05-15---

# ADM3: RFC 实施 Review

验证 ADM2 的实施结果是否完整、忠实地落实了原始 RFC 的每项要求。通过后关闭 issue，更新 RFC status。

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行
- 两种调用模式：
  - **pre-commit**（ADM2 在 commit 前调用）：读取 `git diff`，输出 faithful/partial/diverged，不写 issue，不关闭 issue
  - **post-commit**（ADM2 commit 后调用）：读取 commit SHA，写 RFC 文件 Implementation 节，回复 issue，关闭 issue

---

## 执行步骤

### 1. 读取原始 RFC

读取 RFC 文件，提取 `## Proposed change` 的完整要求列表。

---

### 2. 确定检查对象

- **pre-commit 模式**：`git diff HEAD`（含 staged 和 unstaged 改动）
- **post-commit 模式**：`git show <sha1> <sha2> ...`

### 3. 逐项 review

对 RFC Proposed change 的每一项要求，检查 ADM2 的实施：

```
Review 清单：
✅ 1. 脚本 wiki/scripts/xxx.py — 创建，按 RFC Algorithm 完整实现
✅ 2. 基因 skills/gene/PRE12-xxx.md — 创建，命名符合规范
⚠️ 3. BIRTH.spec.md Phase 3-B — 已更新，但描述比 RFC 简化（说明差异）
❌ 4. ref/spec/yyy.md — RFC 要求更新，ADM2 未实施
```

评级：
- **faithful**：每项均完整实施，与 RFC 无偏差
- **partial**：大部分实施，有遗漏或简化（列出）
- **diverged**：实施偏离 RFC 方向（需返工）

---

### 4. Pre-commit 模式输出

仅在屏幕输出 review 结论，**不写任何文件，不操作 GitHub**：

```
ADM3 pre-commit review: RFC-<wiki>-<NNNN>
─────────────────────────────────────────
✅ 1. <要求> — 已实施
⚠️ 2. <要求> — 简化，缺少 <具体内容>
❌ 3. <要求> — 未实施

结论: faithful | partial | diverged
[若非 faithful] 需补做: <列出每项遗漏>
```

返回结论给 ADM2；ADM2 在 `faithful` 前不得 commit。

---

### 5. 构造 GitHub issue 评论（post-commit 模式）

**commit 链接格式**（使用完整 URL + 7 位短 SHA）：

```
https://github.com/baojie/memex/commit/<7位sha>
```

**必须验证每个 commit URL 可访问**：

```bash
curl -s -o /dev/null -w "%{http_code}" "https://github.com/baojie/memex/commit/<sha>"
```

返回非 200 时，该 commit 可能尚未推送到远程，需告知用户先 `git push` 再继续。

评论格式：

```markdown
## RFC 实施 Review

**结果**: faithful ✅ | partial ⚠️ | diverged ❌

### 实施清单

| # | RFC 要求 | 实施状态 | 说明 |
|---|---------|---------|------|
| 1 | 创建脚本 xxx.py | ✅ | [commit](https://github.com/baojie/memex/commit/<sha>) |
| 2 | 基因定义 | ✅ | [commit](https://github.com/baojie/memex/commit/<sha>) |
| 3 | BIRTH.spec.md 更新 | ⚠️ | 描述简化，见下 |
| 4 | ref/spec/yyy.md | ❌ | 未实施 |

### 差异说明
<若有 partial/diverged，具体说明每处差异>

### Commits
- [<sha>](https://github.com/baojie/memex/commit/<sha>): <commit message 首行>
- [<sha>](https://github.com/baojie/memex/commit/<sha>): <commit message 首行>
```

---

### 6. 更新 RFC 文件（post-commit 模式）

在 RFC 文件末尾追加（或更新已有的 `## Implementation` 节）：

```markdown
## Implementation

**Review**: faithful | partial | diverged
**Date**: YYYY-MM-DD
**Commits**:
- [<7位sha>](https://github.com/baojie/memex/commit/<sha>): <描述>

[若 partial] **未实施项**:
- <列出遗漏项>
```

更新 `Status` 字段：
- `faithful` / `partial`（次要遗漏）→ `implemented`
- `partial`（重要遗漏）→ `partial-implemented`（保持 issue open，ADM2 补实施）
- `diverged` → 保持 `accepted`，issue 留评论说明需返工，不关闭

---

### 7. 关闭 issue（post-commit 模式）

仅当 review 结果为 `faithful` 或次要 `partial` 时关闭：

```bash
gh issue close <N> --repo baojie/memex \
  --comment "RFC 实施完成。https://github.com/baojie/memex/commit/<7位sha>"
```

`diverged` 或重要 `partial` 时不关闭，留评论后等待 ADM2 补做。

---

## 完成条件

- [ ] RFC Proposed change 每项均有明确的 review 结论
- [ ] GitHub issue 已有包含 commit 链接的 review 评论
- [ ] RFC 文件已追加 `## Implementation` 节
- [ ] RFC Status 已更新
- [ ] faithful/partial 的 issue 已关闭（附 commit 链接）

---

## 日志输出

review 完成后，向 `$MEMEX_ROOT/logs/rfc/RFC-<wiki>-NNNN.md` 追加 ADM3 段落：

```markdown
## ADM3 Review（YYYY-MM-DD）

**结论**: faithful / partial / diverged
**差异说明**: <若有遗漏或偏差，否则"无">
**Issue 关闭**: 是 / 否（原因）
**RFC Status 更新**: implemented / partial-implemented
```

完整格式见 `$MEMEX_ROOT/ref/spec/workflow-rfc-cycle.md`。
