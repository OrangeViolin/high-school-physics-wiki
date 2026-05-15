# RFC-aima-0005 处理日志

**RFC 标题**: Add `normalize_table_blocks` as standard post-import atomic action
**Source wiki**: aima
**创建日期**: 2026-05-15

---

## ADM1 评审（2026-05-15）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | grid table 在 markdown-it 中渲染为乱码，有明确 incident（Chapter-21） |
| R 根因准确性 | 2/2 | Pandoc 对复杂 epub 表格输出 grid format，与 markdown-it 不兼容 |
| S 方案正确性 | 2/2 | grid→pipe 转换 + `:::table` 包装，统一处理两种格式，caption 检测 |
| I 影响范围   | 2/2 | 影响所有含表格的 epub 来源 wiki |
| X 变更风险   | 1/2 | spanning cell 复杂表格使用启发式合并，需人工复查（脚本有警告） |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 9分，方案核心正确，spanning cell 风险已在 RFC 中明确标注并要求人工确认。
**GitHub issue**: https://github.com/baojie/memex/issues/5

---

## ADM2 实施（2026-05-15）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 `wiki/scripts/normalize_table_blocks.py` | ✅ | grid→pipe 转换，`:::table` 包装，caption 模式匹配 |
| 2 | 创建原子动作 `PRE14-normalize-table-blocks.md` | ✅ | 含算法、注意事项（spanning cell）、流水线位置 |
| 3 | 在 BIOS.spec.md Phase 3-B 添加检查项 | ✅ | 在 PRE13 后、LNT6 前 |

**Commits**:
- `ec7aeadf6706b31744118a0b0124884717ed0cbf`: scripts+atomic: 实施 RFC-aima-0002~0005 epub 导入后处理流水线

---

## ADM3 Review（2026-05-15）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
