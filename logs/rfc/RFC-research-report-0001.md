# RFC-research-report-0001: 登记本地调试端口 5500

- **来源 wiki**: research-report（煤炭行业研究报告）
- **RFC 文件**: ref/rfc/rfc-research-report-0001-register-port-5500.md（research-report wiki 本地）
- **GitHub issue**: https://github.com/baojie/memex/issues/274
- **创建日期**: 2026-06-10

## ADM1 评审（2026-06-10）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 新建 wiki BIRTH Phase 1-A 确需登记本地调试端口；CONSTITUTION §0.5 禁子 wiki 直写中央表，需求真实明确 |
| R 根因准确性 | 2/2 | 根因准确——需在中央表登记稳定、不冲突的端口，避免未来多 wiki 并行调试冲突 |
| S 方案正确性 | 2/2 | 在已分配表追加一行，遵循既有「领域纪念数字」体例；5500 全表零命中，确未占用 |
| I 影响范围   | 1/2 | 单 wiki 范畴（research-report）+ 中央协调表，与 investor-0001/security-analysis-0001 同档 |
| X 变更风险   | 2/2 | 文档级单行追加，无代码、无回归，易回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 需求真实、根因准确、方案遵循既有体例，端口 5500 经全表复检零命中确未占用，文档级低风险。
**规范预检**: OK（正是走 RFC 流程由 memex 维护者合入，合 §0.5）
**安全预检**: OK（备注：5500 在外部有 VNC listen-mode / Hotline 关联，但不在本项目端口参考表内，本地静态预览场景风险可忽略，不扣分）
**GitHub issue**: https://github.com/baojie/memex/issues/274

**注**: RFC 文件 Status 原为 `submitted`（research-report wiki /rfc 的待评审变体，语义等同 `proposed`），ADM1 评审中规范化为 `accepted`。

## ADM2 实施（2026-06-10）

按 RFC Proposed change 落地：

| 项 | 文件 | 改动 | 状态 |
|----|------|------|------|
| 1 | ref/spec/sys-ports.md | 「已分配」表按端口升序插入 `5500 | research-report | 秦皇岛港 Q5500 动力煤基准热值…`（位于 5247/shiji-kb 与 7200/investor 之间） | ✓ |

**注**: 实施基于最新 `origin/main` 的 sys-ports.md（已含 14+ 条按端口排序的登记，commit 149a71b）；feat 分支工作树中的 sys-ports.md 为旧版，本次未使用。

**验证**:
- 全表 `grep 5500` 零命中后插入，插入后保持端口升序
- 文档级变更，无脚本需 py_compile

## ADM3 Review（2026-06-10）

逐项对照 RFC Proposed change：

| 项 | 期望 | 结果 |
|----|------|------|
| 1 | sys-ports.md 已分配表追加 `5500 | research-report | …` | ✓ 已追加，按端口升序位于 5247 与 7200 之间 |

**结论**: faithful —— 仅追加 RFC 指定一行，保持升序，无范围外改动。
**RFC Status**: implemented
**Commit**: ffc3fa4（memex main）
**Issue**: #274 已关闭（completed）
