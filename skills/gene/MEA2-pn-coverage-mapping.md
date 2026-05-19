---
id: MEA2-pn-coverage-mapping
group: MEA
wu: 8
diff_limit: 每轮一次
sources: [three-body]
scope: general
applicable: true
origin: three-body wiki/scripts/build_pn_mapping.py——PN 引用全覆盖映射表生成；2026-05 移植
tags: [discover, scan, pn, coverage]
born: 2026-05-17
---

# MEA2 pn-coverage-mapping — PN 全覆盖映射

**定义**：扫描所有页面，建立 PN→页面 引用映射表。输出三份 CSV：`pn_coverage.csv`（所有段落的引用状态）、`pn_uncovered.csv`（未引用段落）、`page_pn_stats.csv`（每页引用统计）。为覆盖度分析（[[KLG7-content-gap-analysis]]）提供数据基础。

与 MEA1 的分工：MEA1 做高层统计（页面数/质量分等），本动作做 PN 级细粒度覆盖映射。

## 脚本

```bash
# 默认路径运行
python3 wiki/scripts/pn_coverage_mapping.py

# 指定路径
python3 wiki/scripts/pn_coverage_mapping.py \
  --pages-dir docs/wiki/pages \
  --registry docs/wiki/pages.json \
  --output-dir /tmp/pn-report
```

## 输出

- `public/data/pn_coverage.csv` — 每行一个 PN，标注 cited_pages / coverage_status
- `public/data/pn_uncovered.csv` — 未被任何页面引用的段落
- `public/data/page_pn_stats.csv` — 每页的 PN 数量/密度统计

## WU 说明

8 WU（页面扫描 2 WU + 映射构建 3 WU + CSV 输出 2 WU + 审查 1 WU）。
