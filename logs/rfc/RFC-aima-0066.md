# RFC-aima-0066: Fix NameError in backfill_recent.py — ROOT not defined

- **RFC ID**: RFC-aima-0066
- **来源 wiki**: aima
- **创建日期**: 2026-05-19
- **GitHub issue**: https://github.com/baojie/memex/issues/84

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | NameError 明确可复现，ROOT 在第 42、49、164 行被引用但从未定义，阻塞 BIOS Phase 8 |
| R 根因准确性 | 2/2 | 根因正确：commit 9e6cc5d 重构时将 ROOT→WIKI_ROOT 但遗漏了 3 处引用 |
| S 方案正确性 | 1/2 | 思路正确但不完整：RFC 只提 42/164 行，遗漏了同样未定义的第 49 行 |
| I 影响范围   | 1/2 | 影响所有使用 backfill_recent.py 的 wiki（memex 共享脚本） |
| X 变更风险   | 2/2 | 低风险：纯变量名替换，易验证，易回滚 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: Bug 真实且已验证，根因准确，变更风险极低。ADM2 实施时需同步修复第 49 行（RFC 遗漏）。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/84

---

## ADM2 实施（2026-05-19）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 第 42 行 ROOT → WIKI_ROOT | ✅ | git() 函数 |
| 2 | 第 164 行 ROOT → WIKI_ROOT | ✅ | public_path 计算 |
| 3 | 第 49 行 ROOT → WIKI_ROOT | ✅ | ADM1 补充，git_file_at() 函数，RFC 遗漏 |

**Commits**:
- `d03e51b2d672bbe522dddfad21fbd4f07b8684a8`: fix(scripts): 修复 backfill_recent.py 中 ROOT 未定义错误（RFC-aima-0066）

---

## ADM3 Review（2026-05-19）

**结论**: faithful
**差异说明**: 无（ADM1 评审要求额外修复第 49 行，已实施）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
