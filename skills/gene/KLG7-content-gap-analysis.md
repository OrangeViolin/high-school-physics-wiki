---
id: KLG7-content-gap-analysis
group: KLG
wu: 10
diff_limit: 每轮一次
sources: [three-body]
scope: general
applicable: true
origin: three-body wiki/scripts/analyze_gaps.py——TF-IDF 缺口分析；2026-05 移植
tags: [discover, scan, coverage, pn]
born: 2026-05-14
---

# KLG7 content-gap-analysis — 内容缺口智能分析

**定义**：基于 TF-IDF 关键词匹配，将未引用段落（来自 [[MEA2-pn-coverage-mapping]] 输出的 `pn_uncovered.csv`）自动匹配到最相关的已有页面，生成优先级排序的填补建议。输出 `pn_gap_priority.csv`。

与 KLG2 的分工：KLG2 关注实体/事件/关系的宏观覆盖缺口，本动作从 PN 段落粒度做智能匹配，直接产出"这段内容应该放进哪个页面"的可执行建议。

## 脚本

```bash
# 默认路径（需要先运行 pn_coverage_mapping 生成 uncovered CSV）
python3 wiki/scripts/content_gap_analysis.py

# 指定输入输出
python3 wiki/scripts/content_gap_analysis.py \
  --uncovered-csv public/data/pn_uncovered.csv \
  --output /tmp/gap_priority.csv
```

## 输出

- `public/data/pn_gap_priority.csv` — 按 match_score 降序排列

## 置信度分级

| 级别 | score | 含义 | 操作 |
|------|-------|------|------|
| 高 | > 0.1 | 关键词重叠显著 | 直接添加入匹配页面 |
| 中 | 0.05–0.1 | 部分重叠 | 人工确认后添加 |
| 低 | 建议新建 | score ≤ 0.05 或无匹配 | 考虑新建页面 |

## WU 说明

10 WU（指纹构建 2 WU + TF-IDF 匹配 4 WU + 优先级排序 2 WU + 审查 2 WU）。
