---
name: ADM1-rfc-evaluate
description: 巡检 memex GitHub issues 中待评审的 RFC，逐一按五维标准评审并输出决策（accept/accept-modified/defer/reject）；也可指定单个 RFC 文件直接评审。ADM1 只负责评审和在 issue 留评论，不做任何实施。实施由 ADM2 执行，review 与关闭由 ADM3 执行。
wu: 20
scope: memex-admin
sources: [memex]
---

# ADM1: RFC 评审

阅读来自子 wiki 的 RFC 文档，按五维标准评分并做出决策。**ADM1 只输出决策和评论，不修改任何 memex 文件，不实施任何变更。**

## 适用范围

- **scope: memex-admin** — 仅在 memex 主仓库中执行
- 输入：无参数（扫描所有 open RFC issue）或单个 RFC 文件路径

---

## 默认动作（无参数时）

扫描 GitHub issues 找所有待评审的 RFC：

```bash
gh issue list --repo baojie/memex --state open
```

筛选标题含 `RFC-` 的 issue，逐一评审。若无待评审 RFC，报告"无待处理 RFC"后结束。

---

## 执行步骤

### 1. 读取 RFC

读取 RFC 文件，提取：
- RFC ID（`RFC-<wiki>-<NNNN>`）
- Status（非 `proposed` 则跳过，告知当前状态）
- Problem、Root cause、Proposed change、Alternatives considered

```bash
gh issue view <N> --repo baojie/memex
```

---

### 2. 五维评分

| 维度 | 0 | 1 | 2 |
|------|---|---|---|
| **P 问题真实性** | 无法复现或描述不清 | 可复现但场景窄 | 明确可复现，影响面广 |
| **R 根因准确性** | 根因分析有误 | 部分正确 | 根因定位精准 |
| **S 方案正确性** | 方案不能解决问题 | 能解决但有副作用 | 方案简洁有效 |
| **I 影响范围** | 仅影响提交 wiki | 影响 2–3 个 wiki | 影响所有 wiki 或新建流程 |
| **X 变更风险** | 高风险（可能破坏现有 wiki）| 中等风险，需验证 | 低风险，易回滚 |

**总分 = P + R + S + I + X（满分 10）**

> 维度 X 为 0 时，不得 accept，至少 accept-modified 并附风险缓解方向。

---

### 3. 决策规则

| 总分 | 决策 |
|------|------|
| 8–10 | **accept** |
| 5–7  | **accept-modified**（说明调整方向）|
| 3–4  | **defer**（说明触发条件）|
| 0–2  | **reject**（说明原因）|

---

### 4. 屏幕输出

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
```

---

### 5. 更新 RFC 文件 Status

- `accept` / `accept-modified` → `accepted`
- `defer` → `deferred`
- `reject` → `rejected`

如为 `accept-modified`，在 RFC 文件末尾追加 `## Evaluation Note` 说明调整方向。

---

### 6. 在 GitHub issue 留评审评论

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

→ 待 ADM2 实施，ADM3 review 后关闭。
```

- **reject / defer**：直接关闭 issue，附原因
- **accept / accept-modified**：保持 issue open，等待 ADM2 → ADM3

---

## 完成条件

- [ ] 每个 RFC 的 Status 已从 `proposed` 更新
- [ ] 每个 issue 已有评审评论
- [ ] reject/defer 的 issue 已关闭（附原因）
- [ ] accept 的 issue 保持 open，等待 ADM2

---

## 日志输出

每次评审完成后，向 `$MEMEX_ROOT/logs/rfc/RFC-<wiki>-NNNN.md` 写入 ADM1 段落：

```markdown
## ADM1 评审（YYYY-MM-DD）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | N/2 | ... |
| R 根因准确性 | N/2 | ... |
| S 方案正确性 | N/2 | ... |
| I 影响范围   | N/2 | ... |
| X 变更风险   | N/2 | ... |
| **总分**     | **N/10** | |

**决策**: accept / defer / reject
**理由**: <1-3 句话>
**GitHub issue**: https://github.com/baojie/memex/issues/N
```

若日志文件不存在，先写文件头（RFC ID、标题、来源 wiki、创建日期），再追加本节。
完整格式见 `$MEMEX_ROOT/ref/spec/workflow-rfc-cycle.md`。
