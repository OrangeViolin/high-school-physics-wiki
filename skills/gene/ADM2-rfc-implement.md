---
name: ADM2-rfc-implement
group: ADM
description: 忠实实施一份已 accepted 的 RFC。先做规范检查与安全检查，再逐条落实 Proposed change 的每项要求，按 memex 规范命名新产物（基因文件、脚本等），评估是否需要全部改动，commit 后移交 ADM3 review。
wu: 50
scope: memex-admin
applicable: true
sources: [memex]
tags: []
born: 2026-05-15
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
□ 2. 创建基因定义 skills/gene/XXX-yyy.md
□ 3. 更新 BIRTH.spec.md Phase N-X
□ 4. 更新 ref/spec/yyy.md
□ ...
```

若 RFC status 不是 `accepted`，报错退出。

---

### 1.5 宪法修改强制审批

在开始实施前，调用审批脚本检查 RFC 是否涉及 CONSTITUTION.md 修改：

```bash
python3 wiki/scripts/rfc_constitution_check.py <rfc-file>
```

若脚本退出码不为 0（涉及宪法修改且未经人工批准），**中止实施**，输出以下信息并要求用户确认：

```
⛔ 本 RFC 涉及 CONSTITUTION.md 修改，需人工批准后方可实施。
请用户确认后，将 RFC 文件 frontmatter 中的 status 改为 pending-approval，
然后重新执行 ADM2。
```

在此之前，ADM2 不得实施任何变更。

---

### 2. 规范检查与安全检查

对 RFC 提案逐项做规范合规和安全审查，**ADM2 不盲从 RFC 提案，发现违规方向时在实施中纠正**。

#### 规范检查清单

| 检查项 | 说明 |
|--------|------|
| **路径约定** | 文件路径/默认值是否违反项目目录规范（BIRTH.spec.md 使用 `docs/wiki/`，非 `site/wiki/`） |
| **命名规范** | 提议的变量名、文件名、frontmatter 字段是否遵守项目约定 |
| **重复/冲突** | 提议的新产物是否与现有基因、脚本、规范文档重复 |
| **宪法合规** | 提案是否符合 CONSTITUTION.md 的核心原则 |
| **基因规范** | 提议的新基因 frontmatter 是否完整（`name`、`description`、`wu`、`scope`、`sources`） |
| **与现有体系一致性** | 提议的 Phase 编号/前缀/编号是否与现有规范冲突 |

#### 安全检查清单

| 检查项 | 说明 |
|--------|------|
| **安全配置** | 是否引入了过于宽松的安全规则（如 deny 规则宽泛通配符） |
| **secure by default** | 默认配置是否安全，用户不干预时不应有安全缺口 |
| **命令注入** | 脚本中使用 shell 命令时是否做了参数转义 |
| **路径遍历** | 用户控制输入拼入文件路径时是否做了合法性校验 |
| **敏感信息** | 是否有密钥、API token、密码硬编码风险 |
| **写操作保护** | 新脚本是否在修改文件时提供了 `--dry-run` 预览模式 |

**发现违规时的处理原则**：
- **路径/默认值违规**：在实施中修正为合规值，在日志中记录偏差原因
- **安全风险**：修正实施方案以消除风险，必要时在 ADM1 评审中补充安全备注
- **严重违规**（无法在 ADM2 范围内修正）：暂停实施，在 issue 评论中说明，请求 RFC 修订

---

### 3. 评估是否需要全部改动

逐项检查：
- 该改动是否已存在（避免重复实施）
- 该改动是否超出 RFC 描述的范围（不扩大，也不缩小）
- 若 RFC 为 `accept-modified`，按 `## Evaluation Note` 的调整方向修改实施方案

对每项标注：`✅ 需要` / `⚠️ 已存在，跳过` / `🔧 按调整方向修改`

---

### 4. 按 memex 规范落地

**基因前缀审批门控**：在创建新基因文件前，必须：

1. 列出所有已使用的前缀（从 `skills/SKILL_W2_Butler基因表达.md` 前缀含义表 + `skills/gene/` 目录下实际文件）
2. 检查 RFC 提议的基因是否能归入现有前缀（`ADM`/`AFF`/`BLK`/…）——如果可以，使用该现有前缀，不新建
3. 只有确无现有前缀可归入时，才允许新建前缀
4. 新建前缀前，必须先在 RFC issue 评论中说明提议的前缀、含义、归入理由，等待 24 小时静默期或用户明确批准

**禁止 ADM2 直接修改 SKILL_W2 元数据**：ADM2 不得在实施 commit 中直接修改：

- `SKILL_W2.md` 的前缀含义表
- `SKILL_W2.md` 的 `ls` 模式匹配表达式
- 基因 `_README.md` / `_KEYWORDS.md` 索引等元数据文件

这些元数据的更新应：
- 由 ADM2 在 RFC issue 评论中提出并标记为"需补充元数据更新"
- 由单独的 housekeeping 流程（或用户在合并后手动）统一更新
- 或由 ADM4-commit（butler 定期提交基因）在下轮循环中自动补充

**新基因文件**（RFC 提议新增脚本时，必须同时建基因定义）：

- 文件位置：`skills/gene/<PREFIX><N>-<slug>.md`
- 前缀选择（参考 `skills/SKILL_W2_Butler基因表达.md` §前缀含义）：
  - 源文本预处理/格式转换 → `PRE`
  - 格式 lint 修复 → `LNT`
  - 管理决策 → `ADM`
  - （其他按 `skills/SKILL_W2_Butler基因表达.md` §前缀含义选择）
- 编号：取该前缀下已有文件最大编号 +1
- frontmatter 必填：`name`、`description`、`wu`、`scope`、`sources`

**新 Python 脚本**：
- 位置：`wiki/scripts/<script_name>.py`
- 按 RFC 的 Algorithm / Normalization rules 完整实现，不简化
- 脚本顶部注释注明来源 RFC ID

**BIRTH.spec.md 更新**：
- 严格按 RFC 指定的 Phase 和位置插入，不随意改 Phase 编号

**其他文档更新**：按 RFC 逐字落实，不添加未经 RFC 提议的内容。

---

### 5. 验证

每项实施完成后验证：
- 新脚本：语法检查（`python3 -m py_compile`），空跑确认无 crash
- 新基因文件：frontmatter 完整，描述准确
- BIRTH/文档更新：与 RFC Proposed change 逐条对照，无遗漏

---

### 6. 提交前调用 ADM3 review

**在 git commit 之前**，调用 ADM3 对当前未提交的改动做 pre-commit review：

- ADM3 此时读取 `git diff`（staged + unstaged），逐项对照 RFC Proposed change
- ADM3 输出 `faithful` / `partial` / `diverged`
- **`partial` 或 `diverged`**：ADM2 根据 ADM3 指出的遗漏/偏差补做修改，再次请求 ADM3 review，直到通过
- **`faithful`**：进入步骤 6 commit

---

### 7. Commit

ADM3 review 通过后，按逻辑分组 commit：

```bash
git commit -m "implement RFC-<wiki>-<NNNN>: <简短描述>

<分项说明>

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

commit 完成后，将 7 位 SHA 传给 ADM3 用于 issue 回复与关闭（ADM3 会拼成完整 URL `https://github.com/baojie/memex/commit/<sha>` 并验证可访问）。

---

### 8. 向用户汇报

输出实施摘要：
- 已实施：每项改动
- 已跳过：原因
- ADM3 review：faithful/partial/diverged 及迭代次数
- commit SHA（由 ADM3 写入 issue 并关闭）

---

## 完成条件

- [ ] 实施清单每项均已处理（实施或有据跳过）
- [ ] 规范检查与安全检查已执行，发现的问题已纠正
- [ ] 新产物按 memex 规范命名
- [ ] ADM3 pre-commit review 结果为 faithful
- [ ] commit 已完成，SHA 已移交 ADM3
- [ ] 未引入 RFC 未要求的额外变更

---

## 日志输出

实施完成后，向 `$MEMEX_ROOT/logs/rfc/RFC-<wiki>-NNNN.md` 追加 ADM2 段落：

```markdown
## ADM2 实施（YYYY-MM-DD）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | ... | ✅ / ⚠️ / ❌ | ... |

**Commits**:
- `[<7位sha>](https://github.com/baojie/memex/commit/<sha>)`: <commit 描述>
```

完整格式见 `$MEMEX_ROOT/ref/spec/workflow-rfc-cycle.md`。
