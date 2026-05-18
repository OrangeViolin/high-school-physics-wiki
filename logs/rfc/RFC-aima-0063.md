# RFC-aima-0063 处理日志

**RFC 标题**: semantic-query 应内建 pages.json fallback，kb.json 改为可选增强
**Source wiki**: aima
**创建日期**: 2026-05-19

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | index.js line 584-598 直接确认 kb.json 为唯一数据源；aima 有 KB_URL workaround 佐证 |
| R 根因准确性 | 2/2 | 插件将 kb.json 当必需项，未考虑 pages.json 作为通用降级；根因定位准确 |
| S 方案正确性 | 2/2 | loadKB() fallback 逻辑最小，不影响 kb.json 正常路径；kbData 结构不变 |
| I 影响范围   | 2/2 | 所有无 kb.json 的 wiki（aima/tongjian 等）受益；有 kb.json 的 wiki 不受影响 |
| X 变更风险   | 1/2 | 插件 RFC，browser 验证受限；fetch fallback 逻辑正确但无真实渲染测试 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 改动方向正确，最小修复；pages.json 始终存在于所有 wiki，是安全的 fallback 选择。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/81

---
