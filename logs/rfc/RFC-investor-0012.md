# RFC-investor-0012: pre6 gene OCR与分段修复的系统性改进建议

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/107

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | Round 7 约130处修复，8类问题均有量化数据（逗号11处、年份7处、注释连续性6处、英文粘连31处、表格标题53处等） |
| R 根因准确性 | 2/2 | PRE6 保守设计漏掉逗号续行和双空行年份；PRE9 QA 缺结构性检查；各问题根因均已精确定位 |
| S 方案正确性 | 2/2 | 三阶段分离合理；页码渗入已被 COR10 原则7覆盖，ADM2 实施时归并；代码示例完整 |
| I 影响范围   | 2/2 | PRE6/PRE9 为通用基因，影响所有 PDF 来源 wiki，表格密集类效益显著 |
| X 变更风险   | 1/2 | Phase 1 低风险；Phase 2 英文粘连正则存在误判风险，需注明"建议按项目验证"；Phase 3 仅 QA 告警极低风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 数据充分，三阶段分离风险可控；ADM2 对中高风险规则加注验证说明，页码渗入归并至 COR10 原则7引用。
**规范预检**: OK — Target TBD 已确认为 PRE6-corpus-linebreak-repair.md 和 PRE9-corpus-ocr-qa.md。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/107
