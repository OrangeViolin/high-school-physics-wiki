# RFC-ggs-0018 处理日志

**RFC 标题**: BIRTH.spec.md Phase 5-B 须显式约束 chapter_map.json 输出格式
**Source wiki**: ggs
**创建日期**: 2026-05-25

---

## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题明确——chapter_map.json 格式与 pn-citation 插件消费格式相反，导致 PN 引注静默退化 |
| R 根因准确性 | 2/2 | 根因精准——Phase 5-B 只定义产物未定义接口契约，实现端与消费端存在隐式约定 |
| S 方案正确性 | 2/2 | 方案简洁——格式规范注释 + 内联验证脚本 + 执行顺序调整；注：item 3 本地脚本已正确 |
| I 影响范围   | 1/2 | 主要影响 ggs（实际遭遇 bug）；BIRTH.spec.md 改进通用但约束专用于 chapter_map |
| X 变更风险   | 2/2 | 低风险——纯增量修改，验证脚本可在出错时中止 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题明确、根因精准、方案简洁低风险。BIRTH.spec.md 增加格式约束可防同类问题再现。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/154

---

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIRTH.spec.md Phase 5-B 格式规范注释 | ✅ | "确认 data/chapter_map.json 格式正确"步骤，含 JSON 示例 + 禁止警告 |
| 2 | BIRTH.spec.md Phase 5-B 内联验证脚本 | ✅ | Python 验证脚本，检查 value 为 str 类型，失败则中止 |
| 3 | ggs assign_nnn_prefix.py 格式修正 | ✅ | 经审阅，build_chapter_map() 已输出 nnn→page_id，无需修改 |

**Commits**:
- `60d1404`: feat(BIRTH): RFC-ggs-0018 Phase 5-B 增加 chapter_map.json 格式约束

---

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 无——所有要求均完整实施。Item 3 本地脚本已为正确格式。
**Issue 关闭**: 是（#154 closed）
**RFC Status 更新**: implemented

---

