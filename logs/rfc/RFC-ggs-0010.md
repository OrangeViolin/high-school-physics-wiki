# RFC-ggs-0010 处理日志

**RFC 标题**: RFC-ggs-0010: pn-citation 插件图片 PN 标签左侧边距对齐
**Source wiki**: ggs
**创建日期**: 2026-05-24

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | CSS 特异性冲突导致图片 PN 偏右 40px，已验证 |
| R 根因准确性 | 2/2 | 特异性冲突 + 浏览器默认 figure margin |
| S 方案正确性 | 2/2 | 简洁有效，scope 安全，已验证 |
| I 影响范围 | 1/2 | 仅 pn-citation 插件 chapter 页面 |
| X 变更风险 | 2/2 | CSS-only，scoped，已验证 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 问题真实明确、方案已验证、风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/142

---

## ADM2 实施（2026-05-24）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 移除 `display: block` | ✅ | 保留 `margin-bottom: .3em` |
| 2 | chapter 页面 figure margin 归零 | ✅ | `article[data-type="chapter"] .wiki-figure { margin: 0 }` |
| 3 | chapter 页面图片/表格 PN 浮动规则 | ✅ | float/margin-left/width/text-align/clear 与段落 PN 一致 |

**规范检查**: OK
**安全检查**: OK — CSS-only，无安全隐患

---

## ADM3 Review（2026-05-24）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
