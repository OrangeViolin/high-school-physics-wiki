---
id: NEW14-category-index-build
group: NEW
wu: 25
diff_limit: 每轮≤3个分类索引页
sources: [shiji-kb]
scope: general
applicable: true
tags: []
born: 2026-05-12
origin: three-body wiki 随词条数量增长（>200页）出现导航困难，用户无法系统浏览；通过 type=list 的分类索引页提供入口；2026-04 实践
---

# NEW14 category-index-build — 分类索引页构建

**定义**：当某个一级分类下的词条数量超过阈值，或者该分类缺乏合适的浏览入口时，创建 `type: list` 的分类索引页，通过 `::: query` 动态聚合 + 手工导语，为读者提供系统性浏览路径。

## 与 NEW11 人物群体总结页的区别

| | NEW11 person-group-overview | NEW14 category-index-build |
|---|---|---|
| 对象 | 特定人物群体 | 任意分类（概念、事件、技术等）|
| 内容重点 | 群体叙事分析 | 导航与分类树 |
| 核心价值 | 揭示群体规律 | 提供浏览入口 |
| 成员展示 | 带分析的成员列表 | `::: query` 动态索引 |

## 触发条件

```python
def should_build_index(tag: str, pages: dict) -> bool:
    tagged = [p for p in pages.values() if tag in p.get('tags', [])]
    has_index = any(
        p.get('type') == 'list' and tag in p.get('tags', [])
        for p in pages.values()
    )
    return len(tagged) >= 10 and not has_index
```

## 分类索引页结构

```markdown
---
id: [分类名]索引
type: list
label: [分类名]词条索引
tags: [[分类tag], 索引]
description: [项目名] wiki 中 [分类名] 相关词条的完整索引
list_tag: [分类tag]  # 供 HKP49 缺口检测使用
---

# [分类名]

[2-3句：该分类在作品中的地位、规模、内部多样性]

## 分类说明

[该分类的界定标准：什么词条会被收入这里]

## 内部分类

### [子类A]

[子类A的定义]

::: query
type: [type]
tags: [[分类tag], [子类A-tag]]
sort: label asc
:::

### [子类B]

[子类B的定义]

::: query
type: [type]
tags: [[分类tag], [子类B-tag]]
sort: label asc
:::

## 全部词条（按名称排序）

::: query
tags: [[分类tag]]
sort: label asc
:::

## 另见

- [[相关上位索引]] — [关联描述]
- [[相关下位索引]] — [关联描述]
```

## 分类树设计

```
ai-history 示例分类树：

人工智能简史索引（顶层）
  ├── 人物索引
  │   ├── 算法/理论创始人
  │   ├── 工业界人物
  │   └── 哲学家/批评者
  ├── 概念索引
  │   ├── 机器学习方法
  │   ├── 神经网络架构
  │   └── 评估/基准
  ├── 机构索引
  │   ├── 高校实验室
  │   └── 企业AI部门
  └── 事件/里程碑索引
```

## 索引页维护规则

1. **不手工维护成员列表**：全部使用 `::: query` 动态聚合
2. **导语每季度检查**：词条数量变化时更新"规模"描述
3. **子类新增时更新索引结构**：超过3个新子类时新建子索引页
4. **HKP49 定期审计**：检测是否有词条漏掉 `list_tag` 导致不被聚合

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 分类粒度过细 | 5个词条的分类建独立索引页 | 严格遵守≥10条阈值 |
| 子类 tag 设计混乱 | 分类树深度 > 3 层 | 最多两层：大类+子类 |
| 动态查询结果过多 | 单个 query 块返回 100+ 词条 | 按子类分块，每块 ≤ 30 条 |

## WU 说明

25 WU（含分类树设计 8 WU + 子类 tag 规划 5 WU + 页面撰写 8 WU + query 块测试 4 WU）。
