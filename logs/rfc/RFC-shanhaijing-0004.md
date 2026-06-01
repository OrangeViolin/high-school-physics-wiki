# RFC-shanhaijing-0004 处理日志

**RFC 标题**: [shanhaijing] Boot 流程缺少 history 回填步骤
**Source wiki**: shanhaijing
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 1/2 | 问题真实，但 Phase 5 + Phase 9 已有 backfill_recent 调用 |
| R 根因准确性 | 1/2 | 根因是默认 git 模式静默失败，--mode hybrid 可绕过 |
| S 方案正确性 | 2/2 | 改用 hybrid 模式 + Phase 10 加验证，方案正确 |
| I 影响范围   | 1/2 | 仅 BIRTH.spec.md 三处改动 |
| X 变更风险   | 2/2 | 纯参数+检查项，零风险 |
| **总分**     | **7/10** | |

**决策**: accept-modified
**调整方向**:
1. Phase 5: backfill_recent 改为 `--mode hybrid --public docs/wiki`
2. Phase 9: backfill_recent 改为 `--mode hybrid --public docs/wiki`
3. Phase 10-A: 追加 history 存在性验证
**GitHub issue**: https://github.com/baojie/memex/issues/249

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | Phase 5 backfill_recent 改用 hybrid 模式 | ✅ | `--public docs/wiki` → `--mode hybrid --public docs/wiki` |
| 2 | Phase 9 backfill_recent 改用 hybrid 模式 | ✅ | 同上 |
| 3 | Phase 10 增加 history 非空检查 | ✅ | 10-A 末尾追加 `recent.lite.jsonl` 存在性 + 非空校验 |

**规范检查**: OK
**安全检查**: OK

**Commits**:
- `f69a5d1`: docs(BIRTH.spec.md): backfill_recent 改用 hybrid 模式 + Phase 10 history 校验

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是（已关闭）
**RFC Status 更新**: implemented（无独立 RFC 文件，仅记录日志）
