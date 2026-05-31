# RFC-liangjing-0001 处理日志

**RFC 标题**: 章节导入后 PN 赋号前需检查段落间空行
**Source wiki**: liangjing
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | epub 转换段落间只有单个 \n，liangjing 32 章渲染时段落黏连 |
| R 根因准确性 | 2/2 | 精准：输出单 \n 而非 Markdown 双 \n，BIRTH 缺少此步骤 |
| S 方案正确性 | 2/2 | 通用脚本 + BIRTH.spec.md 流水线，供所有 epub 来源 wiki 复用 |
| I 影响范围   | 1/2 | 影响所有 epub 来源子 wiki |
| X 变更风险   | 2/2 | 低风险，脚本幂等，BIRTH.spec.md 仅新增 check 项 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 问题明确常见，方案通用可复用，新增脚本幂等安全
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/216

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 `normalize_paragraph_spacing.py` | ✅ | 幂等，支持 --dry-run/$WIKI_ROOT/--dir |
| 2 | BIRTH.spec.md 新增段落间距规范化步骤 | ✅ | Phase 4-A epub 流水线末尾 |

**Commits**:
- `ab79f59`: implement RFC-liangjing-0001

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
