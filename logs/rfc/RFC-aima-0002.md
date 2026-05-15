# RFC-aima-0002 处理日志

**RFC 标题**: Add `lint_list_spacing` as a standard post-import atomic action
**Source wiki**: aima
**创建日期**: 2026-05-15

---

## ADM1 评审（2026-05-15）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 337 处 list marker 缺空格，TOC/章节渲染为纯文本，有复现数据 |
| R 根因准确性 | 2/2 | Pandoc epub→MD 系统性不加空格，根因准确 |
| S 方案正确性 | 2/2 | 独立脚本+原子动作，三条规则覆盖三种模式，幂等 |
| I 影响范围   | 2/2 | 影响所有 epub 来源 wiki |
| X 变更风险   | 2/2 | 低风险：仅在行首添加空格，不改内容 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 系统性问题，有明确修复规则，独立可重跑，标准化后惠及所有 epub wiki。
**GitHub issue**: https://github.com/baojie/memex/issues/2

---

## ADM2 实施（2026-05-15）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 `wiki/scripts/lint_list_spacing.py` | ✅ | 三条规则，frontmatter/代码块保护 |
| 2 | 创建原子动作 `LNT6-lint-list-spacing.md` | ✅ | 含规则表、脚本用法、流水线位置 |
| 3 | 在 BIOS.spec.md Phase 3-B 添加检查项 | ✅ | 加入 epub 来源 post-import 流水线 |

**Commits**:
- `ec7aeadf6706b31744118a0b0124884717ed0cbf`: scripts+atomic: 实施 RFC-aima-0002~0005 epub 导入后处理流水线

---

## ADM3 Review（2026-05-15）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
