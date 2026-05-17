# RFC-aima-0054 日志

**RFC ID**: RFC-aima-0054
**标题**: New gene: norm-check — validate a document against its normative hierarchy
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/72

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | aima 实践中已多次因规范层级检查不足出现问题（PN格式、wikilink形式、LAW.md节编号等），问题真实具体 |
| R 根因准确性 | 2/2 | 现有 CHK1/CHK2 只针对特定页面类型，缺乏跨层级通用规范合规检查工具，根因准确 |
| S 方案正确性 | 1/2 | 6项检查内容设计合理；但 RFC 建议基因名 `CHK1-norm-check`，CHK1 已被 `CHK1-person-page-checklist.md` 占用，编号冲突 |
| I 影响范围   | 2/2 | 覆盖所有使用多层规范的 wiki；无破坏性变更（新增基因不影响现有流程） |
| X 变更风险   | 2/2 | 仅新增一个基因 markdown 文件，不修改任何脚本，风险极低 |
| **总分**     | **9/10** | |

**决策**: accept
**调整方向**: ADM2 实施时使用 `CHK5-norm-check.md`（CHK1-CHK4 已存在）。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/72

---

## ADM2 实施（2026-05-18）

实施清单：

| 项 | 内容 | 状态 |
|----|------|------|
| 新增基因 | `skills/gene/CHK5-norm-check.md`（RFC 原 CHK1，编号调整） | ✓ |
| 检查项 N1 | PN 引注格式（章节页/实体页区分，括号合并禁止，裸PN禁止） | ✓ |
| 检查项 N2 | Wikilink 形式（slug 检测、标题行禁止） | ✓ |
| 检查项 N3 | Frontmatter 完整性（必填字段、id/文件名一致） | ✓ |
| 检查项 N4 | Label 唯一性（对照 pages.json） | ✓ |
| 检查项 N5 | 节标题无 wikilink | ✓ |
| 检查项 N6 | YAML 特殊字符（含冒号/引号需单引号包裹） | ✓ |

---

## ADM3 Review（2026-05-18）

**Commit**: def9050

| 项 | RFC 要求 | 实际落地 | 结论 |
|----|----------|----------|------|
| 新增基因文件 | `CHK1-norm-check.md`（调整为 CHK5） | `CHK5-norm-check.md` 已创建 | ✓ |
| N1-N6 全部检查项 | 含检测脚本和输出格式 | 完整实现 | ✓ |
| 与现有工具关系说明 | enrich/butler/CHK1-2 对比 | 已说明 | ✓ |
| 集成建议 | add_page/edit_page 后置非阻断调用 | 已说明 | ✓ |

**结论**: faithful
**RFC 状态**: implemented
