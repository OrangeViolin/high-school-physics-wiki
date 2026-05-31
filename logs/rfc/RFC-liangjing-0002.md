# RFC-liangjing-0002 处理日志

**RFC 标题**: build_registry.py chapter 页面按字典序排列导致翻页错误
**Source wiki**: liangjing
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | chapter 翻页顺序完全错乱，"第一章→第七章" |
| R 根因准确性 | 2/2 | build_registry 不输出 book_seq → sort 失效 → Unicode 排序 |
| S 方案正确性 | 2/2 | A+B 双保险：补根因 + 增健壮 |
| I 影响范围   | 1/2 | CJK 章节 slug wiki 受影响，拉丁文件名通常正确 |
| X 变更风险   | 2/2 | 极低，仅 type=chapter 时补字段，JS 仅改 fallback |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 因果链完整清晰，A+B 双保险方案安全
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/217

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 方案A: build_registry 自动补 book_seq | ✅ | type=chapter 且无显式 book_seq 时用 chapter 字段 |
| 2 | 方案B: chapter 插件 sort fallback | ✅ | `?? a.chapter` 降级 |

**Commits**:
- `f63d68c`: implement RFC-liangjing-0002

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
