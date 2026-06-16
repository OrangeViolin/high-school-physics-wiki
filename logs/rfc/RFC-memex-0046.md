# RFC-memex-0046: 词条建设技能缺少插图引用指引（插图只活在章节页）

- **来源 wiki**: memex
- **创建日期**: 2026-06-16
- **GitHub issue**: https://github.com/baojie/memex/issues/286

---

## ADM1 评审（2026-06-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三技能全文无图片指引已确认，问题可复现 |
| R 根因准确性 | 2/2 | 根因精准：技能文件无图片嵌入步骤 |
| S 方案正确性 | 1/2 | 降级设计合理，但当前图片基础设施全空（docs/wiki/images/ 0 文件，images.json 不存在，RFC-0041–0045 全部 open），实施后图片步骤均走降级路径 |
| I 影响范围   | 2/2 | 影响所有使用 chapter-scan/enrich/editor 的 wiki 实例 |
| X 变更风险   | 2/2 | 只改 .md 技能指令文件，纯追加，极易回滚 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案降级设计良好。当前图片基础设施全空不影响 RFC 正确性，是基础设施未就绪的独立问题。实施时路径格式须以 RFC-0044 最终决定为准。
**规范预检**: 需注意——路径格式与 RFC-0044 对齐但 RFC-0044 尚未实施
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/286

## ADM2 实施（2026-06-16）

按 RFC Proposed change 落地，三个技能各加一个轻量、可降级的插图步骤：

| 项 | 文件 | 改动 | 状态 |
|----|------|------|------|
| 1 | .claude/skills/chapter-scan/SKILL.md | 新增「步骤 6 · 查相关插图」：images.json 存在时按章节号筛 ≤3 张候选，路径写入队列注释（`images/` 前缀，RFC-0044）；原步骤 6/7 顺延 | ✓ |
| 2 | .claude/skills/enrich/SKILL.md | 检查清单加「相关插图」项 + 「插图检查与嵌入」节：按 PN/章节邻近查 1–3 张候选，以 `:::image` 块嵌入；images.json 缺失则跳过 | ✓ |
| 3 | .claude/skills/editor/SKILL.md | 新增「检查 G：插图引用有效性」：校验 `:::image` 引用文件存在性与 `images/` 前缀格式，缺失报 🟡 不阻断；并入违规分级表 🟡 行 | ✓ |

**共同约束落地**: 只引用 `docs/wiki/images/` 已有文件、统一 `images/` 前缀（RFC-0044）、每词条 1–3 张、无 images.json 或目录为空时自动降级跳过。

**验证**:
- 三处均为 .md 指令文件纯追加，无 Python 脚本需 py_compile
- 内嵌片段均带 `os.path.exists` / 目录非空 守卫，基础设施未就绪（当前 docs/wiki/images/ 空、images.json 不存在）时静默跳过，符合 RFC P2 降级要求

**注**: 项 1、2 由本 RFC 的前序会话已落地（工作树未提交），本次补齐项 3（editor），三者合并为一次实施提交。

## ADM3 Review（2026-06-16）

逐项对照 RFC Proposed change：

| 项 | 期望 | 结果 |
|----|------|------|
| chapter-scan | 建队列时按章节/PN 邻近查插图，命中路径写队列注释 | ✓ 步骤 6 实现，`images/` 前缀，降级守卫齐备 |
| enrich | 检查清单加「相关插图」，按 PN 查 1–3 张以 `:::image` 嵌入 | ✓ 清单项 + 嵌入节实现，格式与约束符合 |
| editor | 校验 `:::image` 文件存在性与路径格式，缺失报 🟡 不阻断 | ✓ 检查 G + 分级表 🟡 行实现 |
| 共同约束 | 仅本地文件、`images/` 前缀、1–3 张、无基础设施降级 | ✓ 三处均体现 |

**结论**: faithful —— 三技能改动逐项对应 RFC，纯追加、可降级，无范围外改动。
**RFC Status**: implemented
