# RFC-investor-0003 日志

**RFC ID**: RFC-investor-0003
**标题**: BIOS.spec.md Phase 1-C 补充 build_fts_index.py 参数约定说明
**来源 Wiki**: investor
**创建日期**: 2026-05-20
**GitHub Issue**: https://github.com/baojie/memex/issues/95

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor 已实际踩坑（RFC-investor-0001），记录有据 |
| R 根因准确性 | 2/2 | 接口不对称 + 文档无说明，导致类比写法必然出错 |
| S 方案正确性 | 2/2 | 在 BIOS.spec.md 1-C 加注释，读规范时即能发现差异 |
| I 影响范围   | 2/2 | 影响所有从 BIOS.spec.md 创建 wiki 的场景 |
| X 变更风险   | 2/2 | 纯文档补充，零风险 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 踩坑经验转化为规范提示，最小改动，高收益。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/95

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIOS.spec.md Phase 1-C 加参数约定差异说明 | ✅ | 含对比表格和错误示例路径 |

**Commits**:
- `0598314db223a69dd68c7e33dac48587779bc850`: docs(BIOS): Phase 1-C 补充 build_fts_index.py 参数约定差异说明

---

## ADM3 Review（2026-05-20）

**结论**: faithful ✅
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
