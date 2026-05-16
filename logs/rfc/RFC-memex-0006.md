# RFC-memex-0006 处理日志

**RFC 标题**: 统一所有插件生成链接为 `#page$anchor` 格式
**Source wiki**: memex
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | RFC-0032/0033 后格式不统一，新用户困惑，旧格式无法淘汰，问题确实存在 |
| R 根因准确性 | 2/2 | 根因精准：缺乏集中规范和执行机制，各插件各自为政 |
| S 方案正确性 | 2/2 | 方案完整：格式表清晰 + 分步实施 + 批量脚本含 dry-run + 兼容期；包含 Test case |
| I 影响范围 | 2/2 | 影响所有插件和所有 wiki 内容，但改动增量、有安全网 |
| X 变更风险 | 2/2 | 低风险：router 向后兼容 + dry-run + 分步迁移 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 方案成熟完整，风险可控。统一格式是 RFC-0032/0033 的自然延伸，批量脚本的安全机制充分。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/40

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | anchor 注释更新 | ✅ | 已在 RFC-0032 完成 |
| 2 | page-marker 注释更新 | ✅ | 已在 RFC-0032 完成 |
| 3 | toc $s 格式 | ✅ | 已在 RFC-0032 完成 |
| 4 | seealso/backlinks/autolink 审计 | ✅ | 三类均只生成纯页链接，无需改动 |
| 5 | 批量替换脚本 | ✅ | wiki/scripts/migrate_dollar_links.py, dry-run/apply |

**Commits**:
- 7d83681: implement RFC-memex-0006 (migrate_dollar_links.py + 插件审计)

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
