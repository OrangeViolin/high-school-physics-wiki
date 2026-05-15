---
name: ADM1-rfc-evaluate
description: RFC 评审——阅读一份 RFC 文档，按五维评分标准判断是否值得实施，输出决策（accept/accept-modified/defer/reject）并更新 RFC Status、在 GitHub issue 留评论。
wu: 20
scope: memex-admin
sources: [memex]
---

# ADM1: RFC 评审

阅读来自子 wiki 的 RFC 文档，按结构化标准评估其价值，做出明确决策，并将决策写回 RFC 文件和 GitHub issue。

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行，由 memex 维护者触发
- 输入：RFC 文件路径，或 GitHub issue 编号

---

## 默认动作（无参数时）

无参数直接执行 ADM1 时，先扫描 GitHub issues 找所有待评审的 RFC：

```bash
gh issue list --repo baojie/memex --state open
```

筛选标题含 `RFC-` 的 issue，逐一评审。若无待评审 RFC，报告"无待处理 RFC"后结束。

---

## 执行步骤

### 1. 读取 RFC

读取指定 RFC 文件，提取：
- RFC ID（`RFC-<wiki>-<NNNN>`）
- Status（非 `proposed` 则中止，告知当前状态）
- Problem、Root cause、Proposed change、Alternatives considered

同时获取对应 GitHub issue：
```bash
gh issue view <N> --repo baojie/memex
```

---

### 2. 五维评分

对每个维度打分 0–2，并写出简短理由：

| 维度 | 0 | 1 | 2 |
|------|---|---|---|
| **P 问题真实性** | 无法复现或描述不清 | 可复现但场景窄 | 明确可复现，影响面广 |
| **R 根因准确性** | 根因分析有误 | 部分正确 | 根因定位精准 |
| **S 方案正确性** | 方案不能解决问题 | 能解决但有副作用 | 方案简洁有效 |
| **I 影响范围** | 仅影响提交 wiki | 影响 2–3 个 wiki | 影响所有 wiki 或新建流程 |
| **X 变更风险** | 高风险（可能破坏现有 wiki）| 中等风险，需验证 | 低风险，易回滚 |

**总分 = P + R + S + I + X（满分 10）**

---

### 3. 决策规则

| 总分 | 默认决策 |
|------|---------|
| 8–10 | **accept** — 按原提案实施 |
| 5–7  | **accept-modified** — 核心问题成立，方案需调整（说明调整方向）|
| 3–4  | **defer** — 问题真实但优先级低，等更多 wiki 遇到同类问题再处理 |
| 0–2  | **reject** — 问题不成立或方案错误（说明原因）|

> 维度 X（风险）单项为 0 时，不论总分如何，不得 accept，至少 accept-modified 并附风险缓解方案。

---

### 4. 输出决策报告

在屏幕打印结构化报告：

```
RFC-<wiki>-<NNNN> 评审报告
─────────────────────────
P 问题真实性:   N/2  <理由>
R 根因准确性:   N/2  <理由>
S 方案正确性:   N/2  <理由>
I 影响范围:     N/2  <理由>
X 变更风险:     N/2  <理由>
总分: N/10

决策: accept | accept-modified | defer | reject
理由: <1-3 句话>
[如 accept-modified] 调整方向: <说明>
[如 defer] 触发条件: <什么情况下重新评估>
[如 reject] 不采纳原因: <说明>
```

---

### 5. 更新 RFC 文件

将 Status 字段更新为决策结果（`accepted` / `rejected` / `deferred`）：

```bash
# 用 Edit 工具修改 RFC 文件中的 Status 行
- **Status**: proposed
+ **Status**: accepted   # 或 rejected / deferred
```

如为 `accept-modified`，在 RFC 文件末尾追加：

```markdown
## Evaluation Note

**Decision**: accept-modified (YYYY-MM-DD)
**Adjustment**: <调整方向>
```

---

### 6. 在 GitHub issue 留评审评论

```bash
gh issue comment <N> --repo baojie/memex --body "..."
```

评论格式：

```
## RFC 评审结果

**决策**: accept ✅ | accept-modified 🔧 | defer ⏸ | reject ❌

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | N/2 | ... |
| R 根因准确性 | N/2 | ... |
| S 方案正确性 | N/2 | ... |
| I 影响范围   | N/2 | ... |
| X 变更风险   | N/2 | ... |
| **总分**     | **N/10** | |

**理由**: ...

[如 reject/defer] → issue 关闭。
[如 accept/accept-modified] → 后续在此 issue 跟踪实施进度。
```

如决策为 `reject` 或 `defer`，关闭 issue：
```bash
gh issue close <N> --repo baojie/memex --comment "..."
```

---

## 完成条件

- [ ] RFC Status 已更新（非 `proposed`）
- [ ] GitHub issue 已有评审评论
- [ ] reject/defer 的 issue 已关闭
- [ ] accept/accept-modified 的 issue 保持开放，等待实施
