# RFC-memex-0013: 原子动作更名为基因（atomic → gene）

- **Source wiki**: memex
- **Target**: `skills/atomic/`、`scripts/atomic/`、全局文本引用（61 个文件 / 223 处"原子动作"，75 个文件 / 255 处"atomic"）
- **Status**: proposed
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/58

---

## Problem

当前用"原子动作"（atomic action）命名 `skills/atomic/` 下的 306 个 spec 文件。这个命名来源于"不可再分的最小操作单元"的直觉，但随着系统演化，它暴露了三个问题：

1. **隐喻不完整**：原子动作只描述了"不可再分"，没有描述"如何被使用"。实际上这些 spec 的价值在于：它们通过 **BIOS** 和 **skill** 被调用，最终"表达"成具体 wiki 的内容——这正是生物学中**基因表达**（gene expression）的结构。

2. **可组合性被遮蔽**：基因可以在不同生物体（wiki）中差异化表达，受调控序列（bios/skill）影响。"原子"暗示孤立性，"基因"暗示可调控的表达潜力，后者更准确。

3. **英文命名 `atomic` 歧义大**：`atomic` 在工程语境中首先联想到"原子操作"（事务、锁），而非"可复用规范单元"。`gene` 无此歧义。

### 新概念框架

```
基因（gene）
    │
    ├── 通过 BIOS 表达 ──→ wiki 的初始化配置（环境/路径/约束）
    └── 通过 skill 表达 ──→ wiki 的具体内容操作（执行步骤/代码示例）
```

基因本身是"潜在能力的规范描述"；基因表达（gene expression）是"在特定 wiki 上的激活与执行"。这个隐喻同时解释了：
- 为什么有 `local/` 覆盖目录：同一基因在不同物种（wiki）中的差异化表达
- 为什么基因可以组合：多基因协同表达形成复杂功能

---

## Root cause

系统在 2026-05-10 首次将原子动作拆分为独立文件时，命名沿用了早期设计文档的"原子"隐喻，未经严格评审。随后快速扩张至 306 个文件，命名已被大量引用，改名成本线性增长。

---

## Proposed change

### 1. 概念层（文档与叙述）

| 旧术语 | 新术语 |
|--------|--------|
| 原子动作 | 基因 |
| 原子动作库 | 基因库 |
| 原子动作 spec | 基因规范 |
| 执行原子动作 | 基因表达 |

### 2. 目录与路径

| 旧路径 | 新路径 |
|--------|--------|
| `skills/atomic/` | `skills/gene/` |
| `skills/atomic/local/` | `skills/gene/local/` |
| `scripts/atomic/` | `scripts/gene/` |

### 3. 文本替换（全局）

**中文**：
```
原子动作 → 基因
原子行动 → 基因
原子动作库 → 基因库
原子规范 → 基因规范
```

**英文/代码**：
```
atomic action → gene
atomic_action → gene
atomic/ → gene/
SKILL_W2_Butler原子行动 → SKILL_W2_Butler基因表达（文件名同步）
```

**BIOS/skill 中的路径引用**：
```
skills/atomic/ → skills/gene/
```

### 4. 受影响文件范围

- `skills/atomic/*.md`（306 个基因规范文件，仅移目录，文件名不变）
- `skills/atomic/README.md` → `skills/gene/README.md`（更新标题与描述）
- `scripts/atomic/*.py`（8 个工具脚本，路径引用更新）
- `BIOS.spec.md`（多处 `skills/atomic/` 路径引用）
- `GUIDE.md`（"287 个原子动作"等统计描述）
- `skills/SKILL_W2_Butler原子行动.md` → `skills/SKILL_W2_Butler基因表达.md`
- `skills/SKILL_W10_Butler内务整理.md`（内部引用）
- `ref/spec/meta-framework.md`、`workflow-skill-discovery.md`
- `ref/summary/技术架构演化.md`
- `ref/rfc/` 下引用 atomic 的历史 RFC（保留原文，头部加注"旧称：原子动作"）

### 5. 历史 RFC 的处理策略

历史 RFC（0003、0009、0010、0011）中出现的"原子动作"和"atomic"**保留原文不修改**，仅在各文件顶部 Target 字段下方加一行注释：

```markdown
> **命名备注**：本 RFC 写作时使用旧术语"原子动作"，2026-05-17 起统一更名为"基因"，见 RFC-memex-0013。
```

---

## 实施步骤

1. **git mv** `skills/atomic/` → `skills/gene/`（保留 git history）
2. **git mv** `scripts/atomic/` → `scripts/gene/`
3. **全局文本替换**：中文"原子动作/原子行动"→"基因"，英文"atomic/"→"gene/"（排除 `.git/`、历史 RFC 正文）
4. **重命名 skill 文件**：`SKILL_W2_Butler原子行动.md` → `SKILL_W2_Butler基因表达.md`，并更新其内部标题
5. **更新历史 RFC**：各加一行命名备注
6. **验证**：`grep -r "原子动作" . --include="*.md" | grep -v rfc-memex-001[0-1]` 应无输出

---

## Alternatives considered

**方案 A：保留 atomic，仅在文档中补充"基因"类比**  
治标不治本——隐喻不一致会长期造成认知摩擦，新成员须学两套语言。

**方案 B：改名为"模块"（module）或"组件"（component）**  
过于工程化，丢失"表达/调控"的生物学隐喻，无法解释 local/ 覆盖和 bios/skill 的关系。

**方案 C：只改中文，英文保留 atomic**  
中英混用制造新的不一致，且代码路径（`skills/atomic/`）是最高频引用源，必须一并改。
