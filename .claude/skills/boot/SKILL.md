---
description: 执行 BIRTH.md，推进 wiki 建设
---

# /boot

## 调用形式

```
/boot                   # 读取 BIRTH.md，找到第一个未完成的 Phase，继续执行
/boot phaseN            # 直接执行模式：强制执行指定 Phase（如 /boot phase3）
/boot init phaseN       # 初始化模式：N 为数字（如 /boot init phase2）
```

## 普通模式（无参数）

Read `BIRTH.md`, check current progress, advance to next incomplete phase.

## `phaseN` 模式

**触发条件**：参数为 `phaseN`，N 为整数（如 `phase3`）。

读取 `BIRTH.md` 中 Phase N 的内容，按步骤逐条执行：
- 若 Phase N 尚未实例化（`> 状态：未开始`），先提示用户运行 `/boot init phaseN` 完成实例化，再继续
- 若 Phase N 已全部完成（所有 `[ ]` 均为 `[x]`），输出"Phase N 已完成"并停止
- 否则从第一个未勾选的 `[ ]` 步骤开始执行，完成一项后将对应 `[ ]` 改为 `[x]`，更新 `BIRTH.md`
- 若遇到需要人工确认的步骤（如首次 git push、部署操作），暂停并等待用户确认后继续

## `init phaseN` 模式

**触发条件**：参数为 `init phaseN`，N 为整数。

执行以下三步，顺序不可调换：

### Step 1 — 补全 Phase 0 至 Phase N-1

读取本地 `BIRTH.md`，对每个 Phase（0 到 N-1）：
- 若该 Phase 已有完整实例化内容（非 `> 状态：未开始`），跳过
- 若该 Phase 仅有占位行（`> 状态：未开始`），从 `$MEMEX_ROOT/BIRTH.spec.md` 复制对应 Phase 的规范内容，根据本项目已知参数（`local/config.md`、`LAW.md`、`BIRTH.md` 现有信息）填写具体值，所有 `[ ]` 改为 `[x]`（视为已完成），写入 `BIRTH.md`。
- 补全时保留本地已有的实际 commit hash、日期、路径等具体记录，不用规范模板中的占位符覆盖。

### Step 2 — 实例化 Phase N

从 `$MEMEX_ROOT/BIRTH.spec.md` 复制 Phase N 的完整规范内容，写入本地 `BIRTH.md` 的对应 Phase 节（替换原有的 `> 状态：未开始`），执行以下替换：
- 所有 `{{...}}` 占位符用本项目实际参数填写
- 所有 `[ ]` 保持 `[ ]`（待执行）
- `WIKI_LANG`、`WIKI_NAME`、`PORT`、`DEPLOY_TARGET`、`CDN_BASE` 等从 `local/config.md` 读取
- 章节结构、类型体系等从 `LAW.md` 读取
- 语料路径等从 `BIRTH.md` 已有信息读取

### Step 3 — 合规检查

对刚写入的 Phase N 内容执行 `/comply BIRTH.md phase N` 检查：
- 检查内容是否忠实于 `BIRTH.spec.md`（无遗漏步骤、无错误参数）
- 检查占位符是否全部替换（不得有 `{{...}}` 残留）
- 检查与本项目 `LAW.md`、`CONSTITUTION.md` 是否一致
- 发现偏差直接在当前对话中修正，不另起 RFC

完成后输出摘要：已补全哪些 Phase、Phase N 实例化了哪些内容、comply 发现了什么（若无问题则写"无发现"）。
