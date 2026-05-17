# RFC-aima-0043 处理日志

**RFC 标题**: 全面迁移脚本路径——wiki/public → docs/wiki
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 1/2 | 子 wiki（AIMA 等）使用 `docs/wiki/` 确实造成路径不匹配；但"memex 自身已迁移到 docs/wiki/"不正确 |
| R 根因准确性 | 2/2 | 根因准确：`ROOT = parents[2]` 固定指向 memex，子 wiki 调用时路径完全错误 |
| S 方案正确性 | 0/2 | 将默认值改为 `docs/wiki` 会破坏 memex 自身脚本（memex 仍使用 `wiki/public/`）；方案基于错误前提；无 Test case |
| I 影响范围   | 2/2 | 受影响脚本清单准确，子 wiki 调用场景分析正确 |
| X 变更风险   | 0/2 | 极高风险：10+ 脚本默认值修改且与 memex 实际状态相反，会产生静默错误 |
| **总分**     | **5/10** | |

**决策**: defer
**理由**: RFC 核心前提"memex 已迁移到 docs/wiki/"不正确——memex 的 `wiki.sh` 和 `publish.sh` 均确认 `wiki/public/` 仍是 memex 的活跃公共目录（`docs/wiki/` 仅有 data/ 子目录）。将默认值改为 `docs/wiki` 会立即破坏 memex 自身脚本。建议提案方修订方向：(1) 先确认 memex 是否计划迁移；(2) 如是，先完成 memex 迁移再做脚本路径更新；(3) 如否，改为安全方案——仅通过 `WIKI_ROOT` 环境变量支持子 wiki，保持 `wiki/public` 为默认路径不变。
**GitHub issue**: https://github.com/baojie/memex/issues/57

---
