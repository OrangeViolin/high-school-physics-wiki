# RFC-ggs-0004: 语料终稿格式质检流程作为 memex 共享基因

- **RFC ID**: RFC-ggs-0004
- **来源 wiki**: ggs
- **创建日期**: 2026-05-23
- **GitHub issue**: https://github.com/baojie/memex/issues/130

---

## ADM1 评审（2026-05-23）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 有完整的 9 维检查流程在 ggs 验证通过，复用价值明确 |
| R 根因准确性 | 2/2 | 因无现成共享基因而建 local，实践后证明通用 |
| S 方案正确性 | 2/2 | 方案 A（提取共享基因 + ggs 精简为 stub）是标准升格路径 |
| I 影响范围   | 2/2 | 新共享基因供所有 sub-wiki 使用，覆盖所有 epub/PDF 语料项目 |
| X 变更风险   | 2/2 | 新增基因，不修改现有文件，零破坏风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 流程已在生产验证，通用性强，升格为共享基因是标准路径，风险为零。
**规范预检**: OK（编号 PRE21，位置 skills/gene/）
**安全预检**: OK（只读扫描，不修改文件）
**GitHub issue**: https://github.com/baojie/memex/issues/130

---

## ADM2 实施（2026-05-23）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建共享基因 PRE21 | ✅ | `skills/gene/PRE21-corpus-final-format-qa.md` |
| 2 | ggs LOCAL-ggs01 精简为 stub | ✅ | 指向 PRE21，保留 ggs 路径配置说明 |

**Commits**:
- `9c2f616`: implement RFC-ggs-0004（memex）
- `1820b8e`: rfc(ggs-0004): LOCAL-ggs01 精简为 stub（ggs）

---

## ADM3 Review（2026-05-23）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
