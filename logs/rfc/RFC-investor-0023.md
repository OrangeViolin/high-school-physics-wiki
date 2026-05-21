# RFC-investor-0023 处理日志

**RFC 标题**: 事故报告 — index.html 实例化时写入错误路径导致本地 dev 静默回退 CDN
**Source wiki**: investor
**创建日期**: 2026-05-22

---

## ADM1 评审（2026-05-22）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor wiki 实际发生，本地 dev 静默回退 CDN，所有本地配置失效，排查路径极长 |
| R 根因准确性 | 2/2 | memex.min.* 名称像生产产物，模板无禁止说明，AI/手动编辑均易写错 |
| S 方案正确性 | 2/2 | 模板加警告注释 + BIRTH Phase 1 加 bash 验收，在错误写入前阻断 |
| I 影响范围   | 2/2 | 所有新建 wiki 均从此模板实例化，全局防护 |
| X 变更风险   | 2/2 | 仅加注释和 checklist，零运行时风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 真实事故，高影响，修复成本为零，属必要防护。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/121
