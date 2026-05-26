---
id: RFC-aima-0080
title: 新增 ADM6-rfc-submission-audit 基因 — RFC 提交状态批量核验
source_wiki: aima
created: 2026-05-26
---

## ADM1 评审（2026-05-27）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现。各 wiki ref/rfc/ 有大量 RFC 文件，人工核对易出错（查错仓库、正则不完整、忽略已关闭 issue）。最近 RFC 处理流程中确实需人工查找 issue |
| R 根因准确性 | 2/2 | 清晰：缺乏标准化核验流程，人工核对依赖记忆和手动搜索，无自动化工具 |
| S 方案正确性 | 2/2 | 五步流程设计完整，覆盖所有已知坑点（--state all、标题前缀过滤、差集输出）。新增只读基因，不修改文件，安全无副作用 |
| I 影响范围 | 2/2 | 影响所有子 wiki（aima、ggs、shengjing、shiji-kb 等），统一 RFC 提交流程核验环节 |
| X 变更风险 | 2/2 | 低风险。只读基因，不修改任何文件，不影响现有工作流 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实，方案简洁完整，覆盖了实际核验中遇到的所有踩坑点

**规范预检**: OK — 路径、命名均合规，不涉及宪法修改
**安全预检**: OK — 只读操作，无安全风险
**GitHub issue**: https://github.com/baojie/memex/issues/196

## ADM2 实施（2026-05-27）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 `skills/gene/ADM6-rfc-submission-audit.md` | ✅ | 五步流程完整实现 |
| 2 | 更新 _README.md / _USAGE.md | ✅ | ADM 组增至 6 基因 |

**Commits**:
- `bf6c246`: implement RFC-AIMA-0080: 新增 ADM6-rfc-submission-audit 基因

## ADM3 Review（2026-05-27）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
