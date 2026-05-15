# RFC-aima-0004 处理日志

**RFC 标题**: Add `normalize_fig_blocks` as standard post-import atomic action
**Source wiki**: aima
**创建日期**: 2026-05-15

---

## ADM1 评审（2026-05-15）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 97 处图注渲染为无样式段落，图号无结构化元数据 |
| R 根因准确性 | 2/2 | `{.fig-num}` 需多行块重组，不能并入 PRE12，设计分工正确 |
| S 方案正确性 | 2/2 | `:::image fig= caption=` 语义块设计完整，向后扩展性好 |
| I 影响范围   | 2/2 | 影响所有 epub 来源 wiki |
| X 变更风险   | 2/2 | 幂等，已处理页面再跑产生 0 修改 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 图号元数据结构化是 PN 引用体系的前提，方案设计完整且独立可测。
**GitHub issue**: https://github.com/baojie/memex/issues/4

---

## ADM2 实施（2026-05-15）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 `wiki/scripts/normalize_fig_blocks.py` | ✅ | 逆向扫描，backward 处理避免行号偏移 |
| 2 | 创建原子动作 `PRE13-normalize-fig-blocks.md` | ✅ | 含算法、语义块元数据说明、流水线位置 |
| 3 | 在 BIOS.spec.md Phase 3-B 添加检查项 | ✅ | 在 PRE12 后、PRE14 前 |

**Commits**:
- `ec7aeadf6706b31744118a0b0124884717ed0cbf`: scripts+atomic: 实施 RFC-aima-0002~0005 epub 导入后处理流水线

---

## ADM3 Review（2026-05-15）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
