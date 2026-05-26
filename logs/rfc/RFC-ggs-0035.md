---
id: RFC-ggs-0035
title: 在全部 NEW1/RCH2 gene 提示词中明确禁止 PN 占位符
source_wiki: ggs
created: 2026-05-27
---

## ADM1 评审（2026-05-27）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 327 处（NNN-PN）分布在 ~120 页，明确可复现 |
| R 根因准确性 | 2/2 | 指向具体行号（NEW1:64, RCH2:35），根因精准 |
| S 方案正确性 | 2/2 | 新增独立节引用 LAW.md，模板清晰，插入位置明确 |
| I 影响范围   | 1/2 | 直接影响 34+ 个 ggs 相关 gene，其他 wiki 间接受益 |
| X 变更风险   | 2/2 | 纯文本规范添加，不改动逻辑，零风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实、根因精准、方案简洁、风险为零。
**规范预检**: OK（RFC 统计 NEW* 为 25 个，实际 28 个，ADM2 按实际覆盖）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/203

## ADM2 实施（2026-05-27）

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | NEW1-create-page.md — 增加 PN 格式规范 | ✅ | 新增"前置读 LAW"节，引用 LAW.md §三(PN) §五(slug) |
| 2 | RCH1-enrich-content.md — 同上 | ✅ | 同理新增 |
| 3 | RCH2-enrich-grade.md — 同上 | ✅ | 同理新增 |

**调整说明**: RFC 原提案修改全部 34 个 NEW*/RCH* 文件，经确认仅在三个入口 gene 实施。

## ADM3 Review（2026-05-27）

**结论**: faithful
**差异说明**: 范围缩小至三个入口 gene（NEW1/RCH1/RCH2），其余 31 个非入口 gene 不直接涉及建页/增补/升档入口流程
**Issue 关闭**: 是
**RFC Status 更新**: implemented
