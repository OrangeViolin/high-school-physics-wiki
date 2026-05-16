# RFC-aima-0020 处理日志

**RFC 标题**: math-backslash 插件融合进 math 插件
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `$...$` 中 `\\` 被 markdown-it 转义是已知痛点，已在 aima 触发 |
| R 根因准确性 | 2/2 | 非行首 `$` 公式被 markdown-it 视为内联 HTML 并转义是准确定位 |
| S 方案正确性 | 2/2 | 简短 regex 替换，已在 aima 的 math-backslash 插件的 onBeforeRender 中验证 |
| I 影响范围   | 2/2 | 影响所有使用 math 插件的 wiki |
| X 变更风险   | 2/2 | 纯正则替换，幂等，已在 aima 验证 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 修复已在 aima 充分验证，直接融入 math 插件减少额外依赖。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/20
