# RFC-shengjing-0002 处理日志

**RFC 标题**: 支持扩展的 PN 格式
**Source wiki**: shengjing
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 实体类型无 PN 引用，Phase 7+ 阻塞 |
| R 根因准确性 | 2/2 | PN 系统仅设计为段落编号 |
| S 方案正确性 | 2/2 | 实体类型前缀机制，零冲突 |
| I 影响范围 | 2/2 | memex + shengjing，分阶段实施 |
| X 变更风险 | 2/2 | 字母 slug vs 数字段落，天然隔离 |
| **总分** | **10/10** | |

**决策**: accept

**GitHub issue**: https://github.com/baojie/memex/issues/194

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | pn_patterns.py 实体 PN 正则 | ✅ | ENTITY_ANCHOR_RE / ENTITY_CITE_RE / ENTITY_CITE_HALF_RE |
| 2 | 宪法 §7 追加实体 PN 说明 | ✅ | 7.1 新增实体 PN 扩展格式子节 |
| 3 | build_fts_index.py 适配 | ⏳ | Phase 2（shengjing 本地） |
| 4 | shengjing LAW.md PN 编号方案 | ⏳ | Phase 2（shengjing 本地） |
| 5 | shengjing _context.md 更新 | ⏳ | Phase 2（shengjing 本地） |
| 6 | 实体页试点 | ⏳ | Phase 3 |

**变更文件**（Phase 1 — memex 共享基础设施）：
- `wiki/scripts/pn_patterns.py`
- `CONSTITUTION.md`

---

## ADM3 Review（2026-05-26）

**结论**: partial（Phase 1 memex 共享基础设施完成，Phase 2/3 shengjing 本地项待后续实施）
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: partial-implemented

**Commits**:
- baojie/memex@3d15555: feat(pn_patterns): 新增实体 PN 格式（P/C/L/E 前缀）
