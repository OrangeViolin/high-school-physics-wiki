# RFC-ggs-0002: 首页 BOOK_DISPLAY 默认应使用 'strip' 模式

- **RFC ID**: RFC-ggs-0002
- **来源 wiki**: ggs
- **创建日期**: 2026-05-23
- **GitHub issue**: https://github.com/baojie/memex/issues/128

---

## ADM1 评审（2026-05-23）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题可复现，首页多卡片分散问题确实存在 |
| R 根因准确性 | 2/2 | hero.js BOOK_DISPLAY='card' 导致逐条目渲染 |
| S 方案正确性 | 2/2 | 改为 'strip' 直接解决，方案最小化 |
| I 影响范围   | 1/2 | 仅影响 ggs wiki 首页视觉，单 wiki 配置变更 |
| X 变更风险   | 2/2 | 单行配置改动，极低风险，易回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题清晰，方案直接有效。变更已在 RFC 提交前由 commit 2767bb1 实施。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/128

---

## ADM2 实施（2026-05-23）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | hero.js BOOK_DISPLAY 改为 'strip' | ⚠️ 已存在，跳过 | commit 2767bb1 已实施，当前值为 'strip' |

**Commits**:
- 无新 commit（变更已预先存在）

---

## ADM3 Review（2026-05-23）

**结论**: faithful
**差异说明**: 无——RFC 要求的变更已由 commit 2767bb1 完整实施
**Issue 关闭**: 是
**RFC Status 更新**: implemented
