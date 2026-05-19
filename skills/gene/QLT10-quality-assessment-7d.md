---
id: QLT10-quality-assessment-7d
group: QLT
wu: 7
diff_limit: 每轮一次
sources: [three-body]
scope: general
applicable: true
origin: three-body wiki/scripts/quality_assessment.py——7 维质量评分；2026-05 移植
tags: [detect, audit, quality]
born: 2026-05-14
---

# QLT10 quality-assessment-7d — 7 维质量评分

**定义**：对每个非章节页面从 7 个维度做自动化质量评分，输出评分表和优先升级清单。

## 七个维度

| # | 维度 | 指标 | 满分 |
|---|------|------|------|
| 1 | 完整性 (Completeness) | PN 引用数 + 跨章节覆盖 | 10 |
| 2 | 原文引用 (Citation) | PN 引用 + blockquote | 10 |
| 3 | 多角度 (Multi-perspective) | 跨章节/部分分布 | 10 |
| 4 | 叙事结构 (Narrative) | H2 章节数 + 篇幅 | 10 |
| 5 | 互联性 (Connectivity) | Wikilink 数量 | 10 |
| 6 | 分析深度 (Analysis) | 分析性章节关键词匹配 | 10 |
| 7 | 数据支撑 (Data) | 量化指标综合 | 10 |
| **总分** | | | **70** |

## 质量等级

| 等级 | 总分 | 含义 |
|------|------|------|
| premium | ≥ 60 | 精品质量 |
| featured | ≥ 45 | 推荐质量 |
| standard | ≥ 30 | 标准质量 |
| basic | ≥ 15 | 基础质量 |
| stub | < 15 | 存根 |

## 脚本

```bash
# 默认路径
python3 wiki/scripts/quality_assessment_7d.py

# 指定路径 + 自定义分析关键词
python3 wiki/scripts/quality_assessment_7d.py \
  --pages-dir docs/wiki/pages \
  --output-dir /tmp/qc

# 自定义分析性章节关键词
python3 wiki/scripts/quality_assessment_7d.py \
  --analysis-keywords 意义 影响 分析 评价 启示 对比
```

## 输出

- `public/data/quality_assessment.csv` — 所有页面的 7 维评分
- `public/data/quality_priority_list.csv` — 升级候选 + 缺口维度和优先级

## WU 说明

7 WU（扫描评分 3 WU + 分析审查 2 WU + 优先清单生成 2 WU）。
