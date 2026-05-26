# RFC-aima-0078 处理日志

**RFC 标题**: PN 括号格式规范统一（全角 vs 半角）
**Source wiki**: aima
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | pn_patterns 强制全角 vs CHK6 要求半角，英文 wiki 冲突 |
| R 根因准确性 | 2/2 | RE_PN = RE_PN_FULL 无条件全角 |
| S 方案正确性 | 2/2 | 语言感知切换，依赖方引用变量不变 |
| I 影响范围 | 2/2 | 单文件 |
| X 变更风险 | 2/2 | 变量名不变，值依语言切换 |
| **总分** | **10/10** | |

**决策**: accept（方案 A：语言感知切换）

**GitHub issue**: https://github.com/baojie/memex/issues/188

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | RE_PN_HALF 半角正则 | ✅ | 新增 `rf'\({FIRST}-{PP}(?:-{SS})?\)'` |
| 2 | 语言检测函数 | ✅ | `_detect_pn_lang()` 读 WIKI_LANG |
| 3 | RE_PN 语言感知切换 | ✅ | en → 半角，其他 → 全角 |

**变更文件**：
- `wiki/scripts/pn_patterns.py`：RE_PN 语言感知

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
