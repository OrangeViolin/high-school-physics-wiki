# RFC-aima-0026 处理日志

**RFC 标题**: [aima] RFC-0026: markdown-it 渲染前将制表符替换为 &emsp;
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现，TOC 缩进问题，渲染链路完整文档化 |
| R 根因准确性 | 2/2 | 精准定位：markdown-it 传递 `\t` → 浏览器 HTML whitespace 折叠 |
| S 方案正确性 | 2/2 | 一行替换，位置选在 wikilink 保护后、render 前，无副作用 |
| I 影响范围 | 2/2 | 影响所有 wiki（共享引擎 parser.js） |
| X 变更风险 | 2/2 | 低风险，纯展示层变化，代码块内 tab 不受影响，易回滚 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案简洁零副作用、影响面广而风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/27

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | parser.js parseMarkdown() 插入 tab→`&emsp;` 替换 | ✅ | protectWikilinks() 后、core.md.render() 前 |

**Commits**:
- 7532122: implement RFC-aima-0026: markdown-it 渲染前将制表符替换为 &emsp;

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
