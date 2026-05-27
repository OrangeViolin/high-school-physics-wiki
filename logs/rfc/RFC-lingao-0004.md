# RFC-lingao-0004: PRE7 PN 格式应支持按 wiki 自定义

- **Status**: accepted
- **Date**: 2026-05-28
- **Issue**: https://github.com/baojie/memex/issues/207
- **Source wiki**: lingao
- **Target**: memex 的 PRE7 PN 生成逻辑

## ADM1 评审（2026-05-28）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题明确可复现，PRE7 硬编码 `{chapter_num:03d}-{pn_counter:03d}` 导致 lingao 无法使用，有具体格式对比 |
| R 根因准确性 | 2/2 | 根因精准——PRE7 设计时假设统一 PN 体系，未将格式模板抽象为参数 |
| S 方案正确性 | 2/2 | 新增 `--pn-format` 参数 + f-string 模板是最小侵入改动，默认值保持向后兼容，无需 PRE7 感知 wiki 配置 |
| I 影响范围 | 1/2 | 直接影响 lingao；其余 wiki 默认行为不变无影响；可惠及未来有自定义 PN 格式需求的 wiki |
| X 变更风险 | 2/2 | 低风险。可选参数、默认行为不变、易于测试和回滚 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 方案简洁有效，向后兼容，仅增加一个可选参数即解决 lingao 的核心阻塞。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/207
