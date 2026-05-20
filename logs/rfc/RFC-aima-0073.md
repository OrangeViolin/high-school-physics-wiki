# RFC-aima-0073: 新增 CHK7 基因 — 维基内容真实性随机抽样核验

- **来源 wiki**: aima
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/110

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | aima wiki 770 页 QUO23 核验后 100 句抽查发现 5-6% 事实偏差，量化数据支撑充分；QUO23 局限性清晰 |
| R 根因准确性 | 2/2 | QUO23 以 pn_source.json 关键词覆盖为判据，无法触及无 PN 的自由句子或引文归因叙述 |
| S 方案正确性 | 2/2 | 采样策略、句子提取算法、4 类标签体系、输出格式均已具体说明；与 QUO23 分工表清晰 |
| I 影响范围   | 2/2 | 纯新增基因文件，无向后兼容问题，所有 wiki 可复用 |
| X 变更风险   | 2/2 | 仅新增文件；半自动模式（需人工参与）保持低风险 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — Target `skills/gene/CHK7-content-truthfulness-sampling.md` 为新建文件。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/110
