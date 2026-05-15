# RFC-aima-0010 处理日志

**RFC 标题**: PN 渲染失败 — chapter_map.json 路径错误 + PPP 超出 3 位限制
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 插件路径与生成路径不符；AIMA Index 7637/Bibliography 2461 段均超出 \d{3} 限制 |
| R 根因准确性 | 2/2 | A：插件相对 docs/wiki/ 但 map 写入项目根 data/；B：`{pn_counter:03d}` > 999 输出 4 位，正则不匹配 |
| S 方案正确性 | 2/2 | `\d{3,4}` 向下兼容；BIOS.spec.md 加部署步骤最小侵入 |
| I 影响范围   | 2/2 | 影响所有超大章节 wiki，以及任何新 wiki 首次使用 pn-citation |
| X 变更风险   | 2/2 | 正则改动极小且向下兼容；dist 同步即可 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 两个 bug 均阻断渲染验证，修复代价极低，向下兼容。
**GitHub issue**: https://github.com/baojie/memex/issues/10

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | pn-citation/index.js `\d{3}→\d{3,4}`（3处正则 + docstring） | ✅ | source + dist 共同修改 |
| 2 | BIOS.spec.md Phase 4-B 加 chapter_map.json 部署步骤 | ✅ | 行 565 |
| 3 | data-pn.md PPP 格式说明更新（支持4位） | ✅ | 概述段 |

**Commits**:
- `65acf8a...`（memex）: fix: 实施 RFC-aima-0010

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented

