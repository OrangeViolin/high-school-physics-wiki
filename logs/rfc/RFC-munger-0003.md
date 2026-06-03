# RFC-munger-0003 处理日志

**RFC 标题**: Hero 设计 Gene
**Source wiki**: munger
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-04）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现。每个有自定义 Hero 的 wiki 都需要手写 Canvas 代码，概念节点位置/连线/颜色全部硬编码，更换书需手动调 JS |
| R 根因准确性 | 2/2 | 根因精准：Hero 插件设计为通用背景机制，缺乏数据驱动的 Hero 抽象层 |
| S 方案正确性 | 2/2 | Gene + trait 架构合理，基因引擎 + 渲染器解耦，支持主题色变量，trait 可扩展至任意 wiki |
| I 影响范围   | 2/2 | 影响所有使用自定义 Hero 的 wiki，新建 wiki 也可直接复用 |
| X 变更风险   | 2/2 | 新增文件，不修改现有 engine/infrastructure，各 wiki 逐步迁移 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确、架构设计合理、影响面广。作为 memex 级别的 Hero Gene 系统，所有 wiki 均可受益。

**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/262
