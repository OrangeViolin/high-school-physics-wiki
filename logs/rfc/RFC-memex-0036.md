# RFC-memex-0036 处理日志

**RFC 标题**: v2_history._apply_delta 与 JS applyDelta 语义不一致
**Source wiki**: memex
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | liangjing 6040 delta 5149 不一致（85.2%）；最小复现 case 明确触发；用户实际遭遇 |
| R 根因准确性 | 2/2 | 定位 `v2_history.py:127-141` 排序批量执行；解释 `_compute_delta` reversed 设计原意；JS line-resolver.js 顺序 splice 是对的 |
| S 方案正确性 | 2/2 | 一函数替换；8 case round-trip 已验证闭合；Alternatives 充分排除 |
| I 影响范围   | 2/2 | 所有 wiki 受益；前后端 reconstruct 从此一致 |
| X 变更风险   | 1/2 | 历史 dl 在新版下重建结果会变（但跟 frontend 一致——其实是修对）；需 grep 所有 `_apply_delta` 调用方确认 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: bug 范围 85% 极广；修复方案干净；测试已先验证；唯一风险是"修对而非修坏"。
**GitHub issue**: https://github.com/baojie/memex/issues/241
