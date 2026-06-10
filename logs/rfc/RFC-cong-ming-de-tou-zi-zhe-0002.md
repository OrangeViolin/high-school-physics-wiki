# RFC-cong-ming-de-tou-zi-zhe-0002: Wiki 本地 IP 检测应改为服务端注入标记

- **来源 wiki**: cong-ming-de-tou-zi-zhe（聪明的投资者）
- **RFC 文件**: ref/rfc/rfc-cong-ming-de-tou-zi-zhe-0002-serve-inject-local-flag.md
- **GitHub issue**: https://github.com/baojie/memex/issues/269
- **创建日期**: 2026-06-10

## ADM1 评审（2026-06-10）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 对 committed 模板可复现：CGNAT 及非 RFC1918 内网 IP 被误判公网 → importmap 指 CDN → wiki 专属 plugins 404。工作树有人正用「再加一条正则」手工打补丁，是真实踩坑证据 |
| R 根因准确性 | 2/2 | 诊断上升到架构层：前端不可能枚举所有内网段，方向应是服务端告知前端 |
| S 方案正确性 | 1/2 | 方向正确，但 RFC 字面「纯 `window.__LOCAL__`」有回归：不经 serve.js 的本地预览失效。需保留 LAN 检测做兜底 |
| I 影响范围   | 2/2 | 改共享引擎模板 + dev server，BIRTH Phase 1 重建传播到所有 wiki |
| X 变更风险   | 1/2 | 触及全 wiki importmap 解析路径，有注入顺序约束，需功能验证 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**理由**: 服务端注入方向正确采纳；按维护者（@baojie issue 评论）意见保留 LAN 检测，用 `ipaddr.js` CIDR 判定取代手写正则并覆盖 CGNAT。
**规范预检**: OK（serve.js 原则上「无外部依赖」，但前端检测库属页面 CDN 依赖，与 katex/markdown-it 并列；维护者指定 ipaddr.js）
**安全预检**: OK（仅本地/CDN 资源基地址选择，无敏感信息）
**调整方向**:
1. serve.js 在 `<head>` 后注入 `window.__LOCAL__=true`（早于 importmap），`__LOCAL__` 为真短路。
2. 前端引入 ipaddr.js，按 CIDR 判定 loopback + 10/8、172.16/12、192.168/16、100.64/10 作兜底。
3. 丢弃工作树未提交的 CGNAT 手写正则补丁。

**GitHub issue**: https://github.com/baojie/memex/issues/269
**维护者反馈**: https://github.com/baojie/memex/issues/269#issuecomment-4666134933

## ADM2 实施（2026-06-10）

按 accept-modified 调整方向落地：

| 项 | 文件 | 改动 | 状态 |
|----|------|------|------|
| 1 | wiki/server/serve.js | `serveFile` 对 `.html` 改为「读入→在 `<head>` 后注入 `<script>window.__LOCAL__=true</script>`→发送」（非 .html 仍流式）；幂等判据用 `LOCAL_FLAG` 全串 | ✓ |
| 2 | wiki/public/index.html | importmap 检测块：`var local = window.__LOCAL__ === true \|\| loopback \|\| isLan(h)`；新增 `isLan()` 用 ipaddr.js CIDR 判定 10/8·172.16/12·192.168/16·100.64/10；`<head>` 内 importmap 前同步引入 ipaddr.js@2 | ✓ |
| 3 | （丢弃） | 工作树未提交的 CGNAT 手写正则补丁不纳入（本方案取代之） | ✓ |

**验证**:
- `node --check serve.js` OK；serve.js 启动后 curl 确认注入顺序：`__LOCAL__`(@4) → `ipaddr.js`(@15) → importmap `document.write`(@43)，标记均早于 importmap。
- 抽取真实 IIFE 跑 7 场景仿真（真实 ipaddr.js）：serve.js 本地 / CGNAT / 192.168 / 10.x / localhost → LOCAL；GitHub Pages / 公网 IP → CDN。7/7 通过。
- 修正过程：首版幂等判据 `html.includes('window.__LOCAL__')` 误命中模板自身引用导致不注入，改为 `includes(LOCAL_FLAG)` 后 curl 复测通过。

**注**: 实施基于最新 `origin/main`（worktree），未使用 feat 工作树中的旧 index.html / 未提交手改。

## ADM3 Review（2026-06-10）

对照 accept-modified 调整方向逐项 review：

| 项 | 期望 | 结果 |
|----|------|------|
| 1 | serve.js 注入 __LOCAL__，早于 importmap | ✓ curl 确认 @4 < @43 |
| 2 | 前端 __LOCAL__ 优先 + ipaddr.js LAN 兜底（含 CGNAT） | ✓ isLan 覆盖 4 段，7/7 仿真通过 |
| 3 | 静态部署走 CDN | ✓ GitHub Pages / 公网 IP → CDN |

**结论**: faithful（对 accept-modified 范围）
**RFC Status**: implemented
**Commit**: 087a04d（memex main）
**Issue**: #269 已关闭（completed）
