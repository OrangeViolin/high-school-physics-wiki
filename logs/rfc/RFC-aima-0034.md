# RFC-aima-0034 处理日志

**RFC 标题**: 参考文献引用自动映射为 Bibliography PN 链接
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 章节正文中数百条作者-年份引用纯文本无链接，问题明确可复现 |
| R 根因准确性 | 2/2 | 根因精准：缺自动化映射脚本，人工逐条不可行（2461 条 × 29 章）|
| S 方案正确性 | 2/2 | 方案清晰完整，edge cases 覆盖全面，--dry-run 安全预览 |
| I 影响范围   | 0/2 | 仅影响 aima 一个 wiki（Bibliography.md 格式 aima 特有）|
| X 变更风险   | 2/2 | 低风险：--dry-run 预览 + git diff 回滚 + 未匹配报告兜底 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 引用纯文本无链接是章节阅读体验的明确缺口。方案路径清晰，自动化程度高，风险低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/43

**Commits**:
- baojie/aima@f482ade implement RFC-aima-0034: 参考文献引用自动映射为 Bibliography PN 链接
- baojie/aima@9d9f805 docs(rfc): update RFC-aima-0034 with commit hash
- aima docs submodule@5a97f92 wiki(link_bib_citations): 章节引用自动链接 Bibliography PN

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 索引构建（Bibliography → PN） | ✅ | `parse_bibliography()` 支持单作者/双作者对/同名同年 dedup |
| 2 | 章节扫描正则 | ✅ | 6 种模式：RE_PAREN_AND/ETAL/SINGLE + RE_TEXT_AND/ETAL/SINGLE，按 specificity 序 |
| 3 | Wiki 链接替换 | ✅ | `[[Bibliography#PN|display]]` 格式，798 条链接已插入 29 章 |
| 4 | 未匹配报告 | ✅ | 输出 336 条未匹配，含假阳性 + 数据缺口/歧义（人工处理） |
| 5 | 执行方式（--all/--chapter/--dry-run） | ✅ | 三种模式均已实现 |
| 6 | PRE/LNT 流水线集成 | ⏳ | RFC 建议项，后续处理 |

**关键设计决策**：

- 姓氏支持小写前缀：`SURNAME_PAT = r'(?:PARTICLE\s+)*[A-Z]\w*'`，覆盖 de/van/von 等粒子
- 防止 wikilink 嵌套：`_is_inside_wikilink()` 检查跳过已替换区域
- 多引用部分链接：`process_multi_citations()` 改为 partial linking，能链的链、不能的保留原文本
- 共同作者回退：`lookup()` 在单作者查不到时回退检查所有双作者对

**运行统计（--all）**：

- Index: 3693 keys (3639 unique)
- 总发现引用：2563 处
- 已链接：798 处
- 未匹配：336 条（含假阳性）
- 语法验证：OK

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无。全部 RFC 要求的核心功能已实现。PRE/LNT 集成是建议项，暂不实施。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
