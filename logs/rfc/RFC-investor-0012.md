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

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | Phase 1：逗号续行（PRE6） | ✅ | 原有 is_linebreak_continuation CJK 规则已覆盖，ADM2 注明不重复实现 |
| 2 | Phase 1：年份跨段双空行（PRE6） | ✅ | 新增 is_year_cross_paragraph() 函数 |
| 3 | Phase 2：英文单词粘连检测（PRE9） | ✅ | detect_english_merge()，附误判风险说明 |
| 4 | Phase 2：不当连字符检测（PRE9） | ✅ | detect_improper_hyphen()，附人工确认说明 |
| 5 | Phase 2：表格行首引号→注释字母（PRE9） | ✅ | detect_table_quote_annotation() |
| 6 | Phase 2：表格标题缺空格（PRE9） | ✅ | detect_table_title_missing_space() |
| 7 | Phase 2：页码渗入 | ✅ | 归并至 COR10 原则7，PRE9 记录为"待 COR10 处理" |
| 8 | Phase 3：注释连续性检查（PRE9） | ✅ | check_annotation_continuity() |
| 9 | Phase 3：悬挂尾段检查（PRE9） | ✅ | check_orphan_fragment() |
| 10 | Phase 3：引号配对检查（PRE9） | ✅ | check_unmatched_quotes() |

**Commits**:
- `8e79f85d2ec8a90cc11fe6fce09d8b27857108ed`: implement RFC-investor-0012: PRE6 年份跨段检测 + PRE9 OCR字符/结构性QA规则

---

## ADM3 Review（2026-05-21）

**结论**: faithful
**差异说明**: 逗号续行已在原有代码覆盖，ADM2 保留说明注释而非重复实现，属于等价处理。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
