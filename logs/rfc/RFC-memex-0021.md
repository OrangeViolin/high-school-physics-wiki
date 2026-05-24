# RFC-memex-0021: 共享 Skill 实例本地配置目录约定

- **Source wiki**: memex
- **Created**: 2026-05-24

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 实际存在路径混乱问题：各 SKILL.md 引用路径不统一，gene/local/ 位于共享区而非实例区 |
| R 根因准确性 | 2/2 | 精准定位：共享 skill 架构初期未定义实例配置路径约定，各 skill 各自为政 |
| S 方案正确性 | 2/2 | 方案简洁有效——统一为 `local/config/<skill>.config.md`，boot/grow 排除合理 |
| I 影响范围   | 2/2 | 涉及 5 个共享 skill、1 个基因目录迁移，影响所有 wiki 实例 |
| X 变更风险   | 2/2 | 极低风险——纯路径约定变更，无代码逻辑改动 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实、方案简洁、零风险
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/136

## ADM2 实施（2026-05-24）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 更新共享 SKILL.md 路径引用 | ✅ | beaver、butler、chapter-scan、editor、serendipity 共 5 个 SKILL.md |
| 2 | 更新 skill 模板 local/config.md | ✅ | beaver、chapter-scan、editor 共 3 个模板加标注 |
| 3 | 实例配置文件 | ⚠️ 按需 | 各 wiki 实例自行创建对应 config 文件 |

**Commits**:
- `c9761c7`: docs(rfc): RFC-memex-0021 添加 issue 链接

## ADM3 Review（2026-05-24）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是（#136）
**RFC Status 更新**: implemented
