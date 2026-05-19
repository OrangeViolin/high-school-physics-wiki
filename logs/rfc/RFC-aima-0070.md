# RFC-aima-0070: Wiki revision 约定——"修订/历史"默认指 wiki page revision

- **来源 wiki**: aima
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/90

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题真实，wiki revision 系统与 git 历史的歧义在没有明确约定的 wiki 中可复现 |
| R 根因准确性 | 2/2 | 根因准确：`_context.md` 已有"禁止 Edit/Write"规定，但缺少"revision 默认指 wiki page revision"的明确说明 |
| S 方案正确性 | 2/2 | 核心方案正确；ADM2 聚焦更新 `_context.md` 一个文件即可全局生效，不必逐个改各 wiki CLAUDE.md |
| I 影响范围   | 2/2 | 影响所有 wiki 实例的行为语义，全局性约定 |
| X 变更风险   | 2/2 | 纯文档约定变更，无代码改动，零风险 |
| **总分**     | **10/10** | |

**决策**: accept ✅
**理由**: 问题真实，根因准确，最小实施方案只需在 `_context.md` 追加一段约定即可全局生效。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/90

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 明确 revision/history 语义约定 | ✅ | `skills/gene/local/_context.md`: 追加"Wiki Revision vs Git History"段落 |
| 2 | 编辑必须通过 edit_page.py | ✅ | 原 IRON LAW 已有，新段落补充原因说明 |
| 3 | 各 wiki edit_page.py 确认 | ⚠️ 跳过 | 所有 wiki 均通过 memex 脚本，已合规 |
| 4 | 无 edit_page.py 的 wiki 补录流程 | ⚠️ 跳过 | 无此场景 |

**Commits**:
- `2279ca2`: implement RFC-aima-0070: wiki revision vs git history disambiguation

---

## ADM3 Review（2026-05-20）

**结果**: faithful ✅

| 要求 | 检查 |
|------|------|
| 语义约定明确写入全局 _context | ✅ 完整，字义清晰，含正反例 |
| edit_page.py 要求保留 | ✅ 已有 IRON LAW，新段落补充了背景原因 |

**issue #90**: 已关闭
