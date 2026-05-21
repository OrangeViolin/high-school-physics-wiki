# RFC-investor-0018: wikify_chapters.py 应跳过标题行，避免注入 [[wikilink]]

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/115

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | Phase 9-C 实测 17 处标题 wikilink 违规，分布 14 个页面，问题真实 |
| R 根因准确性 | 2/2 | 标题行未跳过是根因；当前脚本已含 _skip_line()，ADM2 核实时间点差异 |
| S 方案正确性 | 2/2 | re.match(r'^#{1,6}\s') 精确，frontmatter/代码块一并处理，方案完整正确 |
| I 影响范围   | 2/2 | 所有使用 wikify_chapters.py 的 wiki 均受保护 |
| X 变更风险   | 2/2 | 跳过逻辑只添不改，幂等，无回归风险 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — 目标路径正确
**安全预检**: OK — 无安全风险
**GitHub issue**: https://github.com/baojie/memex/issues/115

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 跳过标题行 H1–H6 | ⚠️ 已存在，跳过 | `_skip_line()` 第 199 行 `s.startswith('#')` 已覆盖 |
| 2 | 跳过 YAML frontmatter | ⚠️ 已存在，跳过 | `RE_FM` 第 195 行，frontmatter 在循环外处理 |
| 3 | 跳过代码块 | ⚠️ 已存在，跳过 | `in_code_block` 第 225 行，` ``` ` 切换 |

三项要求均已在当前代码中实现，无需任何代码变更。

**Commits**: 无（already-implemented）

---

## ADM3 Review（2026-05-21）

**结论**: already-implemented
**差异说明**: RFC 三项要求全部已在 `wikify_chapters.py` 现有代码中实现；问题可能发生在更早版本，当前无缺陷。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
