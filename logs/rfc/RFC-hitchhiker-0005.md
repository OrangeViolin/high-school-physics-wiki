# RFC-hitchhiker-0005 处理日志

**RFC 标题**: index.html.template 适配本地调试与在线部署双模式
**Source wiki**: hitchhiker
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | CDN fallback 写死为不存在的 `core.js`，已导致 hitchhiker wiki 线上站点 JS 加载失败页面空白 |
| R 根因准确性 | 2/2 | 精准定位：模板自引入后未随实际 `index.html` 同步演化 |
| S 方案正确性 | 2/2 | 将模板同步为实际 `index.html` 的已知良好实现，方案已在线上验证 |
| I 影响范围   | 2/2 | 影响所有使用 `index.html.template` 的子 wiki |
| X 变更风险   | 2/2 | 低风险，代码从已运行实现移植，本地 dev 不受影响，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实且已有受害者，根因分析准确，方案是将模板同步为已验证的实现代码，风险低
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/213

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | CSS `<link>` onerror -> dist-version.json 版本化加载 | ✅ | 与实际 index.html 一致 |
| 2 | JS `<script>` src js/core.js -> js/memex.min.js | ✅ | 修复核心 bug |
| 3 | JS onerror -> dist-version.json 版本化加载 | ✅ | 与实际 index.html 一致 |
| 4 | 配套注释更新 | ✅ | 删除过时约束注释 |

**Commits**:
- `e9405a5`: implement RFC-hitchhiker-0005

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
