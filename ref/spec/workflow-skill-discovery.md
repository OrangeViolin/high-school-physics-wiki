# Skill 发现与构造工作流

> 本文档描述基因和 SKILL 文档从"感知到需求"到"写入技能库"的完整流程，
> 以及各环节对应的基因、触发条件和输入输出关系。

---

## 概览

Skill 构造是一个**经验提炼**过程：把在实际执行中反复出现的做法固化为可复用、可调度的形式化文档。整个流程分四个阶段：

```
感知困难 / 识别重复做法
       ↓
   候选发现（SCN4 / NEW15）
       ↓
   知识沉淀（MTD4 / RUL1）
       ↓
   工程化落地（PRJ5 / MTD1 / MTD3 / LNK16）
       ↓
   质量维护（LNT3 / ADM1-2-3）
```

---

## 阶段一：候选发现

### 触发条件

发现候选的信号有两类：

**被动信号**（人类或 Butler 执行过程中观察到）：
- 同一做法在不同轮次或不同页面重复出现 ≥3 次
- 某类任务反复卡壳，需要临时发明解决方案
- 某段流程没有对应的基因，只能靠自然语言描述

**主动扫描**：
- W5 反思轮中，Butler 回顾日志发现重复困难（**NEW15** Dream Round，每 3 次 W5 触发一次）
- 人类从现有页面内容中发现可提炼的行为模式（**SCN4**，适用于 honglou 类 wiki 中人物方法论）

### 输出

候选记录写入 `queue.md` 或提案池，包含：
- 问题描述（触发场景）
- 重复证据（至少 3 次日志条目）
- 初步动作命名建议

> **NEW15 的保守原则**：每次 Dream Round 提案 ≤5 个新动作，提案不自动落地，须等待人工确认后再进入下一阶段。

---

## 阶段二：知识沉淀

候选确认后，在正式工程化之前，先将经验固化为两种中间形式：

### 2a. 实践经验 → memory / 规范（MTD4）

**触发**：每次 W5 反思轮，或人类手动触发。

执行 **MTD4-practice-distill**：
1. 扫描近期 actions 日志和反思日志
2. 识别可归纳的经验教训（错误模式、成功路径、阈值调整）
3. 合并写入 memory 文件（`logs/butler/quality_rules.md` 或项目 memory）
4. 对达到抽象阈值的条目，提取为 skill 草稿或规范文档

### 2b. 标注错误 → 规则积累（RUL1）

**触发**：每次手动修正标注错误后立即执行。

执行 **RUL1-annotation-error-to-rule**：
1. 记录错误现象
2. 分析错误模式（边界条件、歧义场景）
3. 将规则写入规则知识库（格式见 `meta-skill-standards.md §7.2`）
4. 将规则应用到同类章节做预防性修复

> 规则积累是轻量沉淀，不要求立即形成完整 skill 文档——先有规则，再有 skill。

---

## 阶段三：工程化落地

### 3a. 通用基因（PRJ5）

**适用**：大多数情况——将重复做法写成 `skills/gene/` 下的基因文件。

执行 **PRJ5-skill-engineering**：

1. **搜索去重**：确认 `skills/gene/` 和 `skills/` 中无同功能已有动作
2. **分配前缀和编号**：参照 `README.md` 前缀体系，选择语义最贴合的前缀，取当前最大编号 + 1
3. **写文件**：使用标准模板（见 `meta-skill-standards.md §2`），填写 `wu`、`scope`、`sources`、`applicable` 字段
4. **关联脚本**：如动作需要脚本支撑，在文件中明确脚本路径和调用方式
5. **质量标注**：初始标注 `status: draft`，经一次真实验证后升为 `beta`，三次后升为 `stable`
6. **更新 README**：在 `skills/gene/README.md` 对应前缀节追加条目，更新统计行和前缀表文件数
7. **更新 _KEYWORDS.md**：在 `skills/gene/_KEYWORDS.md` 中为新 gene 添加索引条目（keywords/aliases/triggers），或运行 `python3 wiki/scripts/build_gene_keywords.py` 自动重新生成

### 3b. 文学 wiki 方法论页面（MTD1）

**适用**：honglou / three-body 类 wiki 中，将人物行为模式提炼为 `type: skill` 页面。

执行 **MTD1-create-skill**（需要 SCN4 输出作为输入）：
1. 从 SCN4 提案池取候选行为模式
2. 结构化为 `type: skill` 页面（含触发场景、步骤、变体、来源角色）
3. 建页并建立与来源人物页的双向链接

> 此动作仅适用于文学 wiki（`applicable: false` 对 ai-history 等学术类 wiki）。

### 3c. 页面图式模板（MTD3）

**适用**：W9 反思轮中发现某一细分页面类型质量问题的根因是"缺乏可参考模板"。

执行 **MTD3-page-schema-template**：
1. 识别质量问题所属页面细分类型（如"双主角章节概览"、"多事件年份页"）
2. 选取该类型中已有的高质量词条 1–3 篇
3. 解构结构（节顺序、字段、引文密度、图表约定）
4. 写入 `local/template/<type>-<variant>.md`
5. 在对应的 NEW/RCH 基因文件中引用新模板

### 3d. 跨项目移植（LNK16）

**适用**：A wiki 已有成熟动作，B wiki 需要同功能但存在路径/字段差异。

执行 **LNK16-cross-project-skill-port**：
1. 对比 A/B 两项目的路径约定、脚本参数、frontmatter 字段差异
2. 若差异小：直接复用，无需操作
3. 若差异中等：在 B 项目的 `skills/gene/local/` 下建覆盖文件，仅覆盖差异部分
4. 若差异大：在 B 项目单独维护完整副本
5. 更新 B 项目的本地 `README.md`

---

## 阶段四：质量维护

### 4a. Frontmatter 结构检查（LNT3）

**触发**：批量新增或修改 skill/gene 文件后执行。

执行 **LNT3-frontmatter-integrity**：检查所有 `skills/gene/` 文件的 YAML frontmatter 格式、必填字段（`name`/`id`、`wu`、`scope`）、字段类型和值域合法性。与 HKP47 分工：HKP47 查 wiki 页面，LNT3 查 skill 文件。

### 4b. 正式演进通道（ADM1→2→3）

**触发**：当 skill 改动影响 memex 主系统文件（`skills/` 根目录文件、`ref/spec/` 规范、`BIRTH.spec.md`）。

走 RFC 流程（见 `workflow-rfc-cycle.md`）：
1. 在子 wiki 写 RFC 文件 → `/rfc` 提交为 GitHub issue
2. ADM1 评审（五维评分）
3. ADM2 实施 + ADM3 review
4. 关闭 issue，更新 RFC Status → `implemented`

> 仅修改单个 wiki 的 `skills/gene/local/` 文件无需走 RFC，直接提交即可。

---

## 各动作在流程中的位置汇总

| 动作 | 阶段 | 输入 | 输出 |
|------|------|------|------|
| **SCN4**-skill-discover | 候选发现 | 人物/事件页内容 | queue.md 候选条目 |
| **NEW15**-dream-round-proposal | 候选发现 | W5 反思日志（≥3次W5触发） | 提案池（待人工确认） |
| **MTD4**-practice-distill | 知识沉淀 | actions 日志、反思日志 | memory 文件、skill 草稿 |
| **RUL1**-annotation-error-to-rule | 知识沉淀 | 手动修正的标注错误 | quality_rules.md 条目 |
| **PRJ5**-skill-engineering | 工程化落地 | 沉淀后的经验描述 | `skills/gene/` 文件 + README 更新 |
| **MTD1**-create-skill | 工程化落地 | SCN4 候选（文学 wiki 专用） | `type: skill` 页面 |
| **MTD3**-page-schema-template | 工程化落地 | W9 反思发现的图式缺失 | `local/template/` 文件 |
| **LNK16**-cross-project-skill-port | 工程化落地 | 已有成熟动作文件 | 目标项目 `local/` 覆盖文件 |
| **LNT3**-frontmatter-integrity | 质量维护 | `skills/gene/` 全量文件 | lint 报告 |
| **ADM1/2/3** | 质量维护 | RFC 提案 | 主系统改动 + issue 关闭 |

---

## 触发频率建议

| 动作 | 推荐频率 |
|------|---------|
| NEW15 Dream Round | 每 3 次 W5 反思轮自动触发 |
| MTD4 | 每次 W5 反思轮执行 |
| RUL1 | 每次手动修正标注错误后立即执行 |
| PRJ5 | 按需（候选确认后排队） |
| LNT3 | 批量修改 skill 文件后执行 |
| ADM1 | 每 29 轮一次（与 W5 节奏相同） |

---

## 参考

| 文档 | 用途 |
|------|------|
| `meta-skill-standards.md` | Skill 文件结构规范、命名约定、质量等级 |
| `workflow-rfc-cycle.md` | ADM1/2/3 RFC 处理流程 |
| `skills/gene/README.md` | 所有基因索引与前缀体系 |
| `skills/gene/PRJ5-skill-engineering.md` | 工程化执行细节 |
| `skills/gene/MTD4-practice-distill.md` | 实践沉淀执行细节 |
