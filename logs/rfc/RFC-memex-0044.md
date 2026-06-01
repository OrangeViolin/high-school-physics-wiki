# RFC-memex-0044 处理日志

**RFC 标题**: [dskb→memex] 完整 boot 跑通中发现的若干小问题（5 项）
**Source issue**: https://github.com/baojie/memex/issues/257（标题缺 RFC-，按授权走 RFC 流程）
**报告者 wiki**: dskb
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-02）

### 五项断言复核

| # | 断言 | 复核 |
|---|------|------|
| 1 | init_security.py allow 缺 skill_commit.sh | ✅ `wiki/scripts/init_security.py:72` 仅 `wiki_commit.sh*`，无 skill_commit.sh |
| 2 | favicon 脚本以 markdown 表格 grep 读 KEY=value | ✅ `BIRTH.spec.md:322` 用 `(?<=\|).*(?=\|)` 解析不含竖线的 `KEY=value` 行；路径 `docs/wiki/local/config.md` 与规范 `local/config.md` 不一致 |
| 3 | corpus_search.py 路径/参数错 | ✅ 实际在 `wiki/scripts/butler/corpus_search.py`，参数 `"keyword" --max N`；`BIRTH.spec.md:1724` 三处错 |
| 4 | pn_format_lint.py 不支持分桶 | ✅ `wiki/scripts/butler/pn_format_lint.py:341,380` 用 `pages_dir / f"{slug}.md"` 直拼，未走 `find_page_file` |
| 5 | README.spec / CLAUDE.spec 仍引用 site/ submodule | ✅ `CLAUDE.spec.md:106-107`、`README.spec.md:12,34-35` 仍写 `site/` 与 `git add site` |

### 五维评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 5 项全部复现 |
| R 根因准确性 | 2/2 | 文档过时 + 脚本未走通用工具 + allow 漏列 |
| S 方案正确性 | 2/2 | 每项修复点小且独立 |
| I 影响范围   | 1/2 | 5 个文件，影响新 wiki boot 体验 |
| X 变更风险   | 2/2 | 单元修补无回归面 |
| **总分**     | **9/10** | |

**决策**: accept
**GitHub issue**: https://github.com/baojie/memex/issues/257

---
