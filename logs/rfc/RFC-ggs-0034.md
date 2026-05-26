---
id: RFC-ggs-0034
title: 在 add_page.py / edit_page.py 中增加 PN 引用有效性校验
source_wiki: ggs
created: 2026-05-27
---

## ADM1 评审（2026-05-27）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | GROW 流程中 PN "幻觉引用"频繁出现（013-022 在 3 页面 5 处全错），明确可复现 |
| R 根因准确性 | 2/2 | 写入无校验 + AI 猜测 PN + 缺乏跨页面审计工具，三点独立精准 |
| S 方案正确性 | 2/2 | 分层校验（存在性→关键词）、三级控制（off/warn/strict）、两阶段部署，考虑周全 |
| I 影响范围   | 1/2 | 直接影响 ggs 和 memex 的两个脚本，其他 wiki 间接受益 |
| X 变更风险   | 2/2 | 默认 off 不改变现有行为，低风险可回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实且影响面广，方案分层清晰、风险可控。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/200
**补充说明**: 关键词提取需同时支持中文（字级 n-gram）和英文（词级 token）及混合场景。

## ADM2 实施（2026-05-27）

| 实施项 | 文件 | 状态 |
|-------|------|------|
| 新增 pn_validator.py 模块 | `wiki/scripts/pn_validator.py` | ✅ |
| 修改 add_page.py | `wiki/scripts/add_page.py` | ✅ |
| 修改 edit_page.py | `wiki/scripts/edit_page.py` | ✅ |

## ADM3 Review（2026-05-27）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
