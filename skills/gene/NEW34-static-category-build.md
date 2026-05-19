---
id: NEW34-static-category-build
group: NEW
wu: 6
diff_limit: 每轮一次
sources: [three-body]
scope: general
applicable: true
origin: three-body wiki/scripts/build_category_pages.py——分类索引页生成；2026-05 移植
tags: []
born: 2026-05-17
---

# NEW34 static-category-build — 静态分类索引页

**定义**：为每种页面类型（person/concept/event 等）生成静态分类索引页 `分类·<slug>.md`。列出该类型的所有页面，按页面 ID 排序，在词条名后标注 quality 等级（premium/featured 显示 ★）。

与 [[NEW14-category-index-build]] 的区分：NEW14 使用 `::: query` 动态聚合（需要 wiki 引擎支持），本动作生成纯静态 Markdown 文件，适用于不支持动态查询的 wiki 引擎。

## 脚本

```bash
# 默认路径（使用内置类型元数据）
python3 wiki/scripts/build_static_categories.py

# 自定义类型元数据
python3 wiki/scripts/build_static_categories.py \
  --type-meta wiki/scripts/custom_types.json

# 预览（不写入）
python3 wiki/scripts/build_static_categories.py --dry-run
```

### 类型元数据 JSON 格式

```json
{
  "person": {
    "label": "人物",
    "slug": "人物",
    "description": "所有人物角色",
    "tags": ["分类", "人物"]
  }
}
```

## WU 说明

6 WU（元数据准备 1 WU + 页面生成 4 WU + 审查 1 WU）。
