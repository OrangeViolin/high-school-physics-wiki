# RFC-memex-0032 处理日志

**RFC 标题**: SCN23 entity-type-survey 实践反馈与改进
**Source wiki**: memex
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 8 个问题均有三个 wiki 的实践数据支撑 |
| R 根因准确性 | 2/2 | 四根因精准——格式放宽、回补缺失、脚本未测试、完成条件未闭环 |
| S 方案正确性 | 2/2 | 覆盖输出路径/格式标准化/回补机制/拆分模式/采样脚本/完成条件 |
| I 影响范围 | 2/2 | 仅影响 `skills/gene/SCN23-entity-type-survey.md` 单文件 |
| X 变更风险 | 2/2 | 纯增量改良，不改现有行为 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 实践驱动的全面改进，零风险增量变更。

**GitHub issue**: https://github.com/baojie/memex/issues/180

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 输出路径修正 `local/` → `logs/butler/` | ✅ | 全部 5 处替换 |
| 2 | 标准化输出格式（强制表格模板） | ✅ | 含 priority 列的三节模板 + 去除非标准节 |
| 3 | 跨项目参考表回补（2-A/2-D/2-E/2-F） | ✅ | misc, algorithm, model, dataset, species, metric, strategy, company, index |
| 4 | 3-A 类型拆分策略记录 | ✅ | concept 拆分 + algorithm vs model 区分指南 |
| 5 | misc 兜底类型到 2-A | ✅ | 包含在 #3 中 |
| 6 | Schema Template Status 节 + 完成条件 | ✅ | 输出模板 + 3 项新增完成条件 |
| 7 | 优先级三因素矩阵 | ✅ | 40%/35%/25% 权重 + ≥8=P1/≥5=P2/<5=P3 |
| 8 | Python 采样脚本替换 | ✅ | `find|xargs grep` → `Path.rglob` |

**变更文件**：
- `skills/gene/SCN23-entity-type-survey.md`：全部 8 项变更

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
