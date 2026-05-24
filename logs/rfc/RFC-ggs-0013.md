# RFC-ggs-0013 处理日志

**RFC 标题**: build_chapter_map.py 改为以 pn_prefix 为主键，支持中文数字序号和无数字序号
**Source wiki**: ggs
**创建日期**: 2026-05-24

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | ggs wiki 章节标题含中文数字（第一章等）和无数字序号（后记），int() 直接崩溃，复现路径清晰 |
| R 根因准确性 | 2/2 | extract_sections() 硬编码 int(m.group(1))，从标题推 NNN 而非用 pages.json 的 pn_prefix 权威来源 |
| S 方案正确性 | 2/2 | 方案走增量路线（Plan B → Plan A），字段命名沿用既有约定，无副作用 |
| I 影响范围   | 1/2 | 直接影响 ggs，build_chapter_map.py 共享脚本可惠及其他中文 wiki |
| X 变更风险   | 2/2 | 低风险增量改动，向后兼容，新增字段均为可选，易回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实可复现，根因定位精准，方案走增量演进路线风险低，遵循既有字段命名约定
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/145
