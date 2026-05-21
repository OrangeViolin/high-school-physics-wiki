# RFC-investor-0019: .gitignore.example 应明确禁止排除 local/memory/

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/116

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor wiki 初始化时 `local/memory/` 被误加入 .gitignore，`boot_summary.md` 无法提交，问题真实发生 |
| R 根因准确性 | 2/2 | 根因准确：`.gitignore.example` 无 must-track 白名单，Claude 将 `local/memory/` 误判为临时状态 |
| S 方案正确性 | 1/2 | 方案方向正确但范围偏窄（仅 `local/memory/` 等子目录注释）；RFC-memex-0018 已实施更完整的 must-track 节，覆盖整个 `local/` |
| I 影响范围   | 2/2 | 影响所有 wiki 实例初始化；memex-0018 已在全局层面修复 |
| X 变更风险   | 2/2 | 纯文本追加，无代码变更 |
| **总分**     | **9/10** | |

**决策**: accept
**规范预检**: OK — RFC-memex-0018 已于同日实施，本 RFC 目标已被更广泛地覆盖
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/116

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `.gitignore.example` 新增注释，禁止排除 `local/memory/` 等子路径 | ✅ 已存在，跳过 | RFC-memex-0018（commit `9b02074`）已在 `.gitignore.example` 添加 MUST-TRACK 节，明确列出 `local/` 整体禁止排除，覆盖范围超过本 RFC 要求 |

RFC-investor-0019 所有要求均已被 RFC-memex-0018 的更广泛实现所覆盖，无需额外变更。

**Commits**: 无（already-implemented by RFC-memex-0018）

---

## ADM3 Review（2026-05-21）

**结论**: already-implemented
**差异说明**: RFC-memex-0018 于同日实施，`.gitignore.example` MUST-TRACK 节明确禁止 `local/` 整目录出现在 .gitignore 中，比本 RFC 提议的子目录注释方案更强、更完整。investor wiki 当前 .gitignore 也已无 `local/memory/` 条目。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
