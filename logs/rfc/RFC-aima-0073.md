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

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | CHK7 基因文件新建 | ✅ | `skills/gene/CHK7-content-truthfulness-sampling.md` |
| 2 | 类型加权随机采样 | ✅ | `weighted_sample_pages()`，非人物页权重 3x |
| 3 | 句子提取算法 | ✅ | 剥离 frontmatter/markdown，<30 字符过滤，列表项跳过，PN 提示追踪 |
| 4 | 4 类评估标签体系 | ✅ | correct / minor_inaccuracy / hallucination / fragment |
| 5 | hallucination 率公式 | ✅ | (minor_inaccuracy + hallucination) / (total - fragment) |
| 6 | 报告模板 | ✅ | 总体指标 + 类型分布 + 高风险页面 + P1 修复清单 |
| 7 | LLM 辅助评估 Prompt 框架 | ✅ | JSON 输出格式，置信度 < 0.8 需人工复审 |
| 8 | 与 QUO23 分工对比表 | ✅ | |
| 9 | WU 估算 15/100句 | ✅ | |
| 10 | 日志路径约定 logs/chk7/ | ✅ | |

**Commits**:
- `820abd5`: implement RFC-aima-0073: 新增 CHK7-content-truthfulness-sampling 基因

---

## ADM3 Review（2026-05-21）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
