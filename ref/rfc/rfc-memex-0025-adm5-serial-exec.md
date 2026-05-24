# RFC-memex-0025: ADM5-serial-exec — 通用串行执行器基因

- **Status**: implemented
- **Date**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/141
- **Source wiki**: memex
- **Target**: skills/gene/ADM5-serial-exec.md

---

## Problem

当前系统中存在多个需要"对一组对象逐一带间隔串行处理"的场景，最典型的是 SCN29-pn-reflect-discover，其工作规范明确要求"严格按 PN 逐个处理、禁止跨 PN 合并、每 PN 停顿 5 秒"。但这一执行模式目前分散在各基因的实现细节中，没有形成独立的可复用抽象。

具体痛点：

1. **模式未形式化**：串行执行、固定间隔、失败继续等规则在每个基因中重复描述，没有统一的协议定义
2. **新基因需重写逻辑**：未来需要串行处理的基因（如逐文件 comply、逐 PN 修正）每次都要重新实现循环框架
3. **执行纪律无保障**：没有基因级别的约束声明，"禁止合并/禁止并行/禁止跳过间隔"等铁律容易在实现中被忽视

## Root cause

串行执行是一种跨场景的通用控制模式，但基因体系中缺少对其的形式化定义。现有基因将执行逻辑与领域逻辑耦合在一起。

## Proposed change

在 `skills/gene/` 下新增 `ADM5-serial-exec.md` 基因，定义通用串行执行器协议，包含：

### 1. 输入格式

- `objects`：有序对象列表，每个对象可以是**文件路径**或 **PN 编号**
- `action`：命令模板，以 `{target}` 占位符表示当前对象

### 2. 执行铁律

| 铁律 | 内容 |
|------|------|
| 严格串行 | 处理完一个才能开始下一个，不得将多个对象合并到一次调用 |
| 5 秒间隔 | 每个对象处理完毕后，等待 5 秒再处理下一个 |
| 不可重排 | 按输入列表顺序执行，不得重排序或跳过 |
| 失败继续 | 单个对象处理失败不影响后续，除非 action 本身要求终止 |

### 3. 执行步骤

- Step 0: 解析输入，objects 为空则终止
- Step 1: 展开对象列表
- Step 2: for 循环逐一执行 action（含 5 秒间隔）
- Step 3: 报告汇总（总数/成功/失败/耗时）

### 4. 禁止事项

- ❌ 多对象合并到同一条命令
- ❌ `&` 后台 / `xargs -P` 等并行机制
- ❌ 跳过 5 秒等待
- ❌ 重排序或选择性跳过

### 5. 关系说明

ADM5 是串行执行的控制抽象，不包含领域逻辑。具体领域基因（如 SCN29-pn-reflect-discover、FIX 系列等）引用 ADM5 作为其执行协议，并在上方叠加领域特定的输入输出规范。

## Alternatives

- **不抽象，继续分散定义**：每个需要串行处理的基因独立定义循环逻辑。问题是重复劳动且容易遗漏铁律。
- **做成脚本（如 `serial_exec.py`）**：将串行执行封装为 Python 脚本。问题是基因是 memex 体系中的一等实体，有 frontmatter、wu 计量、合规检查等完整生态支持，脚本无法替代。

## Detailed changes

### 新增文件

`skills/gene/ADM5-serial-exec.md`

### 变更文件

无。ADM5 为纯新增基因，不修改现有文件。

### 向后兼容

ADM5 完全 additive，与现有基因无冲突。现有 SCN29 等基因不会因此变更，而是未来迭代时可选择引用 ADM5 协议。

## Implementation

**Review**: faithful
**Date**: 2026-05-24
**Commits**:
- baojie/memex@8e8a3d65dc2fe57d054e8c56703838f4f69c4eb1: feat: ADM5-serial-exec — 通用串行执行器基因（RFC-memex-0025）
