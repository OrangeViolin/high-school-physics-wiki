# RFC-liangjing-0026 处理日志

**RFC 标题**: dedup_wiki_pages.py 规范名选取 + bucket 保留两处 bug
**Source wiki**: liangjing
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P | 2/2 | 规范名被 alias 取代、文件丢桶 |
| R | 2/2 | 文件名启发式反向 + 未适配 bucket |
| S | 2/2 | frontmatter id + bucket 保留 + 不自删 |
| I | 1/2 | 仅 --groups 用户 |
| X | 2/2 | 低风险 python |
| **总分** | **9/10** | **accept** |

## ADM2 实施（2026-06-01）

| # | 要求 | 状态 |
|---|------|------|
| 1 | P1 read_id() 取 frontmatter id | ✅ |
| 2 | P2 canonical_target 保留 bucket | ✅ |
| 3 | P3 best.resolve() != 跳过自写 | ✅ |

**Commits**: `d6c59e2`

## ADM3 Review

**结论**: faithful | **Issue**: #239 closed | **Status**: implemented
