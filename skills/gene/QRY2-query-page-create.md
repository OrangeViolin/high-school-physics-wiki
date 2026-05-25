---
id: QRY2-query-page-create
group: QRY
wu: 30
diff_limit: 每轮 5 页
sources: []
applicable: true
scope: general
tags: [create, list, query]
born: 2026-05-25
---

# QRY2 query-page-create — 新建 Query 聚合页

**定义**：基于现有 wiki 词条，设计并创建以 `::: query` 块为主体的 `type=list` 聚合页面，
通过语义查询呈现跨词条的宏观视角（分类索引、关系图谱、时间线、统计排行等）。
页面内容动态渲染，无需人工维护。

与 `QRY1` 的区别：QRY1 改造已有静态列表页；QRY2 从零新建。

## 前置条件

- wiki 已有足够数量的目标类型词条（建议 ≥ 10 页），且 frontmatter 字段较为规整
- 已有明确的聚合主题（从 `logs/butler/queue.md` 候选池或临场发现）
- **若 query 过滤依赖特定 frontmatter 字段**（如 `era`、`affiliation`、`birthday` 等），
  须先确认该字段在目标类型词条中覆盖率 ≥ 30%；
  若不足，**先运行 `FLD9`（query-field-normalize）回填字段**，再执行 QRY2

## `::: query` 块语法参考

```yaml
::: query
# --- 过滤条件（至少一条）---
type: person               # 按 type 过滤
tags: [贾府, 主角]         # 按 tags 过滤（AND 关系）
birthday: NOT NULL         # 某 frontmatter 字段非空
quality: featured          # 匹配字段值

# --- 显示控制 ---
display: table             # table | list（默认 list）
fields: [label, birthday, total_refs]   # 列定义（table 模式）
field_labels:              # 列表头重命名（可选）
  label: 人物
  birthday: 生日
  total_refs: 引用数
sort: birthday             # 排序字段（支持 frontmatter 字段及 total_refs/total_chapters/quality_score）
order: asc                 # asc | desc
limit: 50                  # 最多显示条数（默认不限）
title: 标题文字            # 表格/列表标题（可选）
:::
```

> `total_refs`、`total_chapters`、`quality_score` 是 wiki 引擎自动计算的统计字段，
> 无需在词条 frontmatter 中手动填写。

## 四类聚合模式

| 模式 | 典型用法 | 关键参数 |
|------|---------|---------|
| **类型索引** | 全部 person 词条按 label 排序 | `type: X`, `sort: label` |
| **字段筛选** | 有 `birthday` 字段的人物、有 `fate` 的人物 | `field: NOT NULL` |
| **统计排行** | 引用最多 / 跨章最广 Top N | `sort: total_refs`, `limit: N` |
| **标签分组** | 按家族/机构/地域归组，每组一个 query 块 | 多个 `tags:` 块分 H2 节 |

## 执行步骤

1. **确定聚合主题**：从 queue 取候选，或基于现有词条密度自行发现
   - 判断标准：该维度下有 ≥ 10 个词条，且单一词条页无法呈现全貌
2. **检查 frontmatter 字段覆盖率**：
   ```python
   import json
   d = json.load(open('docs/wiki/pages.json'))
   # 检查目标字段在目标类型词条中的填写率
   target_type = 'person'
   target_field = 'birthday'
   entries = [v for v in d['pages'].values() if v.get('type') == target_type]
   filled = [v for v in entries if v.get(target_field)]
   print(f'{target_field} 填写率: {len(filled)}/{len(entries)} ({len(filled)/len(entries)*100:.0f}%)')
   ```
   若填写率 < 30%，**先运行 `FLD9`（query-field-normalize）**批量回填，再建 query 页。
3. **设计页面结构**：
   - frontmatter：`type: list`，写清 `description`（说明聚合维度）
   - 引言段：1–3 句，说明本页的组织原则和价值，无需 PN
   - 主体：一个或多个 `::: query` 块，每块对应一个 H2 节
   - 说明节（可选）：解释数据来源、字段含义、已知局限
4. **通过 `add_page.py` 写入**（禁止直接 Edit/Write）
5. **验证渲染**：在本地预览确认 query 块正常展开，无空表格

## 后置检查

- [ ] 运行 `QRY3`（`lint_query_blocks.py`）：无 error 级别问题
- [ ] query 块渲染结果非空（目标字段有实际数据）
- [ ] 无硬编码的 wikilink 列表（主体内容全部来自 query 块，不手写词条名）
- [ ] 引言段不含无据断言（无 PN 的事实性陈述）
- [ ] frontmatter `description` 准确描述聚合维度
- [ ] 页面质量档至少达到 basic
