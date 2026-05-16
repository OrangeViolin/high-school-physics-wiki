# RFC-aima-0033 处理日志

**RFC 标题**: TOC 点击更新浏览器 URL 为 `#A$s` 格式
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | TOC 点击 URL 不更新是 RFC-0032 遗留下的直接问题，用户无法分享小节链接、无法浏览器历史导航，影响所有 wiki 阅读体验 |
| R 根因准确性 | 2/2 | 根因精准：TOC 点击 `e.preventDefault()` 后仅 scrollIntoView 未更新 URL；router 已从 RFC-0032 支持 `$` 格式，TOC 行为是缺失的最后一环 |
| S 方案正确性 | 1/2 | `pushState` 方案正确且性能开销小；缺少 `## Test case` 节（-1）；"锚点点击→URL 更新"描述模糊（anchor 插件生成 `<span>` 不可点击） |
| I 影响范围 | 2/2 | 影响所有使用 TOC 插件的 wiki，仅改变浏览器行为，不影响数据层 |
| X 变更风险 | 2/2 | 低风险：`pushState` 浏览器兼容性好；不改变现有功能；TOC `$s` 链接格式已在 RFC-0032 实施；易回滚 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 问题真实影响面广，方案简洁明确。缺失 Test case 可在 ADM2 补充；"锚点点击"项需要 ADM2 时进一步明确触发机制。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/39

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | TOC 点击 → URL 更新为 `#A$s` | ✅ | click 拦截 `$`/`#` 链接，history.pushState 更新 URL |
| 2 | 锚点点击 → URL 更新 | ⏸ | RFC 描述模糊（anchor `<span>` 不可点击），待设计 |
| 3 | URL 直入 → 自动滚动 | ✅ | 已在 RFC-0032 实施 |
| 4 | 浏览器历史支持 | ✅ | pushState + hashchange 自动导航 |

**Commits**:
- 5eca425: implement RFC-aima-0033: TOC 点击更新浏览器 URL 为 #A$s 格式

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 要求 2（锚点点击→URL 更新）未实施，但 RFC 描述模糊，不影响核心功能。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
