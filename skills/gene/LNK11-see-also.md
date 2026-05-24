---
id: LNK11-see-also
group: LNK
wu: 5
diff_limit: 5行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P2
tags: []
born: 2026-05-10---

# LNK11 see-also — 详细参见增补

**定义**：为章节页等补充"详细参见"引用——链接到相关专题页、时间线页、综合分析页。

## 与 LNK8 add-related 的区别

- LNK8 add-related：为实体页（person/concept 等）补充相关词条节
- LNK11 see-also：专门针对章节/事件页，引用"比该页更详细"的专题页

## 前置条件

- 章节页或事件页存在
- 有对应的专题页（详细分析、时间线、综合评述）但页面未链接

## 执行步骤

1. 找到章节页的详细参见候选（专题页/时间线页）
2. 在章节页末尾追加或扩充：
   ```markdown
   ## 参见

   - [[专题页]] — 详细分析
   - [[时间线页]] — 时间线
   ```

## 后置检查

- 参见节有指向专题页的链接
- 目标页面存在
