# RFC-investor-0011: PRE6 改进——表格边界截断检测与二段式修复

- **来源 wiki**: investor
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/106

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor Round 2 跳过约30处前表段截断，Round 3 人工验证全部为真截断（42处/84次替换）；二段式问题有数据（29处修复后残余13处悬挂连接词） |
| R 根因准确性 | 2/2 | 表格边界整体排除规则过粗，末字符可区分正常引导与截断；脚本只识别后表段片段，无法感知前表段残留悬挂连接词 |
| S 方案正确性 | 2/2 | is_table_boundary_truncation() 逻辑清晰；迭代最大3次防死循环；doc.json 置信度提升标为可选；报告分层减少人工负担 |
| I 影响范围   | 2/2 | PRE6 为通用基因，影响所有 PDF 来源 wiki；表格密集类（财经/学术）效果显著 |
| X 变更风险   | 2/2 | 新函数纯追加；迭代清理仅在检测到截断时触发；非表格边界情况执行路径不变 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 有充分实践数据，方案可操作，纯追加风险极低，直接 accept。
**规范预检**: OK — 修改 skills/gene/PRE6-corpus-linebreak-repair.md（RFC target 路径有笔误，实际路径已确认）。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/106

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | is_table_boundary_truncation() 有条件检测 | ✅ | 末字符判断逻辑完整，HIGH/MED/LOW 分类 |
| 2 | 迭代清理循环（最多3轮） | ✅ | shift_fragment() 调用，条件满足即终止 |
| 3 | 可选 doc.json 页码置信度增强 | ✅ | 标注为可选，说明页码差判断逻辑 |
| 4 | 报告分层输出格式 | ✅ | HIGH/MED/LOW 三层展示 |

**Commits**:
- `a0fbd671634ff285bdaf53fe1be493562c4a1f03`: implement RFC-investor-0011: PRE6 表格边界截断检测与二段式修复

---

## ADM3 Review（2026-05-20）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
