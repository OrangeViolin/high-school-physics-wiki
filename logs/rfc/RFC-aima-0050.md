# RFC-aima-0050 处理日志

**RFC ID**: RFC-aima-0050
**标题**: Fix: non-chapter pages use [NNN-PPP] anchor format instead of (NNN-PPP) citation format
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/68

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `concept-schema.md` 中 `[NNN-PPP]` 直接可验证；`pn_format_lint.py:60` 注释明确"排除章节页的 [NNN-PPP] 方括号"，说明现有 lint 刻意跳过此模式 |
| R 根因准确性 | 2/2 | 三个根因均有代码依据：①模板 `[NNN-PPP]` 占位符、②RCH1/RCH2 无引注格式规范（两文件均无 blockquote/PN 格式说明）、③lint 缺失 Pattern K |
| S 方案正确性 | 1/2 | 模板修复和 RCH1/RCH2 补充规范方向正确；Pattern K 设计合理但需注意：①正则须用 `(?<!\[)\[\d{3}-\d{3}\](?!\])` 排除 `[[wiki-links]]`；②auto-fix 应产出 `(NNN-PPP)`（半角），再由 Pattern E 为 zh wiki 转全角，WIKI_LANG 感知不在 K 自身；③aima 目前无本地 pn_format_lint.py，需确认部署路径 |
| I 影响范围   | 1/2 | 模板/RCH 只影响未来页面；Pattern K 可扫存量但 RFC 未包含 turing-test 等现有错误页面的修复步骤 |
| X 变更风险   | 1/2 | Pattern K regex 若未加 lookahead/lookbehind 会误匹配 `[[page-name]]` 中含 `[NNN-PPP]` 的链接；RCH1/RCH2 改动为纯说明文字，低风险 |
| **总分**     | **7/10** | |

**决策**: accept
**理由**: 三个根因均准确，修复方向正确。Pattern K 实施细节需补充 lookahead/lookbehind 防护，auto-fix 应产出半角让 Pattern E 接力处理 zh wiki；RCH1/RCH2 需引用 CONSTITUTION PN 规范（而非 wiki 特定格式示例）确保多语言兼容。整体可接受。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/68
