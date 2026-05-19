# RFC-memex-0014 处理日志（figure-caption-context-match）

**RFC 标题**: 基于图注+上下文语义的配图基因
**Source wiki**: aima
**创建日期**: 2026-05-19
**注**: 与 RFC-memex-0014（shiji-kb 基因迁移，issue #61）编号重叠，日志用 slug 区分。

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 真实生产事故（337页误配），Phase 1/2 对比数据充分，用户明确反馈"逻辑完全错误" |
| R 根因准确性 | 2/2 | 三项根因（章节粗、关键词短、缺上下文）逻辑严密，与 Phase 2 实证完全一致 |
| S 方案正确性 | 1/2 | 算法来自 Phase 2 实践验证，可靠；但 RFC 缺 ## Test case 节（按规范扣1分） |
| I 影响范围   | 1/2 | primary 限 AIMA wiki，applicable 到有结构化章节的 wiki，范围中等 |
| X 变更风险   | 2/2 | 仅新建基因文件，不修改任何现有文件，低风险易回滚 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 提案基于真实生产验证（Phase 2 实践），根因精准，方案可靠；缺 Test case 节为轻微文档问题，ADM2 实施时补充即可。
**规范预检**: OK（路径 skills/gene/、命名 IMG10 均符合规范）
**安全预检**: OK（无敏感数据，/tmp 缓存低风险）
**GitHub issue**: https://github.com/baojie/memex/issues/85

---

## ADM2 实施（2026-05-19）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 `skills/gene/IMG10-find-fig-by-context.md` | ✅ | 文件已存在（实战先于 RFC），补充 Test case 节，修正 Step 4 输出策略 |

**Commits**:
- `53e563c`: feat(gene): implement RFC-memex-0014 — IMG10 基于图注+上下文配图基因

---

## ADM3 Review（2026-05-19）

**结论**: faithful
**差异说明**: 无（Step 4 输出策略从"最多1张"调整为"候选3张→写入1张"，与 RFC 精神一致）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
