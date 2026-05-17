# RFC-aima-0047 日志

**RFC ID**: RFC-aima-0047
**标题**: Fix settings.json deny rules block read ops; add_page.py/record_revision.py lack bucket support
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/65

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 四个 bug 均已在 aima wiki 实际触发并验证，影响范围广 |
| R 根因准确性 | 2/2 | 根因精准：宽泛 deny 模板、$MEMEX_ROOT 字面量未展开、变量名拼写错误、直接路径拼接 |
| S 方案正确性 | 2/2 | 方案直接对应根因；find_page_file() 在 page_utils 中已存在，可直接调用 |
| I 影响范围   | 2/2 | settings init 影响所有 wiki；cwd bug 影响所有 add_page 调用；分桶影响所有 §15 wiki |
| X 变更风险   | 2/2 | 均为外科手术式修复；aima 已验证 settings 修复；mkdir parents=True 非破坏性；易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 四个 bug 均已明确复现，影响核心基础设施，修复方案保守低风险，直接执行。
**规范预检**: OK
**安全预检**: OK（RFC 本身是修复安全配置漏洞）
**GitHub issue**: https://github.com/baojie/memex/issues/65

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIOS.spec.md Phase 0-C 删除宽泛 deny 规则文档 | ✅ | 已在之前的 commit 中完成（HEAD 中已存在） |
| 2 | init_security.py 展开 $MEMEX_ROOT 为绝对路径 | ✅ | 添加 `_MEMEX = Path(__file__).resolve().parents[2]`，DEFAULT_ALLOW 使用 f-string |
| 3 | add_page.py cwd=ROOT → cwd=WIKI_ROOT | ✅ | 修复 NameError，record_revision.py 子进程可正常运行 |
| 4 | add_page.py 分桶写入 slug[:2] 子目录 | ✅ | 存在性检查改用 find_page_file()；写入路径改为 PAGES/bucket/slug.md |
| 5 | record_revision.py 使用 find_page_file() | ✅ | 导入并使用 find_page_file，支持平铺和分桶两种结构 |

**Commits**:
- `e39c69c`: implement RFC-aima-0047: fix settings deny/allow rules; add_page bucket support

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: 无；所有 RFC 要求条目均已实施，其中 Item 1 在之前的提交中已完成
**Issue 关闭**: 是
**RFC Status 更新**: implemented
