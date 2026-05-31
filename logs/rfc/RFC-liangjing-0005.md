# RFC-liangjing-0005 处理日志

**RFC 标题**: build_fts_index.py PN 正则缺少捕获组导致全文索引为空
**Source wiki**: liangjing
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | FTS 索引为空，32 章全部失败 |
| R 根因准确性 | 2/2 | pn_pattern 拼接未包 ()，group(2) 不存在 |
| S 方案正确性 | 2/2 | 一行修复，liangjing 验证 6645 entries |
| I 影响范围   | 2/2 | 影响所有使用 pn_format 的 wiki |
| X 变更风险   | 2/2 | 极低，仅加一对括号 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确，一行修复已验证
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/220

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `pn_re` 正则 `pn_pattern` 包裹捕获组 | ✅ | `^\[(` + pn_pattern + `)\]\s*(.*)` |
| 2 | docstring 同步更新 | ✅ | 澄清不含捕获组，由调用方包裹 |

**Commits**:
- `7759c95`: implement RFC-liangjing-0005

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
