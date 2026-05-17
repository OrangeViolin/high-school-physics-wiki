# RFC-memex-0013: 原子动作更名为基因（atomic → gene）

- **来源 wiki**: memex
- **创建日期**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/58

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三处问题（隐喻不完整/可组合性遮蔽/atomic工程歧义）均有具体说明，影响所有使用基因库的 wiki |
| R 根因准确性 | 2/2 | 根因精准：2026-05-10 拆分时未经命名评审，命名在快速扩张期固化 |
| S 方案正确性 | 2/2 | git mv 保留历史、全局替换、历史 RFC 只加备注不改内容，方案简洁无副作用 |
| I 影响范围   | 2/2 | 影响所有 wiki（6+ 个项目），涵盖 BIOS / CONSTITUTION / skill / scripts 全层 |
| X 变更风险   | 2/2 | git mv 可回滚，替换范围明确，历史 RFC 保留原文，风险极低 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 命名重构论据充分，基因隐喻与 gene expression 框架完整自洽，实施范围清晰，风险低，已于同日全部实施。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/58

---

## ADM2 实施（2026-05-17）

实施已随 RFC 提出同步完成，无需额外 ADM2 步骤。

实施内容：
- `git mv skills/atomic/ skills/gene/`（306 个文件）
- `git mv scripts/atomic/ scripts/gene/`（8 个脚本）
- `git mv SKILL_W2_Butler原子行动.md SKILL_W2_Butler基因表达.md`
- 83 个文件全局文本替换（原子动作/原子行动 → 基因，atomic/ → gene/）
- CONSTITUTION.md、BIOS.spec.md（含基因概念介绍段）、所有 spec 同步更新
- 历史 RFC（0003/0009/0010/0011）加命名备注

---

## ADM3 Review（2026-05-17）

**检查 commit**: baojie/memex@5764102

```
Review 清单：
✅ 1. skills/atomic/ → skills/gene/（306 个文件 git mv，history 保留）
✅ 2. scripts/atomic/ → scripts/gene/（8 个脚本 git mv）
✅ 3. SKILL_W2_Butler原子行动.md → SKILL_W2_Butler基因表达.md
✅ 4. 全局文本替换：原子动作/原子行动 → 基因，原子动作库 → 基因库
✅ 5. 路径替换：atomic/ → gene/，ATOMIC_DIR → GENE_DIR
✅ 6. Python 函数名：collect_atomic_files → collect_gene_files
✅ 7. CONSTITUTION.md、所有 spec 目录树更新
✅ 8. BIOS.spec.md：路径引用更新 + 新增基因概念介绍段
✅ 9. 历史 RFC（0003/0009/0010/0011）加命名备注
⬜ 10. 通知 aima wiki 同步更新本地 local/ 覆盖路径（作为独立 issue 跟踪）
```

**结论**: faithful（10 项中 9 项完整实施，第 10 项作为后续通知任务）

**RFC Status**: implemented
