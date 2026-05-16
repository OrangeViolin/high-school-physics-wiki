# RFC-memex-0009: 新增 MEA3-pn-gap-priority 原子动作

- **Source wiki**: memex
- **Created**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/44

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三体 wiki 28.5% PN 覆盖率、7933 个未引用段落，问题具体可量化 |
| R 根因准确性 | 2/2 | 精准定位 MEA 链路缺口：MEA2→enrich 队列之间缺分配层 |
| S 方案正确性 | 2/2 | 关键词指纹匹配已在三体验证，三层置信度分流逻辑清晰，零外部依赖 |
| I 影响范围   | 2/2 | 所有含 PN 体系的 wiki（shiji-kb/three-body/aima/tongjian）均可复用 |
| X 变更风险   | 2/2 | 仅新增文件，不修改任何现有文件，算法已有实例验证，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实（有三体 wiki 数据支撑），根因准确，方案在三体已验证且零外部依赖，影响所有 PN wiki，变更风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/44

---

## ADM2 实施（2026-05-17）

实施清单：
- ✅ 新建 `skills/atomic/MEA3-pn-gap-priority.md`（124 行）

规范检查：OK（路径、命名、frontmatter 字段均符合规范）
安全检查：OK（纯本地计算，无外部依赖）

**Commit**: baojie/memex@9713a9a0804dd732299cbaad13ab555a579ee378

---

## ADM3 Review（2026-05-17）

| # | RFC 要求 | 实施结果 |
|---|---------|---------|
| ✅ 1 | 新建 `skills/atomic/MEA3-pn-gap-priority.md` | 已创建 |
| ✅ 1a | frontmatter 字段完整 | 与 RFC 一致 |
| ✅ 1b | 算法：关键词重叠得分 + 三层置信度 | 完整实现 |
| ✅ 1c | 输入/输出 CSV 定义 | 明确标注 |
| ✅ 1d | MEA 系列关系与 butler 衔接说明 | 有专节 |

**结论**: faithful
**RFC Status**: implemented
**Issue**: closed
