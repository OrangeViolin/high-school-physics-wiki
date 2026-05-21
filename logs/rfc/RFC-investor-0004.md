# RFC-investor-0004 日志

**RFC ID**: RFC-investor-0004
**标题**: gitignore 模板补充 logs/wiki-server.log
**来源 Wiki**: investor
**创建日期**: 2026-05-20
**GitHub Issue**: https://github.com/baojie/memex/issues/96

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 1/2 | 问题真实，但 investor 已自行修复；模板已有 `*.log` 兜底，紧迫性低 |
| R 根因准确性 | 2/2 | 准确：wiki-daemon 日志路径未同步进模板 |
| S 方案正确性 | 2/2 | 显式条目比通配符更易读，意图更明确，无副作用 |
| I 影响范围   | 1/2 | 影响新建 wiki 及未含 `*.log` 的存量 wiki |
| X 变更风险   | 2/2 | 模板一行追加，零风险 |
| **总分**     | **8/10** | |

**决策**: accept ✅
**理由**: 模板显式说明比通配符更清晰，防止未来精简 .gitignore 时遗漏；investor 本地已有，模板追加后全局一致。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/96

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | `.gitignore.example` 加 `logs/wiki-server.log` | ✅ | 追加在日志区块 |
| 2 | investor `.gitignore` | ⚠️ 已存在 | 第 30 行已有，跳过 |

**Commits**:
- `9e64d6d17e6da72f4e9f78ca5147754f107758cf`: chore(gitignore): 模板显式添加 logs/wiki-server.log

---

## ADM3 Review（2026-05-20）

**结论**: faithful ✅
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
