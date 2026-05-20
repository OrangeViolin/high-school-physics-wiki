# RFC-investor-0007: 新建 COR10 基因——中文 OCR 错字修复（含通用检测原则、运行日志与 RFC 回馈机制）

- **来源 wiki**: investor
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/102

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | memex 缺少 COR10 基因是实际问题；invest518 完成三轮全文扫描（4431 行），需求具体、可复现，影响面广（所有扫描版 PDF 项目） |
| R 根因准确性 | 2/2 | 根因精准：PRE9 处理符号级错误，COR10 空缺导致语义级字形错误无标准化流程，无法跨项目复用 |
| S 方案正确性 | 2/2 | 方案完整：6 条检测原则已在实践中验证，日志强制要求、RFC 回馈机制设计合理，PRE9/COR10 分工清晰不重叠 |
| I 影响范围   | 2/2 | 新建基因文件，影响所有使用扫描版 PDF 的 wiki 项目，形成进化闭环（实例→日志→RFC→基因） |
| X 变更风险   | 2/2 | 低风险：纯新建文件，不修改现有基因，不影响其他工作流，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: RFC 问题真实、根因精准、方案完整且风险极低。有实际实践基础（三轮完整运行），直接 accept。
**规范预检**: OK — 路径符合 skills/gene/ 约定，命名遵循 COR 系列规范，与现有基因不重叠。
**安全预检**: OK — 无配置文件、无密钥处理、不引入执行权限。
**GitHub issue**: https://github.com/baojie/memex/issues/102

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 `skills/gene/COR10-ocr-character-repair.md`，含 6 条检测原则、强制运行日志格式、RFC 回馈机制 | ✅ | 按 RFC Proposed change 完整实施 |

**Commits**:
- `bf29861d46d343d95df300df25a8ba3163be12ae`: implement RFC-investor-0007: 新建 COR10 基因——中文 OCR 错字修复

---

## ADM3 Review（2026-05-20）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
