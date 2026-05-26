---
id: RFC-memex-0033
title: 时区插件——设置可选本地时区，时间按本地显示
source_wiki: memex
created: 2026-05-27
---

## ADM1 评审（2026-05-27）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可感知：不同时区用户看到的时间不一致，无任何时区转换机制。recent/history 等时间显示均为服务器原始时间 |
| R 根因准确性 | 2/2 | 根因精准：数据层未统一采用 Unix timestamp，显示层未做时区转换，无插件基础设施 |
| S 方案正确性 | 2/2 | 方案完整。三层覆盖：存储标准化（Unix timestamp）+ 插件化（timezone 插件 + formatLocalTime）+ BIRTH 初始化集成 |
| I 影响范围 | 2/2 | 影响所有 wiki 和所有时间显示组件（recent/history/bookmark 等），全局性基础设施变更 |
| X 变更风险 | 1/2 | 中等风险。涉及多个已有插件改造（recent/history），需逐项验证不破坏现有功能。新插件为只读不侵入，改造部分可逐步推进 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 问题真实，根因清晰，方案层层递进。新建插件无侵入，改造可逐步推进。

**规范预检**: OK
**安全预检**: OK — 用户端 JS 插件，仅影响显示层，不涉及数据传输
**GitHub issue**: https://github.com/baojie/memex/issues/198

---

## ADM2 实施（2026-05-27）

| # | 实施项 | 文件 | 状态 |
|---|--------|------|------|
| 1 | timezone 插件核心（formatLocalTime + IANA 时区列表 + 设置 UI） | wiki/public/plugins/timezone/index.js | ✅ |
| 2 | 插件说明文档 | wiki/public/plugins/timezone/README.md | ✅ |
| 3 | recent changes 时间显示改造 | wiki/public/plugins/recent/index.js | ✅ |
| 4 | diff 时间显示改造 | wiki/public/plugins/diff/index.js | ✅ |
| 5 | semantic-history 时间显示改造 | wiki/public/plugins/semantic-history/index.js | ✅ |
| 6 | onRenderSettings / onFormatTime hook 注册 | wiki/public/js/core.js | ✅ |
| 7 | 设置页容器 + hook 调用 | wiki/public/js/special.js | ✅ |
| 8 | BIRTH.spec.md Phase 0-A TIMEZONE 步骤 | BIRTH.spec.md | ✅ |

**Commit**: baojie/memex@e8c2c9c61234b62eb029fd6cb01a7e2d3f1ebfae

---

## ADM3 Review（2026-05-27）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented (→ `implemented`)
