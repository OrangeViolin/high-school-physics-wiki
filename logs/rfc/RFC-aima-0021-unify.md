# RFC-aima-0021-unify 处理日志

**RFC 标题**: 将通用 wiki 脚本统一化到 memex，通过 page_utils 消除同构副本
**Source wiki**: aima
**创建日期**: 2026-05-18
**GitHub issue**: https://github.com/baojie/memex/issues/59

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 11 个脚本同构重复，有具体 incident（fence protection 分叉） |
| R 根因准确性 | 2/2 | 脚本硬编码路径常量、缺乏统一路径发现机制，定位精准 |
| S 方案正确性 | 2/2 | 复用现有 page_utils 基础设施，argparse fallback 保持向后兼容 |
| I 影响范围   | 2/2 | 影响所有 wiki 实例及新 wiki 初始化流程（BIOS.spec.md） |
| X 变更风险   | 1/2 | memex 侧向后兼容；AIMA 脚本删除需与调用方协调更新，属中等风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 方案直接解决"新 wiki 必须复制脚本"的痛点，充分利用已有 page_utils，风险可控，有明确实施路线图。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/59
