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

## ADM2 实施（2026-06-02）

| # | 文件 | 改动 | 状态 |
|---|------|------|------|
| 1 | `wiki/scripts/init_security.py` | allow 列表加 `skill_commit.sh*` | ✅ |
| 2 | `BIRTH.spec.md` Phase 1-B | favicon 改用 `^KEY=` + `cut -d=` 解析 KEY=value | ✅ |
| 3 | `BIRTH.spec.md` 8-D | corpus_search 路径与参数修正 | ✅ |
| 4 | `wiki/scripts/butler/pn_format_lint.py` | 单页与修复模式改用 `find_page_file` | ✅ |
| 5 | `README.spec.md` / `CLAUDE.spec.md` | 去除 site/ submodule，对齐 publish.sh + wiki_commit.sh | ✅ |

**规范检查**: OK（`python3 -m py_compile` 通过）
**安全检查**: OK

**Commits**:
- `306d62f`: fix: 修补 boot 跑通中发现的 5 处文档/脚本小问题（RFC-memex-0044）

---

## ADM3 Review（2026-06-02）

**结论**: faithful

| RFC 项 | commit 306d62f 落地 |
|--------|---------------------|
| init_security skill_commit allow | init_security.py:73 新增 |
| favicon 脚本 | BIRTH.spec.md:318-322 |
| corpus_search 调用 | BIRTH.spec.md:1723 |
| pn_format_lint find_page_file | pn_format_lint.py:33,341-343,380-384 |
| README/CLAUDE.spec site/ 清理 | README.spec.md:12,33-36, CLAUDE.spec.md:105-109 |

**差异说明**: 无。5 项全部按 RFC 落地。
**回归风险**: pn_format_lint 修改路径解析逻辑，平铺页面行为不变（find_page_file 兼容平铺）；其他均为文档/allow 增项，无回归面。
**RFC Status 更新**: implemented
**Issue 关闭**: 是

