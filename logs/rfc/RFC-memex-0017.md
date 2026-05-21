# RFC-memex-0017: 本地基因命名与覆盖规范

- **来源 wiki**: memex
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/114

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 4 个具体反例（investor/aima），aima QUO23 事实覆盖无声明；gene_lookup.sh 已上线但无命名规范，可实测验证 |
| R 根因准确性 | 2/2 | §0.2 定义目录时未同步写规范，RFC-0016 实现优先级查找但遗漏命名约束，根因清晰 |
| S 方案正确性 | 2/2 | LOCAL- 前缀与 gene_lookup.sh 优先级机制正交；overrides 声明最小化；升格路径完整 |
| I 影响范围   | 2/2 | 所有 wiki 实例均适用，新建/覆盖/升格三条路径覆盖全场景 |
| X 变更风险   | 2/2 | 仅追加宪法文本，无代码变更；存量文件可按 wiki 逐步迁移 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — CONSTITUTION.md 路径正确，scope 字段扩展值与现有体系一致
**安全预检**: OK — 纯文档变更，无安全风险
**GitHub issue**: https://github.com/baojie/memex/issues/114
