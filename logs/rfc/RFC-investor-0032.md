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
