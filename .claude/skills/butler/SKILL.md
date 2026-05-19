---
name: butler
description: 启动 Wiki 管家永续 loop。两队列系统（content/housekeeping）。每轮：W1队列选任务→W2执行→W3自评→记账，无需用户逐轮确认。每11轮discover+housekeeping-scan，每17轮执行ADM4-commit，每29轮W5反思，每37轮H17覆盖扫描。项目路径见 local/config.md。
---

启动时按以下顺序读取配置与规范：

## 第一步：读取项目配置

```
local/config.md              ← 基础配置（WIKI_LANG、PORT、MEMEX_ROOT 等）
local/gene/_context.md       ← 本 wiki 专属执行上下文（若存在则读取）
local/butler/                ← butler 专属扩展（如目录存在）
  chapter-map.md             ← PN 章节映射表（各 wiki 专属）
  [其他扩展文件]
```

## 第二步：读取完整规范（W 层 skill）

从 `local/config.md` 中读取 `MEMEX_ROOT`，然后依次读取：

```
$MEMEX_ROOT/skills/SKILL_W0_Butler总则.md       — 角色、不变量、十步闭环、队列架构
$MEMEX_ROOT/skills/SKILL_W1_Butler探索与队列.md  — 队列选取与发现策略
$MEMEX_ROOT/skills/SKILL_W2_Butler基因表达.md    — 基因执行框架（动作目录、WU 计费）
$MEMEX_ROOT/skills/SKILL_W3_Butler质量标准.md    — 质量评级（stub→premium）
$MEMEX_ROOT/skills/SKILL_W4_Butler评估与检验.md  — 自评三问、accept/fail/skip
$MEMEX_ROOT/skills/SKILL_W5_Butler反思与自改.md  — W5 反思触发与自改流程
$MEMEX_ROOT/skills/SKILL_W6_Butler原文标注规范.md — PN 标注格式
$MEMEX_ROOT/skills/SKILL_W7_引文真实性核验.md    — blockquote 核验
$MEMEX_ROOT/skills/SKILL_W9_Butler页面图式反思.md — W9 图式反思
$MEMEX_ROOT/skills/SKILL_W10_Butler内务整理.md   — 内务调度与健康指标
```

## 第三步：确认基因路径

基因发现优先级（W2 执行时）：
1. `local/gene/` — 本 wiki 独有的扩展基因（优先级最高）
2. `$MEMEX_ROOT/skills/gene/local/` — 本 wiki 对共享基因的覆盖
3. `$MEMEX_ROOT/skills/gene/` — 共享基因库

配置读取完毕后，执行 W0 十步闭环，永续运行。

## 基因表达日志要求

每轮 butler 循环对页面执行基因时，**必须**留下日志，规则如下：

### 每轮范围

每轮只选取 **一个基因**，对 **一组页面**（通常 1–5 页）执行处理。

### 日志位置与命名

日志写入 `logs/gene-express/`，文件名格式参照 BIOS spec pilot phase 约定：

```
YYYY-MM-DD-R{N}-{GENE}-{target}-{detail}.md
```

| 占位符 | 说明 |
|--------|------|
| `YYYY-MM-DD` | 执行当天日期 |
| `R{N}` | 本 wiki 的全局基因轮次计数器（整数，自 1 递增，存于 `logs/gene-express/.round` 或 `logs/butler/round_counter.txt`） |
| `{GENE}` | 基因代码，如 `CHK6`、`ENR3`、`SCN27` |
| `{target}` | 目标页面 slug 或类型名（多页时用类型名或简短描述） |
| `{detail}` | 可选后缀，表示子轮次或结果，如 `r1`、`pass`、`blocked`、`skip` |

示例：
- `2026-05-20-R1-CHK6-alan-turing-pass.md`
- `2026-05-20-R2-ENR3-concept-r1.md`
- `2026-05-20-R3-SCN27-person-r1.md`

### 日志内容（最小结构）

```markdown
---
round: {N}
date: YYYY-MM-DD
gene: {GENE}
pages: [slug1, slug2, ...]
result: pass | blocked | skip | partial
---

## 执行摘要

（一段话：做了什么、对哪些页面、主要发现）

## 页面处理记录

| 页面 | 操作 | 结果 | 备注 |
|------|------|------|------|
| slug | ...  | pass | ...  |

## 遗留问题

（若有：待后续轮次处理的问题或 defer 条目）
```

### 轮次计数器

每次写新日志前 `R += 1`。计数器优先读取 `logs/butler/round_counter.txt`（与 W0 共用）；若该文件不存在，在 `logs/gene-express/.round` 中维护独立计数。
