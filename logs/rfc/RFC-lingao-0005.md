# RFC-lingao-0005: 全文索引构建支持按 wiki 自定义 PN 规则

- **Status**: accepted-modified
- **Date**: 2026-05-28
- **Issue**: https://github.com/baojie/memex/issues/208
- **Source wiki**: lingao
- **Target**: memex 的 SRH1-build-fts-index 技能与 `wiki/scripts/build_fts_index.py`

## ADM1 评审（2026-05-28）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题明确。`build_fts_index.py:89` 硬编码 `(?:P\d{2}|\d{3,4})-\d{3,4}`，不支持 lingao 的 `pn_prefix-ppp` 格式 |
| R 根因准确性 | 2/2 | 根因精准——PN 匹配逻辑与 PRE7 一样硬编码，未抽象为可配置参数 |
| S 方案正确性 | 1/2 | 方向正确，但两个问题：① LAW.md 配置违反项目规范（配置应放 `local/config/`）；② f-string 模板用于生成 PN（PRE7）可工作，但 FTS 需要**解析** PN，需建立模板→正则的映射规则 |
| I 影响范围 | 1/2 | 直接影响 lingao；其余 wiki 默认行为不变 |
| X 变更风险 | 2/2 | 低风险。可选参数、默认行为不变 |
| **总分** | **8/10** | |

**决策**: accept-modified
**理由**: 方向正确，需调整配置源和解析方案。
**规范预检**: 需注意 — LAW.md 不适合放配置，应使用 `local/config/srh1.config.json`
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/208
