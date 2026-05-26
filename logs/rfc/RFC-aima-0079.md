# RFC-aima-0079 处理日志

**RFC 标题**: QUO23 min_coverage 默认值降至 0.3
**Source wiki**: aima
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 英文 wiki 假阳性噪音，关键词覆盖率因同义表达和段落长度差异天然低于中文 |
| R 根因准确性 | 2/2 | min_coverage=0.5 基于中文语料调校，未考虑英文语料差异 |
| S 方案正确性 | 2/2 | 降至 0.3 + 可配置，partial_threshold 同步下调至 0.1 |
| I 影响范围 | 2/2 | 单基因文件，依赖方（FIX9、CHK8 等）行为随阈值变化自动调整 |
| X 变更风险 | 2/2 | 仅改默认值，接口不变；中文 wiki 可配置覆盖 |
| **总分** | **10/10** | |

**决策**: accept（方案 A：默认 0.3 + 可配置）

**GitHub issue**: https://github.com/baojie/memex/issues/189

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | min_coverage 默认值 0.5 → 0.3 | ✅ | 函数签名默认值 + 文档表 |
| 2 | partial_threshold 同步下调 0.2 → 0.1 | ✅ | 随 min_coverage 下调 |
| 3 | wiki config 可配置 | ✅ | `QUO23_MIN_COVERAGE` 从 local/config.md 读取 |
| 4 | 常用组合表更新 | ✅ | 同步调整三档场景推荐值 |

**变更文件**：
- `skills/gene/QUO23-inline-pn-assertion-verify.md`

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented

**Commits**:
- baojie/memex@de472f5: feat(QUO23): min_coverage 默认 0.5→0.3（英文 wiki 适配）
- baojie/aima@d609272: docs: RFC-aima-0079 Status → implemented + Implementation 节
