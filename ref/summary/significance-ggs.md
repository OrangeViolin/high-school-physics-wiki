# 页面意义排序 — GGS Wiki

> 源文件：`/home/baojie/work/knowledge/ggs/docs/wiki/data/page_significance.md`
> 生成日期：2026-05-27

## 评分公式

```
score = (
    quality_score × 2.0          # featured=5, standard=3, basic=2
  + log(1 + in_degree) × 1.5     # 入链数（对数，防头部垄断）
  + log(1 + pn_count) × 1.2      # PN 引注数（对数）
  + log(1 + words/100) × 0.8     # 字数（百字为单位，对数）
  + log(1 + sections) × 0.5      # 段落数（对数）
) × type_weight
```

## 类型权重

| 类型 | 权重 | 理由 |
|------|------|------|
| concept | 1.5 | 概念论证为主干 |
| chapter | 1.4 | 导航枢纽 |
| event | 1.2 | 论证案例 |
| person | 1.1 | 事件载体 |
| place / organization | 1.0 | 基准 |
| species | 0.9 | 例证，意义依附于概念 |
| list | 0.6 | 信息密度低 |
| overview | 0.5 | 系统辅助 |

## 分层

| 层级 | 排名 | 分值 | 特征 |
|------|------|------|------|
| 核心 | #1–20 | 27.2–31.6 | featured×20，concept×20，入链均值 37.5 |
| 主干 | #21–50 | 24.4–26.7 | featured×30，入链均值 9.4 |
| 重要 | #51–100 | 22.5–24.4 | featured×50，入链均值 3.6 |
| 常规 | #101–200 | 19.3–22.4 | 98 featured + 2 standard |
| 边缘 | #201–400 | 13.2–19.1 | 类型开始分散 |
| 低意义 | #401+ | 0.0–13.2 | 529 页，basic 为主 |

## 最低意义门槛

`入链 = 0 AND PN ≤ 1 AND 字数 < 50` → 当前 124 页（13%）满足条件。

---

*仅作记录，不做分析。*
