# RFC-aima-0007 处理日志

**RFC 标题**: BIOS.spec.md — add explicit `skills/atomic/` path for PRE/LNT skill codes
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 已有实际 incident：agent 查找 PRE9/PRE6 花费 ~10 次 tool call，用户需手动指点 |
| R 根因准确性 | 2/2 | BIOS.spec.md 编写时假设路径为常识，agent 场景下隐式知识需显式化 |
| S 方案正确性 | 2/2 | callout note + inline link 两种手段互补，覆盖所有 PRE/LNT 引用点 |
| I 影响范围   | 2/2 | 影响所有 wiki 的 Phase 4-C/E/F 执行，以及所有使用 workflow-pre-pn-lint.md 的场景 |
| X 变更风险   | 2/2 | 纯文档变更，无脚本或数据影响 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 文档可发现性问题，修复代价极低（纯 Markdown 编辑），对所有 wiki agent 执行 Phase 4 有直接帮助。
**GitHub issue**: https://github.com/baojie/memex/issues/7

