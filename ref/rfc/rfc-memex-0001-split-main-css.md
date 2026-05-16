# RFC-memex-0001: 拆分 main.css 为模块文件，dist 构建时合并 minify

- **Source wiki**: memex
- **Target**: `wiki/public/css/main.css` → 多模块文件; `wiki/scripts/dist_build.sh`
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/29

## Problem

`wiki/public/css/main.css` 当前共 1307 行，包含十余个相互独立的样式模块
（基础布局、Sidebar、TOC 侧栏、徽章、特殊页面、首页、书卡、实体卡、
类型色板、Diff 视图、Year Nav 等），全部堆在单一文件中。

开发时查找某模块需要大量滚动；不同功能域的修改容易相互干扰；新增样式时
不清楚应加在哪里，导致内容进一步混乱。

`dist_build.sh` 目前仅用 `cp` 复制 CSS，没有合并或 minify，是改造的好时机。

## Proposed change

### 1. main.css 改为 @import 入口

`wiki/public/css/main.css` 改为只含 `@import` 语句的入口文件，
各模块拆分为独立 CSS 文件放在同目录：

```css
/* wiki/public/css/main.css */
@import "./base.css";
@import "./sidebar.css";
@import "./badges.css";
@import "./pages.css";
@import "./source.css";
@import "./history.css";
@import "./nav.css";
@import "./quality.css";
@import "./home.css";
@import "./entity.css";
@import "./types.css";
@import "./allpages.css";
@import "./diff.css";
```

`wiki/public/index.html` 保持原有一行 `<link href="css/main.css">`，零改动。
浏览器开发时会逐个加载各模块文件，DevTools 中可精确定位到来源文件。

### 2. 模块文件划分

| 文件 | 内容 | 原文行数（约） |
|------|------|---------------|
| `base.css` | 全局 reset、排版、表格基础 | ~220 行 |
| `sidebar.css` | Sidebar + Left TOC sidebar + TOC toggle | ~120 行 |
| `badges.css` | Category/type badges | ~15 行 |
| `pages.css` | Special pages、Category page、Recent、Error、Footer | ~160 行 |
| `source.css` | Source view、frontmatter 块、容器语法高亮 | ~30 行 |
| `history.css` | History、Stats、Backlinks | ~60 行 |
| `nav.css` | Chapter prev/next、Reading progress bar、Year nav | ~50 行 |
| `quality.css` | Quality badges | ~20 行 |
| `home.css` | Home page（Home wrapper、Books section、Book card、Featured grid） | ~350 行 |
| `entity.css` | Entity cards、Redirect notice | ~100 行 |
| `types.css` | Type accent palette、Article left-border accent | ~30 行 |
| `allpages.css` | Special:AllPages | ~160 行 |
| `diff.css` | Diff view + year-nav | ~60 行 |

### 3. dist_build.sh 改用 esbuild bundle

esbuild 原生支持解析 `@import`，只需将 `cp` 替换为：

```bash
echo "→ 构建 css/main.css ..."
npx esbuild "$PUBLIC_DIR/css/main.css" \
  --bundle \
  --minify \
  --outfile="$DIST_DIR/css/main.css"
```

产物为单一 minify 后的 `docs/dist/css/main.css`，行为与现在完全一致。

## Test case

1. 开发环境：`bash wiki/wiki.sh` 启动后，页面样式与拆分前视觉一致
2. DevTools Network 面板：可见多个 CSS 文件加载，来源文件可定位
3. dist 构建：`bash wiki/scripts/dist_build.sh` 成功，`docs/dist/css/main.css` 为单一 minified 文件
4. 用 dist CSS 替换开发 CSS 后，页面样式与拆分前一致

## 影响

| 范围 | 影响 |
|------|------|
| 开发体验 | 每个文件 15–350 行，定位快、改动小 |
| dist 产物 | 功能不变，minify 后体积更小 |
| index.html | 零改动 |
| dist_build.sh | `cp` 替换为 esbuild bundle 命令 |
| 所有子 wiki | 通过 CDN dist 使用，不受拆分影响 |

## Implementation

- **日期**: 2026-05-17
- **commit**: `82ad6f9` — 拆分 main.css 为 13 个模块文件，dist 构建改用 esbuild bundle
- **ADM3 结论**: faithful
