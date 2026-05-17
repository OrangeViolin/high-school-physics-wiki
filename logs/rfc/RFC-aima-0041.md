# RFC-aima-0041 处理日志

**RFC 标题**: 修复 search.html — HTML 转义漏洞 + 章节标签国际化
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | L125 未转义直接拼 innerHTML，L130-132 chapLabel 不处理负数，代码验证均真实 |
| R 根因准确性 | 2/2 | 精确定位代码行，因果清晰 |
| S 方案正确性 | 1/2 | Bug1/2 修复技术正确，但缺 `## Test case` 节（扣 1 分）；item 3 范围偏宽 |
| I 影响范围   | 2/2 | Bug 1 影响所有 FTS 文本含 HTML 特殊字符的 wiki |
| X 变更风险   | 1/2 | Bug1/2 修复低风险；item 3（新配置文件 i18n）范围过宽，引入新依赖 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**理由**: Bug 1（HTML 转义）是安全性/正确性 bug，必须修复；Bug 2 负数序号处理合理。item 3 完整 i18n 配置机制范围偏宽，简化为从页面现有 `<html lang>` 属性读取语言，不引入新配置文件依赖。
**GitHub issue**: https://github.com/baojie/memex/issues/55

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `snippet()` 先 esc 再高亮，移除捕获组 | ✅ | 完整落地 |
| 2 | `chapLabel()` 处理 n<0 + lang 切换 | ✅ | 完整落地，增加 n=0 处理 |
| 3 (modified) | lang 从 `<html lang>` 读取，非新配置文件 | ✅ | 按 accept-modified 简化 |

**Commits**:
- `568a796`: fix(search): 修复 search.html — HTML 转义漏洞 + 章节标签国际化（RFC-aima-0041）

---

## ADM3 Review（2026-05-17）

**结论**: faithful（对 accept-modified 范围）
**差异说明**: item 3 按决策简化为 `<html lang>` 读取，未引入新配置文件；符合 accept-modified 范围
**Issue 关闭**: 是
**RFC Status 更新**: implemented
