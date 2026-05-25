# RFC-buffett-0009 处理日志

**RFC 标题**: pn-label 右对齐间距调整适配 VVV-NNN-PPP 格式
**Source wiki**: buffett
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三段式 13 位 PN 标签距正文仅 0.6em，视觉过挤 |
| R 根因准确性 | 2/2 | margin-left + width = -0.6em 右边界，长标签超出容器 |
| S 方案正确性 | 2/2 | 右边界推到 -1.2em（-8.5em + 7.3em），blockquote 同步 |
| I 影响范围 | 2/2 | 单文件两处 CSS 值变更 |
| X 变更风险 | 2/2 | 纯 CSS 间距调整，零功能影响 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 纯 CSS 零风险间距调整。

**GitHub issue**: https://github.com/baojie/memex/issues/182

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `.pn-label` margin-left: -6.8em → -8.5em | ✅ | chapter + figure/table 两处 |
| 2 | `.pn-label` width: 6.2em → 7.3em | ✅ | chapter + figure/table 两处 |
| 3 | `blockquote .pn-label` calc 同步 | ✅ | calc(-8.5em - (1em / 0.72) - 3px) |

**变更文件**：
- `wiki/public/plugins/pn-citation/index.js`：CSS 间距值调整

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
