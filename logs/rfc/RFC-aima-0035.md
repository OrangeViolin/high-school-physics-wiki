# RFC-aima-0035: 修复跨页 PN anchor 链接不滚动的问题

- **来源 wiki**: aima
- **创建日期**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/47

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | URL 格式 `#PageId#NNN-NNNN` 不滚动，有具体触发场景，可复现 |
| R 根因准确性 | 2/2 | 代码确认：`pn=` 分支（第44行）已加 `pn-` 前缀，`pendingPageAnchor` 分支（第169行）遗漏，根因精准 |
| S 方案正确性 | 2/2 | 正则与 pn-citation 解析模式对齐，3行改动，非PN锚点不受影响 |
| I 影响范围   | 1/2 | router.js 为 memex 共享组件，但 pn- 修复仅在含 PN 引用的 wiki 中触发 |
| X 变更风险   | 2/2 | 低风险，条件判断仅在 PN 格式时激活，完全向后兼容，易回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 修复范围极小、根因明确、方案与现有 `?pn=` 处理一致；pn-citation 已在 pn= 分支实现相同逻辑，此处属遗漏补齐。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/47
