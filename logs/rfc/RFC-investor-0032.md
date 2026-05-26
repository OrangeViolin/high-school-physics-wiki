---
id: RFC-investor-0032
title: Gene 查找表 — _KEYWORDS.md 机器索引
source_wiki: investor
created: 2026-05-27
---

## ADM1 评审（2026-05-27）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 4 点问题独立完整，有具体示例，agent 侧 gene 发现效率瓶颈明确 |
| R 根因准确性 | 2/2 | 浏览 vs 查找的核心矛盾精准，三点根因独立且相互印证 |
| S 方案正确性 | 2/2 | 三字段 YAML 索引 + 优先级匹配，简洁有效，与 frontmatter 互补 |
| I 影响范围   | 2/2 | 影响所有 wiki（skills/gene/ 为 memex 共享目录） |
| X 变更风险   | 2/2 | 纯增量文件，不改动现有结构，可逐步部署，回滚成本极低 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实可复现且影响面广，方案简洁增量、风险可控。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/201

## ADM2 实施（2026-05-27）

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 skills/gene/_KEYWORDS.md | ✅ | 359 个 gene YAML 索引，含 keywords/aliases/triggers/scope/applies_to/brief |
| 2 | 实现 agent 侧查找逻辑 | ✅ | wiki/scripts/gene_lookup.py — 三级优先级匹配 CLI |
| 3 | 更新 gene 提交流程 checklist | ✅ | workflow-skill-discovery.md 新增 PRJ5 步骤 7 |
| 4 | (可选) CI 检查 | ✅ | build_gene_keywords.py 可重新生成并校验覆盖 |

**注意**: 2 个 gene 文件（IMG11, RCH5）因 frontmatter 中含未引号 `:::` 被 yaml 跳过，手动添加了索引条目。

## ADM3 Review（2026-05-27）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
