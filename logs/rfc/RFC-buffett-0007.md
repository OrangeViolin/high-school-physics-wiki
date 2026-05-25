# RFC-buffett-0007 处理日志

**RFC 标题**: build_sentence_index.py PARA_RE 不支持卷号扩展 PN 格式（VV-NNN-PPP）
**Source wiki**: buffett
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | buffett 141 章 67,820 PN → 0 句子单元，数据明确 |
| R 根因准确性 | 2/2 | NNN 部分 `\d{1,4}` 在 `BH-013-001` 的第二个 `-` 处匹配失败 |
| S 方案正确性 | 2/2 | 三段式优先 + 两段式回退，刚好解决问题且向后兼容 |
| I 影响范围 | 2/2 | 仅 `build_sentence_index.py` 一行正则变更 |
| X 变更风险 | 2/2 | alternation 中三段式更具体，两段式保持不变，零风险 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 单文件零风险正则扩展，解决 buffett 卷号 PN 无法索引的阻塞问题。

**GitHub issue**: https://github.com/baojie/memex/issues/179
