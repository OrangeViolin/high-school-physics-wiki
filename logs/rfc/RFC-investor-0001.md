# RFC-investor-0001 日志

**RFC ID**: RFC-investor-0001
**标题**: build_fts_index.py 输出路径重复导致 fts-index.json 落错位置
**来源 Wiki**: investor
**创建日期**: 2026-05-20
**GitHub Issue**: https://github.com/baojie/memex/issues/93

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | bug 已实地确认，`investor/docs/wiki/docs/wiki/data/fts-index.json` 实际存在 |
| R 根因准确性 | 1/2 | 方向正确（路径重复拼接），但未精确定位：实为 daemon 传入 `"docs/wiki"` 而非 wiki 项目根 |
| S 方案正确性 | 2/2 | 四项修复均正确可行，daemon 参数改为 `"."` 最简洁 |
| I 影响范围   | 1/2 | 当前仅影响 investor wiki |
| X 变更风险   | 2/2 | daemon 参数一行修改，易验证易回滚 |
| **总分**     | **8/10** | |

**决策**: accept ✅
**理由**: bug 已实地确认，修复方案正确，风险低。实施时按 daemon 参数修正，同时处理 .gitignore 和多余目录。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/93

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 修正路径拼接 | ✅ | `wiki-daemon.sh` 参数从 `"$PUBLIC_DIR"` 改为 `"."` |
| 2 | 将路径加入 `.gitignore` | ⚠️ 已存在 | `.gitignore` 已包含 `docs/wiki/data/`，跳过 |
| 3 | 删除误生成的多余目录 | ✅ | 已删除 `docs/wiki/docs/`（未跟踪，直接删除） |

**Commits**:
- `b53442eb9b831460485b98c5b691905095c3deef`: fix(daemon): 修复 build_fts_index.py 路径重复拼接 bug

---

## ADM3 Review（2026-05-20）

**结论**: faithful ✅
**差异说明**: 无（.gitignore 已存在，标记跳过符合规范）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
