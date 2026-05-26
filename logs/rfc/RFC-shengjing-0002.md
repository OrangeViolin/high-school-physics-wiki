# RFC-shengjing-0002 处理日志

**RFC 标题**: 支持扩展的 PN 格式
**Source wiki**: shengjing
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）→ rejected（重审后驳回）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 实体类型无 PN 引用，Phase 7+ 阻塞 |
| R 根因准确性 | 2/2 | PN 系统仅设计为段落编号 |
| S 方案正确性 | 0/2 | ❌ 违反宪法 §7：PN = Paragraph Number，实体 slug 非段落号 |
| I 影响范围 | 2/2 | memex + shengjing |
| X 变更风险 | 2/2 | 字母 slug vs 数字段落，天然隔离 |
| **总分** | **6/10** | S 维度降为 0（方案违宪） |

**初始决策**: ~~accept~~ → **重审: reject**

**驳回理由**: 宪法 §7 定义 PN = 段落号 `（CCC-PPP）`。实体 PN `（P-ABRAHAM）`
将 PN 从"段落编号"扩展为"通用实体引用标识"，属以 RFC 绕过宪法约束。
正确路径：先提宪法修订案。

**GitHub issue**: https://github.com/baojie/memex/issues/194

---

## 实施回退

已 revert 所有变更：
- baojie/memex@3d15555: feat(pn_patterns): 新增实体 PN 格式（P/C/L/E 前缀）
- baojie/memex@189c172: Revert "新增实体 PN 格式"（违反宪法）

**RFC Status 更新**: rejected
