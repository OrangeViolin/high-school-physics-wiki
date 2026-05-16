# RFC-aima-0038: 系统性审计所有 JS/插件中硬编码的 pages/history 路径

- **来源 wiki**: aima
- **GitHub issue**: https://github.com/baojie/memex/issues/52
- **创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | source-view ?source= 路由 404 明确可复现，分桶页面均受影响，有历史教训佐证 |
| R 根因准确性 | 2/2 | 根因清晰：插件直拼路径字符串未经 _pageFile/_historyBucket 抽象层，审计底稿完整 |
| S 方案正确性 | 2/2 | Part A 精确局部修复，Part B 全库审计，Part C 规范补充，方案简洁无副作用 |
| I 影响范围   | 1/2 | 主要影响 aima wiki 前端 JS；Part C 涉及 CONSTITUTION.md 会影响所有 wiki |
| X 变更风险   | 2/2 | 低风险，A1 单行修复易回滚，B/C 类均为错误消息和注释调整 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实、根因清晰、方案充分，分桶体系需要统一封装访问路径，3 类修复有明确优先级。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/52
