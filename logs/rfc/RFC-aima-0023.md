# RFC-aima-0023 处理日志

**RFC 标题**: anchor 插件 — wiki 页面内精确锚点定义与渲染
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | heading slug 不稳定 + non-heading 无法链接，两个问题都真实存在 |
| R 根因准确性 | 2/2 | 准确分析了 §slug 机制的两项根本限制：heading 文字依赖 + 位置覆盖不足 |
| S 方案正确性 | 2/2 | `[a:id]` 语法简洁一致；插件实现路径清晰；两脚本算法合理、幂等；PRE12 整合可行 |
| I 影响范围   | 2/2 | 插件全局可用但 opt-in；脚本 aima 专属；PRE12 影响未来 epub wiki |
| X 变更风险   | 2/2 | 插件无副作用；脚本幂等 + dry-run；两套锚点机制共存互不干扰 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 方案完整，与现有 `[p:N]` 风格一致，依赖分析清晰，实施路径明确。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/24

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | plugins/anchor/index.js | ✅ | [a:id] → `<span id="a-{id}">`，onBeforeRender 实现 |
| 2 | plugins.json 注册 anchor 条目 | ✅ | source + dist 同步更新 |
| 3 | build_section_anchor_map.py | ✅ | aima wiki/scripts/，语法验证通过 |
| 4 | inject_section_anchors.py | ✅ | aima wiki/scripts/，幂等，dry-run 支持 |
| 5 | BIOS.spec.md PRE12 更新 | ✅ | 新增两步于 normalize_page_links 之后 |

**Commits**:
- `4e1c4ba`: anchor 插件 — 页内精确锚点
- `cad2a1e` (aima): section anchor map builder + injector

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
