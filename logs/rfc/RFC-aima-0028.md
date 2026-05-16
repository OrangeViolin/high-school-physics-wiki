# RFC-aima-0028 处理日志

**RFC 标题**: math 文字字号归入 main.css
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 行内公式偏大问题明确可复现，影响所有含 math 的页面 |
| R 根因准确性 | 2/2 | 定位精准：wiki 无自有 CSS，完全由 KaTeX CDN 控制 |
| S 方案正确性 | 2/2 | 方案简洁有效，字号取值有理有据 |
| I 影响范围   | 1/2 | 共享 CSS 基础设施变更，收益集中于使用 KaTeX 的 wiki |
| X 变更风险   | 2/2 | 纯新增 CSS + 一行 import，零风险易回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实、方案简洁、风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/30

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 `wiki/public/css/math.css` | ✅ | 内容与 RFC 一致 |
| 2 | `main.css` 注册 `@import "./math.css"` | ✅ | 插在 history.css 与 nav.css 之间 |

**Commits**:
- 6a7c24b: implement RFC-aima-0028: math 文字字号归入 math.css

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
