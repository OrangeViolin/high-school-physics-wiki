# RFC-aima-0072 日志

**RFC ID**: RFC-aima-0072
**标题**: semantic-block PH_PARA_RE 跨段落吞内容 bug
**来源 Wiki**: aima
**创建日期**: 2026-05-20
**GitHub Issue**: https://github.com/baojie/memex/issues/92

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 已在 Node.js 脚本中明确复现，有具体 PN 范围（017-002～017-033 等） |
| R 根因准确性 | 2/2 | 根因定位精准：`[\s\S]*?` 跨行惰性匹配可越过 `</p>` 边界，触发链描述完整 |
| S 方案正确性 | 2/2 | 选项 A 简洁有效，占位符段落本就独占一段，改用 `<p[^>]*>\s*...\s*<\/p>` 语义正确 |
| I 影响范围   | 2/2 | 影响所有部署 semantic-block 插件的 wiki（aima/tongjian/honglou 等） |
| X 变更风险   | 2/2 | 仅改一行正则，更严格限制，易回滚，不影响正常功能 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 问题明确可复现、根因分析完整、修复方案最小化且正确，无安全或规范问题。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/92

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 修改 `wiki/public/plugins/semantic-block/index.js` PH_PARA_RE 正则 | ✅ | 选项 A：`<p[^>]*>\s*...\s*<\/p>` |

**Commits**:
- `f06ce72e1dd92f850f0a415e47ee35a38f53e7a5`: fix(semantic-block): 修复 PH_PARA_RE 跨段落吞内容 bug

---

## ADM3 Review（2026-05-20）

**结论**: faithful ✅
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
