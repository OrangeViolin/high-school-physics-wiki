# RFC-aima-0049 日志

**RFC ID**: RFC-aima-0049
**标题**: Fix: Recent Changes shows page id instead of label
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/67

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | Recent Changes 渲染 e.page（id）而非 label；英文 wiki 的 kebab-case slug 可读性极差 |
| R 根因准确性 | 2/2 | record_revision.py 写 recent.lite.jsonl 时未提取 frontmatter label；插件直接用 e.page |
| S 方案正确性 | 2/2 | 两处改动均最小且正确：py 端提取 label 写入 JSON；JS 端 e.label \|\| e.page 向后兼容 |
| I 影响范围   | 2/2 | 所有 wiki 均受益；英文 wiki 受益最明显；旧记录无需回填 |
| X 变更风险   | 2/2 | 纯附加性改动；fallback 确保旧记录行为不变；易验证 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 明确的 UX 缺陷，方案简洁低风险，向后兼容，直接实施。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/67

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | record_revision.py 提取 frontmatter label 写入 recent.lite.jsonl | ✅ | 新增 _extract_label()；无 label 时省略字段 |
| 2 | Recent Changes 插件显示 e.label \|\| e.page | ✅ | plugins/recent/index.js 第 232 行 |

**Commits**:
- `ef678d0`: implement RFC-aima-0049: Recent Changes shows label instead of id

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
