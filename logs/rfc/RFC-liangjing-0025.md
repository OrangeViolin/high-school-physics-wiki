# RFC-liangjing-0025 处理日志

**RFC 标题**: home 插件 section 支持 ids 显式选页
**Source wiki**: liangjing
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P | 2/2 | ids 被静默忽略，section 展示无关内容 |
| R | 2/2 | 过滤管线缺少 ids 分支 |
| S | 2/2 | 3 行代码 Map 保持顺序 |
| I | 1/2 | 仅使用 ids 配置的 wiki |
| X | 2/2 | 纯新增分支，向后兼容 |
| **总分** | **9/10** | **accept** |

## ADM2 实施

| # | 要求 | 状态 |
|---|------|------|
| 1 | home section ids 过滤分支 | ✅ |

**Commits**: `d3ec4a2`

## ADM3 Review

**结论**: faithful | **Issue**: #237 closed | **Status**: implemented
