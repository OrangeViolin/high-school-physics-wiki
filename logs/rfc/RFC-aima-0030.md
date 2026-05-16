# RFC-aima-0030 处理日志

**RFC 标题**: math 插件 onBeforeRender — 先保护代码 span/block，再提取数学
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 可稳定复现（Chapter-9 PN 009-164），影响所有代码 span |
| R 根因准确性 | 2/2 | 定位精准：正则无法区分 raw markdown 中的代码 vs 数学公式 |
| S 方案正确性 | 2/2 | 标准占位符方案，顺序正确 |
| I 影响范围   | 1/2 | 限 math 插件，受益 aima 及使用类似语法的 wiki |
| X 变更风险   | 1/2 | 低风险，内联代码 regex 边缘 case 需验证 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: bug 明确，方案成熟；边缘情况 ADM2 验证即可。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/34

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | onBeforeRender 前置 fenced code block 保护 | ✅ | 正则同 RFC，占位符方案 |
| 2 | onBeforeRender 前置 inline code span 保护 | ✅ | 正则同 RFC，占位符方案 |
| 3 | 数学提取 4 个 regex 保持不变 | ✅ | 未修改 |
| 4 | 数学提取后立即还原代码占位符 | ✅ | 位置正确，在 _mathStores.set 之前 |

**Commits**:
- e03783f: implement RFC-aima-0030

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
