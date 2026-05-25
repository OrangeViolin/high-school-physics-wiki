# RFC-buffett-0006 处理日志

**RFC 标题**: 主页 hero 统计区移除 person 数量
**Source wiki**: buffett
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `· 0 person` 在多卷 wiki 无意义 |
| R 根因准确性 | 2/2 | renderHome 无条件渲染 personCount |
| S 方案正确性 | 2/2 | `personCount > 0` 条件判断简洁零风险 |
| I 影响范围 | 2/2 | 仅 home/index.js 一处 |
| X 变更风险 | 2/2 | 纯条件渲染，存量 wiki 行为不变 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题小但明显，方案零风险。

**GitHub issue**: https://github.com/baojie/memex/issues/176

---

## Post-close improvement（2026-05-26）

条件渲染仅隐藏了显示层，personCount 的计算和传参仍在。后完全移除：

- `home/index.js`：删除 `personCount` 计算、`personSegment` 逻辑、`buildHeroHtml` 传参
- `hero/index.js`：删除 `buildHeroHtml` 函数签名和 countText 中的 personCount 段

**Commits**:
- baojie/memex@7ef2b61: fix(home,hero): 彻底移除 hero 统计区 personCount
