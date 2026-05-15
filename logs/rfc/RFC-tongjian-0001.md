# RFC-tongjian-0001 处理日志

**RFC 标题**: Line-Hash History v2 存储 — 行级 hash 引入 memex 插件系统
**Source wiki**: tongjian
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | v2 逻辑内联于 tongjian renderer.js；plugins/recent 读取 v2 JSONL 会因缺 `content` 字段报错；实测空间压缩 81.3% |
| R 根因准确性 | 2/2 | 实验优先于架构；v0/v2 格式差异巨大，插件系统未预留扩展点 |
| S 方案正确性 | 2/2 | P1→P2→P3 三阶段分层合理；line-resolver.js 共享、插件双格式、后端参数化，逐步可验证 |
| I 影响范围   | 2/2 | 当前只影响 tongjian；未来所有 wiki 开启 v2 均需此基础；不开启则完全不受影响 |
| X 变更风险   | 1/2 | JS 改动跨 3 个插件文件 + 后端写入逻辑迁移；存在现有功能回归风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 空间压缩收益明确，分层方案风险可控，semantic-history 连带影响已识别并纳入范围。
**GitHub issue**: https://github.com/baojie/memex/issues/12

**用户修正（执行前）**:
1. 不改 tongjian 任何代码
2. `line-resolver.js` 放在 `plugins/recent/`，不新建 history 插件目录
3. semantic-history 受连带影响，需一并处理

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| P1 | 新建 `plugins/recent/line-resolver.js` | ✅ | 从 tongjian renderer.js 提取 4 个函数：hashBucket / resolveLineHash / applyDelta / reconstructContentV2 |
| P2a | `plugins/recent/index.js` v0/v2 双格式 | ✅ | 检测 v2 格式，预解析 su hash，data-rev/data-summary 属性，dispatch wiki:historyRendered 事件 |
| P2b | `plugins/diff/index.js` v2 支持 | ✅ | 历史条目 id/rev_id 统一查找，v2 通过 reconstructContentV2 重建全文后计算 diff |
| P2c | `plugins/semantic-history/index.js` 修复 | ✅ | 修复 parseChangeType 错误动态 import bug（改为静态 import）；badge 注入现依赖 recent 侧的 data-summary |
| P3 | `wiki/scripts/record_revision.py` v2 写入 | ✅ | 新增 --format v2 / --line-index-dir 参数；迁移 v2 写入逻辑；recent.lite.jsonl 始终写 v0 风格明文字段 |
| P4 | 新建 `wiki/scripts/build_line_index.py` | ✅ | 从 tongjian 移植；扫描 pages/ + history/ 重建 992 桶 line_index |

**不在范围内**（用户明确排除）:
- tongjian/docs/wiki/js/renderer.js 清理（不改 tongjian）
- tongjian/wiki/scripts/record_revision.py 简化（不改 tongjian）

**Commits**:
- `待填入...`（memex）: feat: 实施 RFC-tongjian-0001，line-hash v2 引入 memex 插件系统

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 
- line-resolver.js 位置改为 plugins/recent/（用户修正，原计划 plugins/history/）
- 不改 tongjian（用户明确排除）
- semantic-history 连带修复（parseChangeType import bug）纳入实施
**Issue 关闭**: 是
**RFC Status 更新**: implemented
