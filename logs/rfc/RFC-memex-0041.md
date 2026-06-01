# RFC-memex-0041 处理日志

**RFC 标题**: [dskb] build_sentence_index.py 无 --wiki-root 时崩溃（NameError: ROOT）
**Source wiki**: memex（关联 dskb）
**创建日期**: 2026-06-01
**GitHub issue**: https://github.com/baojie/memex/issues/254

---

## ADM1 评审（2026-06-02）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现：line 281 引用未定义变量 `ROOT`，未传 `--wiki-root` 即 NameError |
| R 根因准确性 | 2/2 | 精准：模块 line 30 定义 `WIKI_ROOT = get_wiki_root()`，line 281 误用 `ROOT` |
| S 方案正确性 | 2/2 | `page_utils.get_wiki_root()` 已在 line 28 import，直接调用即为正确修复 |
| I 影响范围 | 1/2 | 仅影响一个脚本，但阻塞 BIRTH.spec Phase 6-A pipeline |
| X 变更风险 | 2/2 | 低风险，单变量名修正，秒级验证可回滚 |

**总分**: 9/10
**决策**: accept
**理由**: 明确 bug，根因精准，修复方案简单安全。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/254

---

## ADM2 实施（2026-06-02）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 修复 `build_sentence_index.py:281` 中 `ROOT` → `get_wiki_root()` | ✅ | line 281 `else ROOT` → `else get_wiki_root()` |

**规范检查**：OK — `get_wiki_root()` 已是模块导入函数，符合路径约定
**安全预检**：OK — 无安全影响

**Commits**:
- `[89e6c06](https://github.com/baojie/memex/commit/89e6c06)`: fix(build_sentence_index): 修复 --wiki-root 缺省时 NameError: ROOT

---

## ADM3 Review（2026-06-02）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
