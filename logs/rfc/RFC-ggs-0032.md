# RFC-ggs-0032 处理日志

**RFC 标题**: pn_verify.py 使用未定义变量 ROOT 导致 --fix 模式崩溃
**Source wiki**: ggs
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `cwd=ROOT` → NameError，--fix 模式不可用 |
| R 根因准确性 | 2/2 | 全局无 ROOT 定义，应为 WIKI_ROOT |
| S 方案正确性 | 2/2 | 单行机械修复 |
| I 影响范围 | 2/2 | 单文件单行 |
| X 变更风险 | 2/2 | 纯变量名修正，零风险 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 明确的单行 bug 修复。

**GitHub issue**: https://github.com/baojie/memex/issues/186

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | pn_verify.py ROOT → WIKI_ROOT | ✅ | 单行修复 |
| 2 | record_revision.py 'dl' KeyError | ✅ | 主库已修复（.get("dl", [])） |
| 3 | backfill_recent.py 'dl' KeyError | ✅ | 主库已修复（.get("dl", [])） |

**变更文件**：
- `wiki/scripts/butler/pn_verify.py`：`cwd=ROOT` → `cwd=WIKI_ROOT`

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无（record_revision/backfill 已在主库修复）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
