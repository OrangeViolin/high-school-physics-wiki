# RFC-aima-0024 处理日志

**RFC 标题**: normalize_pandoc_spans 增加图表锚点处理
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 图表标题无锚点 + 交叉引用死链，两类问题都真实存在且影响用户浏览 |
| R 根因准确性 | 2/2 | 准确指出 normalize_xhtml_links 明确跳过 _fig_ / _table_ 锚点，且 caption 位置从未注入锚点 |
| S 方案正确性 | 1/2 | 链接转换（B）方案正确；锚点注入（A）依赖 PN 前缀但 PRE12 运行于 PN 指派前 |
| I 影响范围   | 2/2 | 影响所有包含图表引用的 epub 来源 wiki |
| X 变更风险   | 2/2 | 纯正则替换，幂等，不存在覆盖已有锚点的风险 |
| **总分**     | **9/10** | |

**决策**: accept-modified
**理由**: 核心方案正确但需调整锚点注入不依赖 PN 前缀。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/25

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| A | 图表标题注入锚点 | ✅ | 匹配 bare `^(Figure|Table|...)\d+\.\d+`，不依赖 PN 前缀 |
| B | 图表交叉引用链接转换 | ✅ | `#...xhtml_figX-Y` → `#figure-X-Y`，fig→figure 缩写扩展 |
| C | 跨章节引用 | ✅ | 通过 chapter_map.json 映射为 `[[Page#anchor\|display]]` |

**调整说明**：
- 锚点注入改为匹配 bare `^(Figure|Table|...)\d+\.\d+`（不依赖 PN 前缀），因 PRE12 运行于 PN 指派前
- 新增 `fig`→`figure` 缩写映射（epub 使用 `id="fig1-1"` 但锚点用全称）
- 注入了 `chapter_map.json` 和文件上下文以支持跨章节引用

**Commits**:
- `ddbbc79` (aima): figure/table caption anchors + xhtml ref conversion

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 锚点注入改为不依赖 PN 前缀的匹配方式（ADM1 确认的调整方向）。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
