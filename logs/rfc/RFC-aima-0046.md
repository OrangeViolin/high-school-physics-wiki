# RFC-aima-0046 处理日志

**RFC 标题**: local/butler/chapter-map.md 必须从 wiki 实例实际结构生成
**Source wiki**: aima
**创建日期**: 2026-05-18

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | chapter-map.md 含错误 ai-history 中文章节，AIMA 实例可直接复现，影响所有 butler 日志 |
| R 根因准确性 | 2/2 | 根因准确：生成脚本继承 ai-history 默认值，缺少 $WIKI_ROOT 感知 |
| S 方案正确性 | 2/2 | Fix1 自动生成脚本 + Fix2 BIOS 明确步骤，方案简洁有效 |
| I 影响范围   | 2/2 | 新脚本对所有 wiki 通用，新建跨 wiki 通用流程 |
| X 变更风险   | 2/2 | chapter-map 为独立文件，不影响页面内容，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实、根因清晰、方案低风险且可泛化至所有 wiki 实例。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/64
