---
id: APP5-homepage-featured-curation
group: APP
wu: 10
diff_limit: 每轮 ≤10 项修改（home.js 条目或 frontmatter 字段）
sources: [ai-history, aima, shiji-kb, honglou, three-body, tongjian]
scope: general
applicable: true
priority: A-P2
tags: []
born: 2026-05-19
---

# APP5 homepage-featured-curation — 首页精选卡片管理

**定义**：管理首页精选词条卡片的展示内容与布局——根据 wiki 采用的首页机制，维护 `CORE_FEATURED` 列表或 `featured: true` frontmatter 字段，校准卡片数量，确保类型多样性和内容新鲜度。

## 首页机制识别（执行前必须先判断）

| 条件 | 机制 | 适用 wiki |
|------|------|-----------|
| 有 `local/config/home.js`，且 `CORE_FEATURED` 非空 | **机制 A**：硬编码列表 | ai-history |
| 有 `local/config/home.js`，`CORE_FEATURED` 为空 | **机制 B**：仅区块结构 | aima |
| 无 `local/config/home.js` | **机制 C**：暂无首页策展 | honglou、shiji-kb、three-body、tongjian |

> **机制 C 的 wiki**：`quality: featured` 是质量等级字段，不控制首页展示。若这类 wiki 需要首页策展，需先安装 home-plugin 并创建 `home.js`（超出本基因范围，属 PRJ 任务）。

## 适用场景

- 精选词条列表过期（新高质量页面未加入、旧条目已过时）
- 首页卡片类型分布失衡（如人物占比超过 50%）
- `CORE_FEATURED` 列表过长或过短（目标 ≤60 条）
- `HOME_SECTIONS` 区块结构不合理（类型未覆盖、limit 不当）

## 执行步骤

### 机制 A — 维护 CORE_FEATURED 列表（以 ai-history 为例）

1. **统计现有列表的类型分布**
   - 对照 `pages.json`，按 type 分类统计 CORE_FEATURED 中各词条
   - 标出失效 ID（已删除或已改 id 的词条）

2. **按目标数量差额增减**
   - 目标：≤60 条，覆盖 person/concept/event/organization 各类型
   - 优先加入：quality ≥ standard、最近有更新的词条
   - 优先下架：quality = stub、已改 ID、类型过多的同类词条

3. **编辑 `local/config/home.js` 的 CORE_FEATURED 数组**
   - 保持数组格式整洁（每行 6 个左右，按类型分组注释）

4. **重建注册表**，验证首页卡片渲染正常

### 机制 B — 调整 HOME_SECTIONS 区块结构（以 aima 为例）

1. **检查各区块的 types、limit、featuredOnly 配置**
   - 确认 wiki 使用的页面类型与区块过滤器匹配
   - 若某类型页面数量不足 limit，适当降低 limit

2. **编辑 `local/config/home.js` 的 HOME_SECTIONS 数组**

3. **重建注册表**，验证各区块有内容展示

## 页面选择标准（通用）

- quality 最高优先（premium > featured > standard > basic）
- 类型多样：任意单一类型不超过总数 50%
- 最近有更新的词条优先
- 避免同一人物/机构的关联词条过多同框

## 后置检查

- 首页各区块均有卡片渲染，无空白区块
- CORE_FEATURED 列表中无失效 ID
- 各 type 分布符合多样性要求
- 首页渲染无断裂或空白卡片
