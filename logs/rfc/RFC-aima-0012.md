# RFC-aima-0012 处理日志

**RFC 标题**: pn-label CSS 应由 pn-citation 插件自身注入，而非各 wiki 本地样式
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现，ai-history/aima/tongjian 均需各自维护重复 CSS |
| R 根因准确性 | 2/2 | 根因精准：插件功能与 CSS 分离，违反内聚原则 |
| S 方案正确性 | 2/2 | 方案简洁有效，init() 注入 style，各 wiki 只保留个性化覆盖 |
| I 影响范围   | 2/2 | 影响所有 wiki（共享插件） |
| X 变更风险   | 2/2 | 低风险，JS 注入样式，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: pn-citation 是 memex 共享插件，其 CSS 应自包含而非分散在各 wiki local 样式中。
**GitHub issue**: https://github.com/baojie/memex/issues/13

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
