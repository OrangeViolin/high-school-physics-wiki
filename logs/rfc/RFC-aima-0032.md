# RFC-aima-0032 处理日志

**RFC 标题**: 页内锚点链接改用 `$` 符号 — 区分页链接与页内链接
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | TOC 链接 `#A#s` 双 `#` 冲突明确可复现；honglou 已反复验证此问题；影响所有 wiki 用户 |
| R 根因准确性 | 2/2 | 根因定位精准：`#` 同时承担页路由和页内锚点双重角色导致歧义，用不同符号分离职责是正确方向 |
| S 方案正确性 | 1/2 | 方案整体有效，`$` 选择合理（不与 Markdown 语法冲突）；缺少 `## Test case` 节（-1）；未说明如何定位并更新已有 `#pageId#anchorId` 内容 |
| I 影响范围 | 2/2 | 影响全部 wiki 的路由/渲染系统：router.js、chapter/index.js、anchor 插件、page-marker 插件；迁移影响所有 wiki 用户 |
| X 变更风险 | 1/2 | 双格式兼容期降低风险，但旧 URL 最终将失效；需逐一验证各插件 `$` 和 `#` 两种格式的兼容性；需跨 wiki 实例测试 |
| **总分** | **8/10** | |

**决策**: accept
**理由**: 问题真实且影响面广，根因分析精准，方案简洁可行。缺失 Test case 和已有内容迁移策略为次要不足，可在 ADM2 实施时补充。

**规范预检**: OK
**安全预检**: OK

**规范/安全注意事项**:
- ADM2 实施时需补充 Test case 验证
- 注意 page-marker 和 anchor 两个插件的 `$`/`#` 双格式兼容

**GitHub issue**: https://github.com/baojie/memex/issues/36

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | router.js 支持 `#PageId$anchor` 新格式 | ✅ | dollarSep 分支，正确提取 anchor |
| 2 | 向后兼容 `#PageId#anchor` 旧格式 | ✅ | hashSep 分支保留 |
| 3 | `#$anchor` 同页锚点路由 | ✅ | dollarSep===0 分支处理 |
| 4 | anchor / page-marker 插件文档更新 | ✅ | 注释更新为 `$` 格式，标注向后兼容 |
| 5 | Test case（ADM1 补充要求） | ✅ | router.test.js 新增 3 个测试 |
| 6 | vitest.config.js 路径修正 | ✅ | site/wiki → wiki/public |

**Commits**:
- 3693ba9: implement RFC-aima-0032: 页内锚点改用 $ 符号区分页链接与页内链接

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无偏差；ADM1 要求的 Test case 已在 ADM2 补充
**Issue 关闭**: 是
**RFC Status 更新**: implemented
