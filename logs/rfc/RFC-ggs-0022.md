# RFC-ggs-0022 处理日志

**RFC 标题**: [ggs] RFC-ggs-0022: NEW1/enrich 须每句有据，禁止脱离原文编造内容
**Source wiki**: ggs
**创建日期**: 2026-05-25

---

## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | LLM 编造内容是真实且普遍的问题，PN 与内容不匹配等具体案例有说服力 |
| R 根因准确性 | 2/2 | 准确定位"仅禁止捏造引用，未要求每句断言有出处"的规则空白 |
| S 方案正确性 | 2/2 | 对 4 个文件逐一指定修改位置和内容，"每句有据"铁律清晰可执行 |
| I 影响范围 | 2/2 | 影响所有使用 NEW1/enrich 的 wiki，但仅 prompt 层加强约束 |
| X 变更风险 | 2/2 | 仅增加约束不删除既有功能，易验证易回滚 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实、根因精确、方案覆盖完整、低风险。

**GitHub issue**: https://github.com/baojie/memex/issues/158

---

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | NEW1-create-page.md Step 3 增加"每句有据"规则 | ✅ | Step 3 开头插入铁律 block |
| 2 | NEW1-create-page.md 后置检查强化验证 | ✅ | 改为逐句验证 + [citation needed] |
| 3 | enrich/SKILL.md 原文引用节扩展到全文 + 禁止事项 | ✅ | 替换为全文依据规则 + 新增禁止项 |
| 4 | RCH1-enrich-page.md 后置检查增加"每句有据" | ✅ | 增加 checkbox 校验项 |
| 5 | RCH2-enrich-quality.md Step 3 增加约束 + 后置检查 | ✅ | Step 3 后插入铁律 + 后置检查 checkbox |

**Commits**:
- `4f3f5e1`: feat(NEW1/enrich): 增加"每句有据"铁律——禁止脱离原文编造内容

---

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 无——RFC 要求的 4 文件 5 项修改全部精确实施
**Issue 关闭**: 是（#158 closed）
**RFC Status 更新**: implemented
**RFC Status 更新**: 
