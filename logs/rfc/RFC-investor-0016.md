# RFC-investor-0016: build_chapter_pages 模板生成 chapter_map.json 时应使用 pn_prefix 作键

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/112

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor wiki 实测 PN 跳转目标错误，P0x 引注全部失效；investor 本地已修复证明问题真实 |
| R 根因准确性 | 2/2 | enumerate 下标替代 pn_prefix 作键，根因精确 |
| S 方案正确性 | 2/2 | 模板修正 + lint 断言 + 注释说明三层防御各自独立有效 |
| I 影响范围   | 2/2 | PN 跳转是 wiki 核心功能，防止所有新 wiki 复现 |
| X 变更风险   | 2/2 | memex 模板是 stub；lint 纯追加；investor 已修复 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — Target `wiki/scripts/build_chapter_pages.py`（stub 注释）和 `build_registry.py`（lint）。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/112
