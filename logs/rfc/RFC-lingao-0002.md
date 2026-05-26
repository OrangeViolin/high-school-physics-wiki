---
rfc: RFC-lingao-0002
title: plugins.config.js 404，引擎初始化时应建立空文件
source_wiki: lingao
created: 2026-05-26
---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 浏览器控制台持续报 404，可复现且干扰开发者体验 |
| R 根因准确性 | 2/2 | OPTIONAL_CONFIG_RE 不匹配 /local/plugins.config.js 路径 |
| S 方案正确性 | 2/2 | 简单正则放宽，完全覆盖需要路径 |
| I 影响范围   | 1/2 | 修复开发体验问题，不影响运行时功能 |
| X 变更风险   | 2/2 | 仅影响 404→空模块的转换逻辑，风险极低 |
| **总分**     | **9/10** | |

**决策**: accept
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/193

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | serve.js OPTIONAL_CONFIG_RE 放宽匹配 | ✅ | 正则改为 /^\/local\/(config\/[^/]+\.config\.js|plugins\.config\.js)$/ |

**Commits**:
- d03792c: implement RFC-lingao-0002: plugins.config.js 404 修复

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
