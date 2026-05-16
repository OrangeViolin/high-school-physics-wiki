# RFC-aima-0029 处理日志

**RFC 标题**: math 插件 — 用占位符保护数学内容不经过 markdown-it
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 有具体 PN 位置和渲染结果，本地已验证 decodeHTMLEntities 有效 |
| R 根因准确性 | 2/2 | 三步管线分析准确：parser.js 包 span → markdown-it 转义 & → KaTeX 收到 &amp; |
| S 方案正确性 | 1/2 | 占位符方案正确；RFC 将实现位置说成 core.js，实际是 parser.js；store 传递标注"概念示意" |
| I 影响范围   | 2/2 | 所有含 & 的 LaTeX 环境受影响，修复后所有 wiki 受益 |
| X 变更风险   | 1/2 | 需移除 parser.js 核心代码并与 math-array 交互顺序配合，中等风险 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 根因准确，占位符方案是最完整解，8/10 直接 accept；parser.js 路径偏差由 ADM2 修正。
**规范预检**: 需注意 — RFC 写 core.js，实际目标文件是 parser.js，ADM2 按实际修正
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/32
