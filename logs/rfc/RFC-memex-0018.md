# RFC-memex-0018: .gitignore 必须跟踪列表与 BIOS 初始化验证

- **来源 wiki**: memex
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/117

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor 实测 logs/butler/ 被整目录排除；local/ 误入 .gitignore 会导致所有配置不可见——高危且真实 |
| R 根因准确性 | 2/2 | example 无 must-track 白名单节、BIOS 无验证步骤，两处缺失定位准确 |
| S 方案正确性 | 2/2 | example 注释 + BIOS checklist 双层防护；豁免用精确路径，保留灵活性 |
| I 影响范围   | 2/2 | 所有 wiki 初始化和后续维护均受约束 |
| X 变更风险   | 2/2 | 纯文本追加，无代码变更，不破坏现有 wiki |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/117

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `.gitignore.example` 新增 must-track 声明节 | ✅ | 13 条禁止路径 + 豁免规则说明 |
| 2 | `BIOS.spec.md` Phase 0-B .gitignore 步骤扩展 | ✅ | 必须包含/禁止包含/豁免规则三层 |

**Commits**:
- `9b02074`: implement RFC-memex-0018: .gitignore must-track 列表 + BIOS 验证步骤

---

## ADM3 Review（2026-05-21）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
