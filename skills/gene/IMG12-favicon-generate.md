---
id: IMG12-favicon-generate
group: IMG
wu: 15
diff_limit: favicon SVG + HTML 引用
sources: [wiki]
scope: general
applicable: true
tags: [image, brand]
born: 2026-05-26
---

# IMG12 favicon-generate — 从 Wiki 品牌色生成 Favicon

**定义**：根据 wiki 的 theme 品牌色和站点标识，生成多尺寸浏览器 Favicon（favicon.ico / favicon.svg），匹配站点视觉风格，并注入 HTML `<head>`。

## 输出产物

```
docs/wiki/favicon.svg        # 主 favicon（SVG，支持 dark mode）
docs/wiki/favicon.ico        # 回退兼容（16×16 / 32×32 多尺寸）
docs/wiki/apple-touch-icon.png  # iOS 书签图标（180×180）
```

## SVG Favicon 设计规范

### 风格

- **极简几何徽标**：以品牌色为基调，使用 1-2 个几何形状（圆/方/三角/字母组合）
- **viewBox**：`0 0 64 64` 标准画布
- **双色或渐变色**：从 theme 的主色/辅色提取
- **dark mode 支持**：使用 CSS media query 切换配色：

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <style>
    .bg { fill: #PRIMARY_COLOR; }
    @media (prefers-color-scheme: dark) {
      .bg { fill: #DARK_COLOR; }
    }
  </style>
  <rect class="bg" width="64" height="64" rx="8"/>
  <text x="32" y="44" text-anchor="middle" font-size="36"
        font-family="system-ui" fill="#fff">W</text>
</svg>
```

### 技术要求

- SVG 自包含，不依赖外部资源
- 文件大小控制在 2KB 以内
- 背景圆角矩形必须显式绘制（避免透明背景）
- 所有颜色使用十六进制值

## 执行步骤

1. **读取品牌色**：
   - 优先从 `local/theme/` 主题配置提取主色/辅色
   - 若无主题配置，使用 fallback：`#4A90D9`（蓝）

2. **设计 Favicon**：
   - 取 wiki 名称首字母或核心符号作为视觉元素
   - 在品牌色背景上叠加白色前景

3. **生成 SVG** → 写入 `docs/wiki/favicon.svg`

4. **生成回退图标**（可选）：
   - 将 SVG 转为 16×16/32×32 PNG（依赖 `librsvg` / `ImageMagick`）
   - 合并为 `favicon.ico`

5. **更新 HTML `<head>`**：
   ```html
   <link rel="icon" type="image/svg+xml" href="/favicon.svg">
   <link rel="alternate icon" href="/favicon.ico">
   <link rel="apple-touch-icon" href="/apple-touch-icon.png">
   ```

## 后置检查

- `favicon.svg`、`favicon.ico` 存在于 `docs/wiki/`
- 浏览器打开后标签页显示正确图标
- dark mode 下图标自动切换配色
- HTML `<head>` 含 favicon 引用

## 已知实现方案

| 方案 | 工具 | 适用场景 |
|------|------|---------|
| 纯 SVG | 手写 | 现代浏览器首选，支持 dark mode |
| SVG → PNG 转换 | `rsvg-convert` / `convert` | 需要 .ico 回退时 |
| 文字徽标 | CSS font + SVG `<text>` | 无需图片素材，最低成本 |
| 品牌色块 | SVG `<rect>` + gradient | 极简风格，纯色偏好 |

## WU 说明

15 WU（品牌色提取 3 + SVG 设计编写 5 + 写入部署 3 + 格式检查/回退生成 4）。
