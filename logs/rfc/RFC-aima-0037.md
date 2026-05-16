# RFC-aima-0037: memex 共享脚本 glob → rglob 适配分桶结构

- **Source wiki**: aima
- **Created**: 2026-05-17
- **GitHub issue**: https://github.com/baojie/memex/issues/48

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 3 处明确指定，全面扫描发现 20+ 处同类问题，分桶后确实返回空集 |
| R 根因准确性 | 2/2 | glob("*.md") 不递归，分桶后失效，根因精准 |
| S 方案正确性 | 2/2 | rglob 在平铺目录下与 glob 完全等价，零副作用 |
| I 影响范围   | 2/2 | 所有将来做分桶改造的 wiki 均受益，覆盖 memex 共享脚本库 |
| X 变更风险   | 2/2 | 平铺目录下行为无变化，纯机械替换无逻辑改动 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题具体可复现，修复方式安全无副作用，影响所有分桶 wiki，零回滚风险。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/48
