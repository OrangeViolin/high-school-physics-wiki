---
id: IMG4-design-svg
group: IMG
wu: 5
diff_limit: 1-2行 frontmatter + SVG文件
sources: [shiji-kb]
applicable: full
scope: general
tags: []
born: 2026-05-17
---

# G4 design-svg — 为页面设计 SVG 配图

**定义**：为 overview / featured / premium 级页面设计并写入自定义 SVG 插图，存入 `site/wiki/images/`。

## 适用场景

- 概述/导读类页面（如 Wiki导读、进阶阅读指南）需要概念性配图
- 公开来源找不到合适图片的概念性页面
- 书籍封面以外的页面插图需求

## SVG 设计规范

### 风格

- **单色或双色线稿**，以 `currentColor` 或主题色为主
- **极简几何风格**：用基本形状（矩形、圆形、路径）表达概念
- **无照片/位图嵌入**：纯矢量，自包含
- **宽高比**：约 4:3 或 16:9（适应卡片展示）
- **viewBox**：`0 0 800 600` 标准画布，内边距 40px

### 技术要求

- 所有文本使用 `<text>` 元素，嵌入标准字体（sans-serif）
- 使用 CSS class 而非内联 style（方便主题切换）
- 使用显式十六进制颜色（非 `currentColor`），确保在任何背景色上可见
- **必须添加实色背景矩形**（如 `#f8f9fa` 浅灰），避免透明背景导致在深色侧边栏中不可见
- 需要定义 `<defs>` 中的渐变色时使用页面主题色
- 文件大小控制在 15KB 以内
- 自包含，不依赖外部资源

### 设计原则

1. **概念可视化**：将页面的核心主题提炼为一个视觉隐喻
2. **克制**：不超过 3-4 个视觉元素
3. **可缩放**：在任何尺寸下都清晰可辨
4. **文化中性**：避免特定文化符号

## 文件名规范

```
images/{page-slug}.svg
```

## 执行步骤

1. 理解页面主题和核心概念
2. 设计视觉隐喻（草图概念）
3. 编写 SVG 代码
4. 保存到 `site/wiki/images/{slug}.svg`
5. 在页面 frontmatter 添加：
   ```yaml
   image: images/{slug}.svg
   image_credit: Wiki 自制 SVG
   ```

## 后置检查

- SVG 文件存在且 `< 15KB`
- SVG 在浏览器中可正确渲染
- 页面 frontmatter 有 `image` 字段
