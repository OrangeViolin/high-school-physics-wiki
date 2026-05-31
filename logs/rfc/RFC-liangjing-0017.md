# RFC-liangjing-0017 处理日志

**RFC 标题**: /daily skill 的 git log 命令移除 --all 参数
**Source wiki**: liangjing
**创建日期**: 2026-05-31

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | --all 拉入 subtree 历史致日期列表大量无关 |
| R 根因准确性 | 2/2 | --all 包含所有 ref 而非当前分支 |
| S 方案正确性 | 2/2 | 去掉 --all，一行改动 |
| I 影响范围   | 1/2 | 影响使用 subtree 的 wiki |
| X 变更风险   | 2/2 | 零风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 明确问题，一行修复
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/229

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | daily/SKILL.md git log --all → git log | ✅ | 去掉 --all |

**Commits**:
- `5005749`: implement RFC-liangjing-0017

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
