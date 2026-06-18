# RFC-memex-0047 处理日志

**RFC 标题**: wikify deny list 与 discover 黑名单不同步导致通用词产生 broken wikilink
**Source wiki**: money-master-game
**创建日期**: 2026-06-16

---

## ADM1 评审（2026-06-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 具体复现案例（`[[收益]]` broken），新 wiki 普遍无 deny_list.txt，影响面广 |
| R 根因准确性 | 2/2 | 精准定位两黑名单独立维护 + 触发时序（wikify先/blacklist后）问题 |
| S 方案正确性 | 2/2 | 方案A只读合并，无副作用；方案B作为演进路径合理 |
| I 影响范围   | 2/2 | 影响所有使用 BLK3/BLK2+SCN28 的 wiki（全局） |
| X 变更风险   | 2/2 | 只读扩展，文件不存在可静默跳过，极低风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确可复现，根因定位精准，方案A最小改动即可解决，影响全局 wiki，风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/288

---

## ADM2 实施（2026-06-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BLK3/BLK2 wikify 前合并 `data/scan_blacklist.txt` | ✅ | `bulk_wikilink.py` 新增 `_load_deny()`，同时读取两个来源 |
| 2 | 兼容 `slug | 日期 | 来源` 管道格式 | ✅ | `split('|')[0].strip()` 取第一字段 |
| 3 | 文件不存在时静默跳过 | ✅ | `_load_deny` 先判 exists |
| 4 | BLK3 基因文档更新 | ✅ | 黑名单来源说明更新为方案A |

**Commits**:
- [10d2b72](https://github.com/baojie/memex/commit/10d2b723621484896033c4459395cf82f19204bc): implement RFC-memex-0047: BLK3/BLK2 合并 scan_blacklist.txt 防通用词 broken wikilink

---

## ADM3 Review（2026-06-18）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
