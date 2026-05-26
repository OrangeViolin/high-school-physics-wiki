---
rfc: RFC-investor-0022
title: edit_page.py 不支持 bucket 目录结构
source_wiki: investor
created: 2026-05-22
---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | edit_page.py 用平铺路径而 add_page.py 用分桶路径，明确可复现 |
| R 根因准确性 | 2/2 | 第 142 行未使用已有的 find_page_file() 函数，根因定位精准 |
| S 方案正确性 | 2/2 | 改用 find_page_file() 同时支持平铺和分桶两种结构，简洁有效 |
| I 影响范围   | 2/2 | 影响所有使用分桶目录结构的 wiki |
| X 变更风险   | 2/2 | find_page_file() 先查平铺路径再 rglob，向后兼容，低风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案简洁、影响面广且风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/191

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | edit_page.py 改用 find_page_file() | ✅ | line 142 改为 find_page_file(args.slug, PAGES) |
| 2 | 修复第 234 行 ROOT 未定义 | ⚠️ 已存在 | 当前代码已使用 WIKI_ROOT，无需修改 |
| 3 | add_page.py 路径一致性验证 | ✅ 已确认 | add_page.py 已使用 page_bucket() + find_page_file() |

**Commits**:
- `640c907`: implement RFC-investor-0022: edit_page.py 支持 bucket 目录结构

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
