# RFC-aima-0008 处理日志

**RFC 标题**: Generalize PN spec/skill docs — remove ai-history residuals + fix PRE7 format bug
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | PRE7 代码产出 `段落（NNN-PPP）`，data-pn.md §1 要求 `[NNN-PPP]段落`；§§8-13 等 ai-history 专属内容在四文件中逐一可见 |
| R 根因准确性 | 2/2 | 文档在 ai-history 建库时写成，移入共享 memex 目录前未泛化 |
| S 方案正确性 | 2/2 | PRE7 修复 `f'[{pn_str}]' + para` 与 data-pn.md 一致；泛化方案落脚点明确 |
| I 影响范围   | 2/2 | PRE7 格式 bug 影响所有尚未开始 PN 赋号的 wiki（含 AIMA Phase 4-E） |
| X 变更风险   | 2/2 | 纯文档变更；PRE7 verify regex 需同步修正但在同一文件内 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: PRE7 格式 bug 阻断所有 wiki 的 PN 赋号流程，修复紧迫；其余泛化是长期维护需求。
**GitHub issue**: https://github.com/baojie/memex/issues/8

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | PRE7 格式 bug 修复（段首 `[NNN-PPP]`） | ✅ | verify regex 同步修正 |
| 2 | PRE7/PRE6/PRE9 泛化 sources/路径/WU | ✅ | `sources: []`，路径参数化 |
| 3 | PRE6 CJK 规则分离，`chapter_slug` 参数化 | ✅ | `lang` 参数，6处 `chapter_slug` |
| 4 | PRE9 移除 ai-history disclaimer，添加适配说明 | ✅ | |
| 5 | data-pn.md 泛化标题/路径/§6，移除 §§8-13 | ✅ | 488→255 行 |
| 6 | 创建 ai-history/ref/pn-chapter-logs.md | ✅ | §§8-13 内容迁移 |

**Commits**:
- memex `9359007a0ef4ef9d9303e8f075f22a95f03ced8c`: 主实施
- ai-history `a4c66c60`: pn-chapter-logs.md

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 无——6 项全部按 RFC Proposed change 实施
**Issue 关闭**: 是
**RFC Status 更新**: implemented

