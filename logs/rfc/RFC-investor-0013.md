# RFC-investor-0013: home plugin book card chip 显示原始 ID 而非中文标签

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/108

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | preface/appendix chip 显示原始 ID（yizhexi、xu4ban 等），chapter chip 永远命中 `Ch.N` 分支；问题明确且可复现 |
| R 根因准确性 | 2/2 | 三处根因精确定位（第 133/138/144 行）；逻辑路径分析正确 |
| S 方案正确性 | 1/2 | 修改 1/2 方向正确，但未处理长 label：`zhuanji` 为 12 字（本杰明·格雷厄姆生平简介），`daoshu` 为 8 字，chip 宽度有限将溢出；需加 `chipLabel()` 截断辅助函数 |
| I 影响范围   | 2/2 | 首页 book card 可见 UI bug，影响所有访问者；修复后体验明显提升 |
| X 变更风险   | 1/2 | 修改 3（`第${n}章`）低风险；修改 1/2 若不加截断会引入新 UI 问题 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**调整方向**: ADM2 新增 `chipLabel(label, max=5)` 截断函数（超出 5 字追加 `…`），修改 1/2 改为 `${escapeHtml(chipLabel(pages[id].label || id))}`。
**规范预检**: OK — Target `wiki/public/plugins/home/index.js` 路径已确认存在。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/108

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求（accept-modified） | 状态 | 说明 |
|---|--------------------------|------|------|
| 1 | 新增 chipLabel(label, max=5) 截断辅助函数 | ✅ | 超 5 字追加 `…`，置于 renderBookCard 之前 |
| 2 | preface chip 使用 label（含截断） | ✅ | `escapeHtml(chipLabel(pages[id].label \|\| id))` |
| 3 | appendix chip 使用 label（含截断） | ✅ | 同上 |
| 4 | chapter chip 使用 `第${n}章` | ✅ | 移除无效 `/^第\d+章/` 正则分支 |
| 5 | title 属性改为显示完整 label | ✅ | 鼠标悬停可见完整标签 |

**Commits**:
- `126b874`: fix(home): book card chip 显示中文 label，加 chipLabel 截断长标签

---

## ADM3 Review（2026-05-21）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
