# RFC-lingao-0001 处理日志

**RFC 标题**: 主页 book card 章节数量限制
**Source wiki**: lingao
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 50+ 章节的 book card 撑长主页，损害浏览体验 |
| R 根因准确性 | 2/2 | 章节列表无截断，直接全部渲染 |
| S 方案正确性 | 2/2 | 限 20 + … + 跳转目录，简洁完整 |
| I 影响范围 | 2/2 | 仅 book card 章节列表渲染 |
| X 变更风险 | 2/2 | 纯新增截断，<20 章节无影响 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 零风险的纯增量 UI 调整。

**GitHub issue**: https://github.com/baojie/memex/issues/184

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 最多展示 20 个 chapter | ✅ | `CHAPTER_LIMIT = 20` + `chapters.length` 截断 |
| 2 | 超出部分用「...」表示 | ✅ | `bc-chap--more` + CSS 样式 |
| 3 | 点击「...」跳转到目录 | ✅ | 链接到本书第一章作为目录入口 |

**变更文件**：
- `wiki/public/plugins/home/index.js`：截断逻辑
- `wiki/public/css/home.css`：`.bc-chap--more` 样式

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
