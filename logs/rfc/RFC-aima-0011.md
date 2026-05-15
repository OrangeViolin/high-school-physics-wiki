# RFC-aima-0011 处理日志

**RFC 标题**: 脚注段落应赋 PN — assign_pn.py skip 规则有误
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | AIMA 16条学术脚注被跳过；data-pn.md §2 无脚注行；PRE7 缺明确说明 |
| R 根因准确性 | 2/2 | PRE7 针对红楼梦设计（编辑注释），在 AIMA 学术脚注场景未经适配 |
| S 方案正确性 | 2/2 | memex 侧纯文档补充；aima 重赋号属 wiki 本地责任，分层正确 |
| I 影响范围   | 2/2 | 所有含学术脚注的 wiki 受影响；AIMA 全量赋号被阻塞 |
| X 变更风险   | 2/2 | memex 侧纯文档变更 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 规则错误会影响所有引用脚注的场景，修复代价极低，必须在全量赋号前完成。
**GitHub issue**: https://github.com/baojie/memex/issues/11

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | data-pn.md §2 脚注定义行改为"是" | ✅ | 含 LAW.md 豁免机制说明 |
| 2 | PRE7 补充脚注定义处理说明节 | ✅ | 明确"不得跳过"，注明 convert_footnotes() 与此无关 |

**Commits**:
- `82c6123...`（memex）: docs: 实施 RFC-aima-0011

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented

