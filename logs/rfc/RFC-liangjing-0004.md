# RFC-liangjing-0004 处理日志

**RFC 标题**: history 分桶与 pages 不同步，迁桶后修订历史丢失
**Source wiki**: liangjing
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 修订历史丢失，liangjing wiki 已有受害者 |
| R 根因准确性 | 2/2 | 精准：`rel.relative_to(pages_dir)` 硬耦合 |
| S 方案正确性 | 2/2 | A+C 双保险：rebucket 脚本 + 路径解耦 |
| I 影响范围   | 1/2 | 仅影响 pypinyin 缺失后又修复的 wiki |
| X 变更风险   | 1/2 | rebucket 需安全设计 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 问题明确有受害者，A+C 完整覆盖
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/219

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 方案A: rebucket_pages.py 同步迁移 pages+history | ✅ | 支持 --dry-run |
| 2 | 方案C: record_revision.py 路径解耦 | ✅ | `page_bucket(page)` 直接计算 |

**Commits**:
- `7bf4319`: implement RFC-liangjing-0004

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
