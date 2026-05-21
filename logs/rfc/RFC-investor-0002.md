# RFC-investor-0002 日志

**RFC ID**: RFC-investor-0002
**标题**: BIOS.spec.md Phase 2-C 补充 hero 背景元素必须使用 .hero-cosmos 类
**来源 Wiki**: investor
**创建日期**: 2026-05-20
**GitHub Issue**: https://github.com/baojie/memex/issues/94

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | CSS 陷阱真实，position:absolute 导致父容器塌缩是经典 bug |
| R 根因准确性 | 2/2 | 定位精准：.home-hero 无固定高度，唯一高度来源是 .hero-cosmos 类 |
| S 方案正确性 | 2/2 | 在 BIOS.spec.md 加强约束说明，最小化改动，精准预防 |
| I 影响范围   | 2/2 | 影响所有未来实现 buildHeroBackground() 的 wiki |
| X 变更风险   | 2/2 | 纯文档补充，无代码改动，零风险 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 真实踩坑经验转化为规范约束，改动最小，收益高。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/94

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIOS.spec.md Phase 2-C 加 hero-cosmos 强约束说明 | ✅ | 含正确示例代码 |

**Commits**:
- `4b81b64680c8e4ee7ffa1de69e0b5304057b9f2d`: docs(BIOS): Phase 2-C 补充 hero-cosmos 强约束

---

## ADM3 Review（2026-05-20）

**结论**: faithful ✅
**差异说明**: commit 附带 Phase 0-E/1-E 检查点（RFC 范围外的遗留改动，次要附带）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
