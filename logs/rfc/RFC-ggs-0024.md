# RFC-ggs-0024 处理日志

**RFC 标题**: backfill_recent.py 应与 v2 历史格式保持一致
**Source wiki**: ggs
**创建日期**: 2026-05-25

---

## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题描述清晰：backfill_recent.py v0 格式与 record_revision.py v2 格式并存导致同一文件格式混乱（约 288 v1 + 207 v2 条），可复现 |
| R 根因准确性 | 2/2 | 根因精准：backfill_recent.py 在 record_revision.py 切换 v2（commit 16c8465）后未同步跟进 |
| S 方案正确性 | 2/2 | 方案合理：抽取共享模块 → 复用 → 加测试。符合项目规范，无重复造轮，无违宪问题 |
| I 影响范围 | 1/2 | 直接影响 ggs wiki 的 backfill 脚本；共享模块间接受益所有 v2 wiki，属内部重构 |
| X 变更风险 | 2/2 | 前端已兼容双格式，v0 条目自然淘汰不需迁移，无配置变更，易回滚 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 问题真实且影响明确，根因精准，方案简洁有效（抽取共享模块 + 双向对齐），风险极低。

**规范预检**: OK（路径 `wiki/scripts/` 符合作业规范，无命名违规，无重复，无违宪）
**安全预检**: OK（无密钥处理、无配置变更、无注入风险）
**GitHub issue**: https://github.com/baojie/memex/issues/162

---

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| A1 | backfill_recent.py v2 格式输出 | ✅ | rev_id 用 _base62_id, snap/delta history, line-hash diff |
| A2 | history 文件写入逻辑（兼容 v0/v2） | ✅ | v0 条目自动跳过 snap/delta 链，从 snap 开始 |
| A3 | recent.lite.jsonl 含 label 字段 | ✅ | 有 label 时写入 |
| A4 | recent.diff.jsonl 使用 line hash | ✅ | _line_hash 替代原文 |
| B | v2 核心函数抽取到共享模块 | ✅ | wiki/scripts/v2_history.py, record_revision.py 已迁移 |
| C | 单元+集成测试 | ✅ | wiki/tests/test_backfill_recent.py, 20/20 通过 |

**Commits**:
- `43f7470`: feat(ggs): implement RFC-ggs-0024 — backfill_recent.py v2 格式对齐

---

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
