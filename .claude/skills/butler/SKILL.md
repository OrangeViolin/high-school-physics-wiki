---
name: butler
description: 启动 Wiki 管家永续 loop。两队列系统（content/housekeeping）。每轮：W1队列选任务→W2执行→W3自评→记账，无需用户逐轮确认。每11轮discover+housekeeping-scan，每17轮自动/wiki发布，每29轮W5反思，每37轮H17覆盖扫描。项目路径见 local/config.md。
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
