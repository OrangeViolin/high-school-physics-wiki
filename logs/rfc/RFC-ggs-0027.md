# RFC-ggs-0027 处理日志

**RFC 标题**: backfill_recent.py 忽略分桶结构，将 history 文件写入平铺路径
**Source wiki**: ggs
**创建日期**: 2026-05-25

---

## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 已真实发生（100 个平铺文件），分桶/平铺分裂清晰 |
| R 根因准确性 | 2/2 | 精准定位两处裸 slug 拼接 |
| S 方案正确性 | 2/2 | find_page_file() + relative_to() 方案简洁有效 |
| I 影响范围 | 2/2 | 仅 backfill_recent.py，范围局限 |
| X 变更风险 | 2/2 | 纯 bugfix，逻辑清晰 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实且已造成实际影响，修复方案简洁准确，零风险。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/169

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | load_existing_history() 修复 | ✅ | find_page_file() + relative_to() 推算分桶路径 |
| 2 | 写入路径修复 | ✅ | 同上，pages_root 取自 _public_dir |
| 3 | 迁移脚本 | ✅ | ggs/scripts/migrate_flat_history.py（支持 --dry-run/--backup） |

**变更文件**：
- `wiki/scripts/backfill_recent.py`：load_existing_history() + 写入路径使用分桶
- `ggs/scripts/migrate_flat_history.py`：新增迁移脚本

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
