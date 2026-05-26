---
id: RFC-shengjing-0003
title: router.js pendingPN 正则不识别 VOL 前缀 PN 格式
source_wiki: shengjing
created: 2026-05-26
---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | router.js 第 43 行 pendingPN 正则增加 VOL 前缀支持 | ⚠️ 已存在 | PN 统一化 commit `474c2c4` 已将 regex 改为 `/^[A-Z0-9]{3}-\d{3,4}(?:-\d{3,4})?$/`，完全覆盖 RFC 需求。RFC 提案采用 `[A-Z][A-Z0-9]{0,3}`（1-4 位），实际实现采用 `[A-Z0-9]{3}`（恰好 3 位），更精确 |

**Commits**:
- `474c2c4`: feat(pn): PN 格式规范明确化——段数/位数/字符约束/括号语种

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: RFC 采用 `[A-Z][A-Z0-9]{0,3}`（1-4 位），实际实现 `[A-Z0-9]{3}`（恰好 3 位）——与 PN 三条规则一致，方向忠实
**Issue 关闭**: 是
**RFC Status 更新**: implemented

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现。用户在 Bible Wiki 点击任意 PN 引用链接均触发 404，pn-citation 生成的 `?pn=JHN-001-017` 格式被 router.js 拒绝，整个 hash 被当 pageId 返回 404。影响面广 |
| R 根因准确性 | 2/2 | 精确定位到 router.js 第 43 行 pendingPN 正则未随 pn-citation 插件同步扩展，两者对 PN 格式的定义不一致 |
| S 方案正确性 | 1/2 | 方向正确，但 RFC 提案的 `[A-Z][A-Z0-9]{0,3}` 允许第一段 1-4 位。后续 PN 统一化确立了"第一段恰好 3 位"的规则，实际实现采用了更精确的 `[A-Z0-9]{3}` |
| I 影响范围 | 1/2 | 直接影响 shengjing wiki，间接影响其他使用 VOL 前缀的 wiki |
| X 变更风险 | 2/2 | 低风险。单行正则修改，不影响其他路由逻辑，易于验证和回滚 |
| **总分** | **8/10** | |

**决策**: accept
**理由**: 问题真实可复现，根因定位精准，方案方向正确。实际修复已在 PN 格式统一化工作中已完成（router.js 第 43 行现使用 `/^[A-Z0-9]{3}-\d{3,4}(?:-\d{3,4})?$/`，兼容所有 VOL 前缀 PN）。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/195
