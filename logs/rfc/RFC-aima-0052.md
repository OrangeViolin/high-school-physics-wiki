# RFC-aima-0052 处理日志

**RFC 标题**: Establish label-form wikilink convention for English wikis
**Source wiki**: aima
**创建日期**: 2026-05-18
**GitHub issue**: https://github.com/baojie/memex/issues/70

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | turing-test 页实际使用 `[[alan-turing]]` 可直接定位，影响所有英文 wiki |
| R 根因准确性 | 2/2 | 正确定位为约定缺失而非引擎缺陷，精准引用 build_registry.py line 155 |
| S 方案正确性 | 2/2 | A–F 六点清晰可操作，引擎零改动 |
| I 影响范围   | 1/2 | 目前仅 AIMA 一个英文 wiki，通过 BIOS.spec.md 影响未来所有英文 wiki |
| X 变更风险   | 2/2 | 只更新规范文档，不改引擎，完全可回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题清晰，根因准确，方案简洁（零代码改动），在 BIOS.spec.md 建立约定即可。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/70

---

## ADM2 实施（2026-05-18）

**变更文件**：`BIOS.spec.md`

- Phase 8 质量表：将「Wikilink」行拆为「Wikilink 目标」和「Wikilink 形式」两行
- 「Wikilink 形式」行：WIKI_LANG=en 用 label 形式 `[[Alan Turing]]`，章节页例外用 slug/id；WIKI_LANG=zh 直接用 id 形式

**Commit**: `1ca86381244cd524a179c91e74495af08cac85bd`

---

## ADM3 Review（2026-05-18）

**结论**: faithful（memex 范围内）

| 项目 | 状态 |
|------|------|
| A/D/E. BIOS.spec.md Phase 8 质量表补行 | ✅ 实施 |
| C. aliases 不重复 label | ✅ RFC 已记录，无文件改动 |
| B. AIMA LAW.md label 唯一性 | — aima 范围，待用户补做 |
| F. pilot 页 wikilink 修正 | — aima 范围，待用户补做 |

**RFC status** → `implemented`
