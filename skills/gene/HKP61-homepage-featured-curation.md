---
id: HKP61-homepage-featured-curation
group: H
wu: 10
diff_limit: 每轮 ≤10 页 frontmatter 修改
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P2
tags: []
---

# HKP61 homepage-featured-curation — 首页精选卡片管理

**定义**：管理首页精选词条卡片——设置/取消 featured 标记，校准卡片数量，确保首页布局平衡。维护首页展示内容的新鲜度和多样性。

## 适用场景

- featured 页面数量过多或过少
- 首页卡片类型分布失衡（如全部是人物页）
- 长期未更新 featured 列表
- 新增高质量页面后需要加入精选

## 前置条件

- 首页模板已支持 `featured` frontmatter 字段渲染
- `pages.json` 注册表已包含各页面信息

## 执行步骤

1. **统计当前 featured 页面的数量和分布**
   - 按 type（person/concept/event/organization）分类统计
   - 记录各页面 quality 等级和最后更新时间

2. **按目标数量差额增减**
   - 设定目标数量（如 20 个），计算差额
   - 确定需要下架的低质量或过时页面
   - 确定需要上架的新增/升级页面

3. **页面选择标准**
   - quality 最高优先（standard > basic > stub）
   - 类型多样（每种类型至少占 15%）
   - 最近有更新的页面优先
   - 避免单个作者/人物亲属过多同框

4. **修改 frontmatter featured 字段**
   - 对新增精选页：在 frontmatter 中添加 `featured: true`
   - 对下架页面：移除 `featured` 字段或设为 `featured: false`
   - 每次操作不超过 10 页

5. **重建注册表**
   - 运行注册表重建脚本，使首页生效

## 后置检查

- 首页精选卡片数量符合目标值（允许 ±2 浮动）
- 各类型占比平衡（任意类型不超过 50%）
- 所有 featured 页面 quality ≥ basic
- 首页渲染无断裂或空白卡片
