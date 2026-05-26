---
name: ADM1-rfc-evaluate
group: ADM
description: 巡检 memex GitHub issues 中待评审的 RFC，逐一按规范与安全预检 + 五维标准评审并输出决策（accept/accept-modified/defer/reject）；也可指定单个 RFC 文件直接评审。ADM1 只负责评审和在 issue 留评论，不做任何实施。实施由 ADM2 执行，review 与关闭由 ADM3 执行。
wu: 30
scope: memex-admin
applicable: true
sources: [memex]
tags: []
born: 2026-05-15---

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

### 1.5 规范与安全预检

在详细打分之前，先对 RFC 提案做快速规范合规和安全预检，结果影响五维评分中的 **S（方案正确性）** 和 **X（变更风险）** 维度。

#### 规范预检

| 检查项 | 违规表现 | 对评分的影响 |
|--------|---------|------------|
| **路径约定** | 提案使用 `site/wiki/` 等非标路径 | S 扣 1 分（方案未遵守项目规范） |
| **命名规范** | 文件名/变量名/字段名违反约定 | S 酌情扣分 |
| **与现有体系重复** | 提案内容已有现成基因/脚本覆盖 | S 扣至多 1 分（方案重复造轮） |
| **宪法合规** | 违反 CONSTITUTION.md 核心原则 | 直接 defer/reject |
| **宪法修改** | 提案涉及修改 CONSTITUTION.md 本身 | 不得自主 accept，标记"需人工批准" |

#### 安全预检

| 检查项 | 风险表现 | 对评分的影响 |
|--------|---------|------------|
| **配置过于宽松** | deny 规则使用宽泛通配符、权限过大 | X 扣至多 1 分 |
| **不安全默认值** | 默认配置有安全缺口（用户不干预即不安全） | X 扣 1 分 |
| **敏感信息** | 提案涉及密钥/token/密码处理但无保护措施 | X 扣至多 2 分或 defer |

#### 处理原则

- **轻微违规**（仅 S 或 X 扣 1 分）：在评分中体现，评审评论中备注"ADM2 实施时需注意修正"
- **中等违规**（S 和 X 各扣 1 分，总分降至 5-7）：标记为 accept-modified，要求调整方向
- **严重问题**（违反宪法、硬编码密钥等）：直接 defer 或 reject，issue 评论说明原因
- **宪法修改**（提案涉及 CONSTITUTION.md 本身）：无论总分多少，不得由 ADM1 自主 accept。标记为 **accept-pending-approval**，在评审评论末尾显式注明 `⛔ 需人工批准：本提案涉及宪法修改，ADM2 不得自行实施，须等待用户确认后方可执行`。issue 保持 open，不关闭，不流转至 ADM2。

---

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
| — | **accept-pending-approval**（涉及宪法修改时使用，不受总分限制）|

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

规范预检:  OK | 需注意 <问题>
安全预检:  OK | 需注意 <问题>

决策: accept | accept-modified | defer | reject
理由: <1-3 句话>
```

---

### 5. 更新 RFC 文件 Status

- `accept` / `accept-modified` → `accepted`
- `accept-pending-approval` → `pending-approval`（保持 open，不流转）
- `defer` → `deferred`
- `reject` → `rejected`

如为 `accept-modified`，在 RFC 文件末尾追加 `## Evaluation Note` 说明调整方向。
如为 `accept-pending-approval`，在 RFC 文件末尾追加 `## 人工批准` 占位节，注明"待用户确认后实施"。

---

### 6. 在 GitHub issue 留评审评论

```
## RFC 评审结果

**决策**: accept ✅ | accept-modified 🔧 | accept-pending-approval ⛔ | defer ⏸ | reject ❌

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | N/2 | ... |
| R 根因准确性 | N/2 | ... |
| S 方案正确性 | N/2 | ... |
| I 影响范围   | N/2 | ... |
| X 变更风险   | N/2 | ... |
| **总分**     | **N/10** | |

**规范预检**: OK | 需注意 ...
**安全预检**: OK | 需注意 ...

**理由**: ...

→ 待 ADM2 实施，ADM3 review 后关闭。
```

- **reject / defer**：直接关闭 issue，附原因
- **accept / accept-modified**：保持 issue open，等待 ADM2 → ADM3
- **accept-pending-approval**：保持 issue open，在评论末尾显式标注 `⛔ 需人工批准：本提案涉及宪法修改，ADM2 不得自行实施，须等待用户确认后方可执行`。不流转至 ADM2，直至用户确认。

---

## 完成条件

- [ ] 每个 RFC 的 Status 已从 `proposed` 更新
- [ ] 每个 RFC 已做规范预检和安全预检（含宪法修改检查）
- [ ] 每个 issue 已有包含规范/安全预检意见的评审评论
- [ ] reject/defer 的 issue 已关闭（附原因）
- [ ] accept / accept-modified 的 issue 保持 open，等待 ADM2（规范/安全注意事项已标注）
- [ ] accept-pending-approval 的 issue 已标记 `⛔ 需人工批准`，不流转至 ADM2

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
**规范预检**: OK / 需注意 ...
**安全预检**: OK / 需注意 ...
**GitHub issue**: https://github.com/baojie/memex/issues/N
```

若日志文件不存在，先写文件头（RFC ID、标题、来源 wiki、创建日期），再追加本节。
完整格式见 `$MEMEX_ROOT/ref/spec/workflow-rfc-cycle.md`。
