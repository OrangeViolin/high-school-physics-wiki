# 法源体系规范（Normative Hierarchy）

**定义**：定义本项目规范层级（上位法关系），明确各文件的效力位阶、适用范围及冲突解决原则。所有项目文件（基因、技能、spec、脚本、配置等）均须遵守本规范定义的层级关系。

**适用范围**：所有 Wiki 项目的所有文件。CONSTITUTION.md、LAW.md、CLAUDE.md、`ref/spec/`、`skills/gene/`、`.claude/skills/`、`local/config/`、`wiki/scripts/` 等路径下的文件均受本规范约束。

**引用方式**：本文档为法源体系的唯一定义源。所有涉及上位法关系的描述（包括但不限于 CHK5、CHK6、comply skill、BIRTH.spec.md 中的相关节）均须以本文档为准。更新本文档后须同步检查并修正所有引用。

---

## 规范层级

从高到低共六层，高层级效力高于低层级：

| 层级 | 文件/目录 | 性质 | 说明 |
|------|----------|------|------|
| **L1** | `CONSTITUTION.md` | 宪法 | 最高上位法，所有项目通用，不可违背 |
| **L2** | `LAW.md`（各 Wiki 根目录） | 本地法律 | 宪法之下的本地法律，对本 Wiki 有约束力 |
| **L3** | `CLAUDE.md`（各 Wiki 根目录） | 实施条例 | Claude 入口文件，声明项目规则、PN 映射、页面类型等 binding 规范 |
| **L4** | `ref/spec/*.md` | 技术规范 | L3 声明规范的具体化，包括 workflow、系统接口、数据格式等 |
| **L5** | `.claude/skills/*/SKILL.md` → `skills/gene/*.md`（共享）、`local/gene/`（本地覆盖） | 基因/技能定义 | 可执行的操作定义与检查逻辑，内部 skill > gene |
| **L6** | `local/config/*` → `_context.md` → gene/skill 内嵌规则 → `wiki/scripts/*.py` | 配置/规则/脚本 | 最底层实现，内部按 config > context > rules > script 优先 |

### L1 宪法 — CONSTITUTION.md

- **路径**：`$MEMEX_ROOT/CONSTITUTION.md`
- **定义**：所有 Wiki 项目通用的最高规范，记录不可违背的核心约定。
- **内容**：架构基础（§1）、工具链约束（§2）、数据规范（§3–§10）、写作规范（§11–§16）、命名规约（§17）等。
- **约束力**：所有文件均不得违反。违反即违宪（CHK5 V 组），须立即修正。
- **修改方式**：仅通过 RFC 流程修改（参见 `ref/spec/meta-rfc.md`）。

### L2 本地法律 — LAW.md

- **路径**：各 Wiki 项目根目录下的 `LAW.md`
- **定义**：宪法之下的本地法律，各 Wiki 项目特有的约束规则。
- **内容**：端口号、corpus 路径、PN 映射、页面类型扩展、本 Wiki 特定的禁止操作（deny 列表）等。
- **约束力**：对本 Wiki 内的所有文件有效。不得与 L1 矛盾。与 L3 冲突时以 L2 为准。
- **修改方式**：通过本 Wiki 的 RFC 或直接修改（视项目约定）。

### L3 实施条例 — CLAUDE.md

- **路径**：各 Wiki 项目根目录下的 `CLAUDE.md`
- **定义**：Claude 进入项目时首先读取的入口文件，声明项目规则、PN 映射、页面类型、工作流、命名规约等 binding 规范。相当于"实施条例"（regulation）——将 L1 和 L2 的原则性要求具体化为可操作的项目约定。
- **内容**：`MEMEX_ROOT` 位置、引用的共享 skills、PN 映射范围、页面类型表、本地预览端口、commit 消息规范、本 Wiki 专属的命名约定等。`local/config.md` 中的值（如端口号、`WIKI_LANG`）是 L3 的组成部分。
- **约束力**：对本 Wiki 内的所有文件有效。不得与 L1、L2 矛盾。高于 L4–L6。
- **与 L2 的关系**：LAW.md 定义"必须/禁止"的原则性约束，CLAUDE.md 定义"如何实现"的实施规则。两者冲突时 LAW.md 优先。

### L4 技术规范 — ref/spec/*.md

- **路径**：各 Wiki 项目根目录下的 `ref/spec/` 目录
- **定义**：L3 声明规范的具体化，描述 workflow、系统接口、数据格式、质量标准的详细规范。
- **内容**：`workflow-exit-gate.md`（出库门）、`sys-ports.md`（端口映射）、`data-pn.md`（PN 格式）、`sys-norm-hierarchy.md`（本文档）等。
- **约束力**：不得与 L1–L3 矛盾。高于 L5–L6。
- **与 L3 的关系**：ref/spec/ 是 CLAUDE.md 声明规范的具体化（CONSTITUTION §1.5）。当 spec 文件对应的配置文件存在于 `local/config/` 中时，spec 定义接口规范，config 提供实例值。

### L5 基因/技能定义 — skill > gene

- **路径**：`.claude/skills/*/SKILL.md`（skill 定义）、`skills/gene/`（共享基因）、`local/gene/`（本地覆盖基因）
- **定义**：可执行的检查逻辑与操作定义。技能（skill）定义 Claude 可执行的命令入口；基因（gene）描述具体检查项（A/B/C/D 类）、执行方法、调用示例。
- **内部优先级**：skill > gene。技能定义优先于基因定义。当 skill 调用多个基因时，skill 中约定的执行顺序为最终行为。
- **约束力**：不得与 L1–L4 矛盾。基因/skill 中引用的脚本（L6）须符合其描述的函数签名与调用约定（SC1–SC3）。
- **注意**：`local/gene/` 中的本地覆盖基因受相同层级约束，覆盖声明（`overrides` 字段）仅能替换 L5 同级文件，不能越级覆盖 L1–L4。

### L6 配置/内嵌规则/脚本 — config > context > rules > script

- **路径**：`local/config/`（配置）、`skills/gene/local/_context.md`（运行时上下文）、`skills/gene/*.md` 中 A/B/C/D 检查项等内嵌规则（rules）、`wiki/scripts/*.py`（执行脚本）
- **定义**：最底层实现。配置文件提供实例值（端口、路径、阈值）；`_context.md` 提供 butler 运行时刻的工具路径、PN 格式、语料位置等执行上下文（不覆盖法律文件，但 butler 必须遵守）；内嵌规则是基因中定义的具体检查条件与修复方式（如 FIX24 的 A1–D3 检查表）；脚本是执行具体操作的代码。
- **内部优先级**：config > context > rules > script。配置值优先于上下文值，上下文值优先于基因内嵌规则，内嵌规则优先于脚本硬编码行为。
- **约束力**：须遵守所有上层规范。脚本的调用约定须与调用它的基因（L5）一致（SC 组检查）。配置值须与 spec（L4）定义的接口一致。`_context.md` 在运行时刻有效，不覆盖法律文件，但提供具体实例配置。

---

## 冲突解决原则

### 纵向冲突（不同层级间）

| 情形 | 原则 |
|------|------|
| 高层与低层冲突 | 以高层为准。如 CLAUDE.md 某配置与 CONSTITUTION.md 冲突，CONSTITUTION 优先。 |
| 低层引用高层不存在的内容 | 按"沉默即允许"处理。如 L4 spec 未定义某格式，L5 gene 可自行定义。 |
| 高层未规定，低层有规定 | 低层规定有效。如宪法未规定端口号，CLAUDE.md 中声明的端口号即为约束。 |

### 横向冲突（同层级）

| 情形 | 原则 |
|------|------|
| 同一 Wiki 内 `ref/spec/` 文件之间冲突 | 以 `sys-norm-hierarchy.md`（本文档）为框架确定优先级，主题 spec（如 `workflow-*.md`）优先于通用 spec（如 `sys-*.md`）。 |
| 共享基因与本地覆盖基因冲突 | 本地覆盖基因有效（`local/gene/ > skills/gene/`），但须在 frontmatter 声明 `overrides` 和 `override_reason`。 |
| gene/skill 引用脚本，脚本的实际行为与 gene 描述不一致 | SC1–SC3 流程要求：gene 是脚本的上位法，脚本须修正以符合 gene 描述，或更新 gene 描述并通过 RFC。 |

### 特殊规则

- **LAW.md 与 CLAUDE.md 冲突**：以 LAW.md 为准（L2 > L3）。LAW.md 定义"必须/禁止"的原则性约束，CLAUDE.md 定义"如何实现"的实施细则。
- **CHK5 中的 P 组（Spec 上位法检查）**：当被检查文件有同名 `.spec.md` 时，spec 是该文件的上位法。这是 L4（spec）对同类文件的特殊情况，不改变通用层级。
- **CHK5 中的 SC 组（Script 调用基因上位法）**：调用某脚本的 gene 是该脚本的上位法。这是 L5（gene）对 L6（script）的单向约束，不改变通用层级。

---

## 在 CHK 体系中的应用

| 检查组 | 关联层级 | 说明 |
|--------|---------|------|
| CHK5 V 组 | L1 | 违宪检查，依据 CONSTITUTION.md |
| CHK5 D1/D2/D4 | L2–L3 | CLAUDE.md / LAW.md 必需内容存在性检查 |
| CHK5 P 组 | L4→文件 | Spec 上位法检查（同名 spec 对文件的约束） |
| CHK5 SC 组 | L5→L6 | 基因对脚本的上位法检查 |
| CHK5 T 组 | 全层级 | 过时内容检查（引用已不存在的上层文件） |
| CHK6 规范层级 | L1–L3 | Wiki 页面合规检查依 L1 CONSTITUTION / L2 CLAUDE / L3 LAW 顺序优先 |
| comply skill | 全层级 | 入口：根据文件类型触发对应层级检查 |

---

## 修订历史

| 日期 | 变更 |
|------|------|
| 2026-05-24 | 初始创建，定义六层法源体系 |
