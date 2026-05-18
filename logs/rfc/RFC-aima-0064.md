# RFC-aima-0064 处理日志

**RFC 标题**: 拆分 _context.md：全局规则与 wiki 专属配置分离
**Source wiki**: aima
**创建日期**: 2026-05-19

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | _context.md 仍有 `{{placeholder}}`（line 7/24）；butler SKILL.md 第一步无 local/gene/_context.md 读取 |
| R 根因准确性 | 2/2 | 无实例化机制，butler 从未知道要找 local/gene/_context.md，根因定位准确 |
| S 方案正确性 | 2/2 | 全局规则留 MEMEX_ROOT，per-wiki 配置放 local/gene/_context.md；SKILL.md 追加一行；改动最小 |
| I 影响范围   | 2/2 | 影响所有用 butler 的 wiki 实例；aima 首个示例完成后其他 wiki 可复制 |
| X 变更风险   | 1/2 | 改 butler SKILL.md 影响所有 wiki；但改动是追加非删减，风险可控 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实，方案最小，aima 已有 local/gene/ 目录（空），可直接添加首个示例。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/82

---
