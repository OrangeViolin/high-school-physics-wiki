# RFC-investor-0009: BIOS.spec 补充语料校对终稿命名约定

- **来源 wiki**: investor
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/104

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | BIOS.spec.md 语料流水线无终止文件约定，Phase 3 只能靠猜测确定导入源；invest518 实践中多个候选文件并存，下游无明确入口 |
| R 根因准确性 | 2/2 | 各阶段基因只定义自己的输出，无统一"出口文件"命名约定，Phase 3 前置检查也未要求校对完成的信号文件 |
| S 方案正确性 | 2/2 | doc_final.md 作为唯一承诺文件，语义清晰，cp 操作无破坏性，Phase 3-A 前置检查易于验证 |
| I 影响范围   | 2/2 | 影响所有 wiki 的语料处理流水线，建立跨项目统一约定，防止 Phase 3 提前启动 |
| X 变更风险   | 2/2 | 纯追加：新增约定节 + 修改 Phase 3-A 的前置检查文字，不改变任何执行逻辑，极低风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实、方案清晰、无破坏性风险，直接 accept。
**规范预检**: OK — 修改 BIOS.spec.md，路径/格式符合项目规范。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/104
