# RFC-aima-0051 处理日志

**RFC ID**: RFC-aima-0051
**标题**: Fix: pn-citation plugin only supports full-width parentheses, breaks non-CJK wikis
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/69

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `pn-citation/index.js:21` 的 `RE_CITATION_PLAIN` 只含全角 `（）`；`buildCitationLink:59` 硬编码输出 `（...）`；aima wiki 半角 `(NNN-PPP)` 完全不渲染，可复现 |
| R 根因准确性 | 2/2 | 两处精确定位：①输入正则不含半角；②输出函数硬编码全角。根因完整 |
| S 方案正确性 | 2/2 | 新正则捕获括号类型为 group 1/4，回调透传 openBracket→buildCitationLink；实施时需确认 closeBracket 对称性校验（混用 `（001-007)` 极罕见，可在 replace 回调中 guard）；`RE_CITATION_WIKILINK` 同理应更新，英文 wiki 基本不用 wikilink 形式故可选 |
| I 影响范围   | 2/2 | 仅 `wiki/public/plugins/pn-citation/index.js` 单文件；全角 wiki 完全向后兼容；所有非 CJK wiki 受益 |
| X 变更风险   | 2/2 | 正则改动为纯扩展（全角路径不变）；输出函数加一个参数（带默认值向后兼容）；无数据文件变更 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 纯 bug fix，方案最小化，风险极低，影响明确。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/69

---

## ADM2 实施（2026-05-18）

**文件**: `wiki/public/plugins/pn-citation/index.js`

**实施清单**：

| # | RFC 要求 | 状态 |
|---|---------|------|
| 1 | RE_CITATION_PLAIN 支持全角+半角，捕获括号 | ✅ |
| 2 | buildCitationLink 加 openBracket 参数（默认 '（'） | ✅ |
| 3 | BRACKET_PAIRS 映射，对称性校验 | ✅ |
| 4 | RE_CITATION_WIKILINK 同步更新 | ✅ |

**Commits**:
- `44b866c`: implement RFC-aima-0051 (memex: pn-citation plugin)
- `9792446`: docs(rfc): RFC-aima-0051 status → implemented (aima)

---

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: 额外增加 BRACKET_PAIRS 对称性校验（ADM1 建议项），无实质偏差
**Issue 关闭**: 是
**RFC Status 更新**: implemented
