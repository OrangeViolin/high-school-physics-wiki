# RFC-aima-0077 处理日志

**RFC 标题**: edit_page.py MAX_PARA_LEN 改为语言感知配置
**Source wiki**: aima
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 硬编码 200 字符，英文 wiki 1,231 处超限 |
| R 根因准确性 | 2/2 | MAX_PARA_LEN = 200 单一值无语言区分 |
| S 方案正确性 | 2/2 | 方案 A 语言感知阈值，利用已有 _detect_lang() |
| I 影响范围 | 2/2 | 单文件常量 |
| X 变更风险 | 2/2 | 阈值提升，假阳性减少，零风险 |
| **总分** | **10/10** | |

**决策**: accept（方案 A：语言感知阈值）

**GitHub issue**: https://github.com/baojie/memex/issues/187

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | MAX_PARA_LEN 语言感知 | ✅ | 400 if en else 200，利用已有 _detect_lang() |

**变更文件**：
- `wiki/scripts/edit_page.py`：MAX_PARA_LEN 硬编码 → 语言感知

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
