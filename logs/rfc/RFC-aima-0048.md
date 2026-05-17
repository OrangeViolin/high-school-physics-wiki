# RFC-aima-0048 日志

**RFC ID**: RFC-aima-0048
**标题**: Fix add_page.py cwd=ROOT NameError; add_page.py and record_revision.py lack bucket support
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/66

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | pages 已分桶（tu/turing-test.md），history 仍平铺，结构不一致 |
| R 根因准确性 | 2/2 | line 241 直接拼接 hist_dir/f"{page}.jsonl"，未使用 src.relative_to(pages_dir) |
| S 方案正确性 | 2/2 | rel = src.relative_to(pages_dir) → hist_dir / rel.with_suffix(".jsonl") 方案正确 |
| I 影响范围   | 1/2 | Items 1-3 基础部分已由 RFC-0047 实施；本 RFC 唯一新增点仅影响 §15 分桶 wiki |
| X 变更风险   | 1/2 | backfill_recent.py 等脚本仍用平铺路径，未在本 RFC 范围内修复 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: history 路径与 pages 路径结构不一致是真实缺陷；Items 1-3 基础已实施，本次仅补 history 分桶对齐。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/66

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | add_page.py cwd=ROOT → cwd=WIKI_ROOT | ⚠️ 已存在，跳过 | RFC-0047 (e39c69c) 已实施 |
| 2 | add_page.py 分桶写入 slug[:2] 子目录 | ⚠️ 已存在，跳过 | RFC-0047 (e39c69c) 已实施 |
| 3 | record_revision.py 使用 find_page_file() | ⚠️ 已存在，跳过 | RFC-0047 (e39c69c) 已实施 |
| 3b | record_revision.py history 文件按桶目录对齐 | ✅ | src.relative_to(pages_dir) → hist_dir / rel.with_suffix(".jsonl") |

**Commits**:
- `2b5216b`: implement RFC-aima-0048: history file bucket alignment in record_revision.py

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: Items 1-3 已由 RFC-0047 实施（有据跳过）；Item 3b 为本 RFC 唯一新增点，已实施
**Issue 关闭**: 是
**RFC Status 更新**: implemented
