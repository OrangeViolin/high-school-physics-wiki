# RFC-investor-0015: build_chapter_pages 模板中书籍前后置页应强制使用 type: chapter

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/111

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | aima 和 investor 两个 wiki 均犯过同样错误，系统性认知缺口；影响已实际观测 |
| R 根因准确性 | 2/2 | BIOS.spec.md 未明文说明前后置页也须 type:chapter；NON_CHAPTER_META 错误范式从参考实现传播 |
| S 方案正确性 | 2/2 | 三层防御（文档警示 + 模板修正 + lint 断言）各自独立有效；pn_prefix 作为判据可靠 |
| I 影响范围   | 2/2 | 防止所有 wiki 重犯，修复根源性认知缺口 |
| X 变更风险   | 2/2 | 文档变更 + bug 修复 + 纯追加 lint，风险极低 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — Target BIOS.spec.md 和 build_chapter_pages.py 路径已确认。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/111
