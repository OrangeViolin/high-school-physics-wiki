# RFC-aima-0003 处理日志

**RFC 标题**: Add `normalize_pandoc_spans` as standard post-import atomic action
**Source wiki**: aima
**创建日期**: 2026-05-15

---

## ADM1 评审（2026-05-15）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 7,565 处 `{.class}` span 渲染为原始文本，有分类统计 |
| R 根因准确性 | 2/2 | Pandoc extended MD 与 CommonMark 不兼容，系统性问题 |
| S 方案正确性 | 2/2 | 完整转换表，平衡括号扫描处理嵌套，`{.fig-num}` 专门留给后续步骤 |
| I 影响范围   | 2/2 | 影响所有 epub 来源 wiki |
| X 变更风险   | 2/2 | 幂等，不影响非 Pandoc span 内容 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 规模大（7k+），转换规则完整，设计考虑了嵌套和与 RFC-0004 的分工。
**GitHub issue**: https://github.com/baojie/memex/issues/3

---

## ADM2 实施（2026-05-15）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 `wiki/scripts/normalize_pandoc_spans.py` | ✅ | 平衡括号扫描，递归规范化，跳过 `{.fig-num}` |
| 2 | 创建原子动作 `PRE12-normalize-pandoc-spans.md` | ✅ | 转换表、算法特性、流水线位置 |
| 3 | 在 BIOS.spec.md Phase 3-B 添加检查项 | ✅ | 作为 epub 流水线第一步 |

**Commits**:
- `ec7aeadf6706b31744118a0b0124884717ed0cbf`: scripts+atomic: 实施 RFC-aima-0002~0005 epub 导入后处理流水线

---

## ADM3 Review（2026-05-15）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
