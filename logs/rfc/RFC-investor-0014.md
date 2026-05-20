# RFC-investor-0014: home plugin 书籍导航改为全书单行 chip 横排

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/109

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 前言/附录 chip 在三张分组卡片中各出现一次，视觉冗余明确，期望效果有具体示例 |
| R 根因准确性 | 2/2 | `BOOK_META.map(m => renderBookCard(m, pages))` 每张卡片都拼入全量 preface/appendix，根因清晰 |
| S 方案正确性 | 2/2 | 新增函数 + feature flag 设计干净；`BOOK_META` 保留，向后兼容；chip CSS 类复用 |
| I 影响范围   | 2/2 | investor 首页体验显著提升，其他 wiki 无影响 |
| X 变更风险   | 2/2 | 纯追加：新函数 + hero.js 新 export；默认 `'cards'` 保持现有行为 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — Target `wiki/public/plugins/home/index.js` 及 `investor/docs/wiki/local/config/hero.js` 路径已确认。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/109

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | renderBookStrip(pages) 新增 | ✅ | PREFACE_IDS → chapter 升序 → APPENDIX_IDS，含 chipLabel 截断 |
| 2 | `<div class="book-strip">` 包裹，无分组标题 | ✅ | |
| 3 | BOOK_DISPLAY='strip' 导出至 investor hero.js | ✅ | |
| 4 | index.js 扩展导入 BOOK_DISPLAY | ✅ | `{ BOOK_META, BOOK_DISPLAY }` |
| 5 | BOOK_DISPLAY==='strip' 分支派发 | ✅ | 否则保留原 renderBookCard 循环 |
| 6 | BOOK_META 保留向后兼容 | ✅ | 其他 wiki 无需修改 |

**Commits**:
- `c9ae4a1`: feat(home): 新增 renderBookStrip + BOOK_DISPLAY 开关，支持全书单行 chip 横排（memex）
- investor@`0791747`: feat(home): hero.js 新增 BOOK_DISPLAY='strip' 启用全书单行 chip 横排

---

## ADM3 Review（2026-05-21）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
