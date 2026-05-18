# RFC-aima-0056 日志

**RFC ID**: RFC-aima-0056
**标题**: 修复 record_revision.py snap 条目 diff_add/diff_del 恒为 0 的 bug
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/74

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | snap 分支 `diff_chunks = []` 导致所有新建页面 Lines 列显示 `+0`，问题真实明确 |
| R 根因准确性 | 2/2 | 根因精准：snap 分支跳过 `_diff()` 以节省计算，意外影响了 recent.lite 统计字段 |
| S 方案正确性 | 2/2 | 仅在 snap 分支补充 parent 重建逻辑，使用现有函数，不影响 history 格式 |
| I 影响范围   | 2/2 | 修复所有新建页面和周期性 snap，delta 分支不受影响 |
| X 变更风险   | 2/2 | 变更极小，parent 重建逻辑与 delta 分支同量级，无需迁移 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/74

---

## ADM2 实施（2026-05-18）

实施清单：

| 项 | 内容 | 状态 |
|----|------|------|
| 修复 snap 分支 | 移除 `diff_chunks = []`，补充 parent 重建逻辑 + `_diff()` 调用 | ✓ |
| 新建页面场景 | `parent_content = ""`（parent 为空字符串） | ✓ |
| 周期性 snap 场景 | 从前一 snap + deltas 重建 parent，与 delta 分支逻辑一致 | ✓ |

语法验证：`py_compile` 通过。

---

## ADM3 Review（2026-05-18）

**Commit**: （见下）

| 项 | RFC 要求 | 实际落地 | 结论 |
|----|----------|----------|------|
| snap 分支移除 `diff_chunks = []` | 是 | 已移除，改为 `_diff()` 计算 | ✓ |
| 新建页面 `parent_content = ""` | 是 | 已实现 | ✓ |
| 周期性 snap parent 重建 | snap_idx 回溯 + _apply_delta | 与 RFC 伪代码一致 | ✓ |
| delta 分支不受影响 | 是 | 未动 | ✓ |

**结论**: faithful
**RFC 状态**: implemented
