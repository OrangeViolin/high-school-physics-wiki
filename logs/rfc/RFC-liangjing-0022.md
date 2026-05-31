# RFC-liangjing-0022 处理日志

**RFC 标题**: route-map README 缺少 YAML 格式使用说明
**Source wiki**: liangjing
**创建日期**: 2026-05-31

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P | 2/2 | README 首示例无效 |
| R | 2/2 | inline 格式列首选但插件只解析 YAML |
| S | 2/2 | YAML 改为主格式+字段说明表 |
| I | 1/2 | 仅 route-map 使用者 |
| X | 2/2 | 纯文档 |
| **总分** | **9/10** | **accept** |

## ADM2 实施（2026-06-01）

| # | 要求 | 状态 |
|---|------|------|
| 1 | YAML 改为主格式 | ✅ |
| 2 | 字段说明表 | ✅ |
| 3 | 内联格式移除 | ✅ |

**Commits**: `86cc241`

## ADM3 Review

**结论**: faithful | **Issue**: #234 closed | **Status**: implemented
