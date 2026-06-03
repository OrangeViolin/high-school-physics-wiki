---
name: DSG1-hero-svg-design
group: DSG
description: 为 wiki 首页 Hero 区域设计并实现一个主题专属的 SVG 背景。每个 wiki 应有独一无二的设计，不重用其他 wiki 的布局或样式代码。基因指导设计流程，不提供共享 JS 引擎。
wu: 40
scope: memex
applicable: true
sources: [memex]
tags: [hero, ui, svg, frontend, design]
born: 2026-06-04
---

# DSG1: Hero SVG 设计

## 设计原则

1. **每个 wiki 独一无二**：Hero 是 wiki 的视觉身份标识。根据 wiki 的主题、语料内容、书籍风格设计专属 SVG，不套用通用模板。
2. **手写 SVG**：直接输出内联 SVG（可嵌入 HTML），不依赖 Canvas 2D、外部库或框架。SVG 矢量清晰，支持 CSS 变量继承（`var(--accent)` 等）。
3. **与主题色系协调**：Hero 配色必须与已选定的 `local.css` 主题色系一致。
4. **轻量**：SVG 代码宜精简（建议 < 20 KB），避免复杂滤镜影响首屏渲染。

## 设计流程

### Step 1：理解 wiki 主题

阅读 wiki 的 `LAW.md`、`local/config/hero.js`、章节结构、书籍元数据。提取关键词：
- 书名、副标题
- 核心主题（如"跨学科智慧"、"价值投资"）
- 视觉隐喻的可能性（星格 / 树 / 山脉 / 网络 / 书卷 / 罗盘 / 波浪……）

### Step 2：构思视觉概念

基于 Step 1 的理解，设计一个视觉概念：
- 选择一个核心视觉隐喻（与 wiki 主题相关，不牵强）
- 确定布局风格（辐射状、格栅、散点、抽象图形……）
- 确定主色、辅助色（从主题色系中取 2-4 色）

输出设计概念描述（1-3 句话），在实施前向用户展示确认。

### Step 3：实现 SVG

将设计概念实现为内联 SVG：

```html
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"
  width="100%" height="100%"
  style="background: var(--hero-bg, transparent)">
  <!-- 自定义图形元素 -->
</svg>
```

- 所有颜色值使用 CSS 变量（`var(--accent)`、`var(--hero-bg)` 等），便于主题切换
- viewBox 推荐 `0 0 100 100`（百分比坐标，适配任意屏幕）
- 动画优先使用 CSS animation（性能优于 SVG SMIL）
- `<svg>` 需要 `class="hero-cosmos"`（引擎 Hero 插件的 CSS 高度约束）

### Step 4：集成到 hero.config.js

将 SVG 嵌入 `docs/wiki/local/config/hero.config.js` 的 `buildHeroBackground()`：

```js
// docs/wiki/local/config/hero.config.js
export function buildHeroBackground() {
  return `<svg class="hero-cosmos" xmlns="..." viewBox="0 0 100 100" ...>
    ...
  </svg>`;
}
```

简化方案：若 SVG 无需动画，直接返回 SVG HTML 字符串。如需动画，在 `startHeroAnimation()` 中启动。

## 检查清单

- [ ] Hero SVG 与 wiki 主题语义相关（不是通用抽象图案）
- [ ] 配色与 `local.css` 主题色系协调
- [ ] 颜色值使用 CSS 变量（`var(--...)`）而非硬编码
- [ ] viewBox 比例合理，在不同屏幕宽度下不变形
- [ ] `<svg>` 带有 `class="hero-cosmos"`
- [ ] 引擎默认 hero 已禁用或由本 SVG 替代
- [ ] 本地启动验证：Hero 渲染正常，控制台无报错

## 参考

- 不同 wiki 的 Hero 实现存放在各自 `docs/wiki/local/config/hero.config.js` 中
- 引擎 Hero 插件文档：`wiki/public/plugins/hero/`
