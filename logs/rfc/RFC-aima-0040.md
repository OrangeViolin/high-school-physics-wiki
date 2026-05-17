# RFC-aima-0040 处理日志

**RFC 标题**: 修复 build_fts_index.py — 支持分桶目录 + 文本清理
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 四处 bug 均在 build_fts_index.py 中代码验证（L87, L111-112, L150, L191） |
| R 根因准确性 | 2/2 | 每处 bug 均给出了准确的代码定位和因果分析 |
| S 方案正确性 | 1/2 | 技术方案正确可行，但缺少 `## Test case` 节（按规范扣 1 分） |
| I 影响范围   | 2/2 | 明确指出影响所有启用分桶目录结构的 wiki，不只是 aima |
| X 变更风险   | 2/2 | 改动仅限 build_fts_index.py 单一脚本，向后兼容，风险可控 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 四处 bug 均真实且有代码验证，修复方案技术正确，影响范围清晰，变更风险低。缺 Test case 节但不影响接受决策，建议后续 RFC 补充。
**GitHub issue**: https://github.com/baojie/memex/issues/54

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `os.listdir` → `pages_dir.rglob("*.md")` | ✅ | L170，移除 `.endswith(".md")` 判断和 `fpath` 拼接 |
| 2 | PN 正则扩展支持 P0x/四位编号 | ✅ | L91，`r'^\[((?:P\d{2}|\d{3,4})-\d{3,4})\]\s*(.*)'` |
| 3 | 新增 `pn_prefix_to_seq()`，`parse_chapter` 兜底 | ✅ | L110-131 |
| 4 | `strip_wikilinks()` → `clean_text()` | ✅ | L55-62 新增，L207 调用 |

**Commits**:
- `2260e6e`: fix(fts): 修复 build_fts_index.py — 分桶目录支持 + 文本清理（RFC-aima-0040）

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无遗漏，四项修改均完整落地；顺带移除了不再使用的 `import os`
**Issue 关闭**: 是
**RFC Status 更新**: implemented
