# RFC-ggs-0029 处理日志

**RFC 标题**: toc 插件支持 h1-h4 多级标题 + 层级缩进
**Source wiki**: ggs
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 5 处硬编码限制精准定位，h4 及以上无法导航 |
| R 根因准确性 | 2/2 | 精确到具体行号：选择器、映射、栈算法、渲染、CSS |
| S 方案正确性 | 2/2 | 多级栈 + 递归渲染是标准方案，可逐步实施 |
| I 影响范围 | 2/2 | 仅 toc/index.js + sidebar.css |
| X 变更风险 | 2/2 | 纯增量改动，侧栏布局不变 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 5 处硬编码精准定位，方案标准零风险。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/175

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 选择器扩大 | ✅ | h2, h3 → h2, h3, h4 |
| 2 | level 映射加 H4 | ✅ | levelMap = { H2: 2, H3: 3, H4: 4 } |
| 3 | 多级栈算法 | ✅ | while 弹栈直到找到更低级别父节点 |
| 4 | 递归 renderTree() | ✅ | renderTree(nodes, level) 支持任意深度 |
| 5 | CSS .toc-h4 | ✅ | font-size .8em, padding-left 1.6em |

**变更文件**：
- `wiki/public/plugins/toc/index.js`：选择器 + level 映射 + 树算法 + 渲染全部重构
- `wiki/public/css/sidebar.css`：追加 `.toc-h4` 样式

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
