# RFC-memex-0026: 导出按钮从 topnav 移至页面 h1 工具栏

- **Status**: implemented
- **Date**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/148
- **Source wiki**: memex
- **Target**: wiki/public/plugins/export/index.js

---

## Problem

导出按钮当前位于 topnav（导航栏）上，与"查看源码""修订历史"等页面级操作按钮不在同一位置。用户预期导出是当前页面的操作，应和"查看源码""修订历史"一样放在页面 h1 标题区。

另外，当前导出的文件名固定为 `export.json`/`export.ttl`/`export.md`，应改为使用页面 slug 命名（如 `slug.json`）。

## Root cause

`addExportButton()` 在 topnav 的 spacer 之后插入按钮（`spacer.parentNode.insertBefore(wrap, spacer.nextSibling)`），而非在页面渲染时附加到 h1 元素。renderer.js 中"Source"和"History"按钮通过 `h1.appendChild(mkTab(...))` 注入，但 export 插件未复用同一注入点。

## Proposed change

1. **移动注入点**：将导出按钮从 topnav 移到 h1 工具栏，与 Source/History 并列。export 插件改为监听 `wiki:pageRendered` 事件后，直接从 renderer 的注入逻辑中追加导出按钮，或在 renderer.js 中统一管理。

2. **按页面 slug 命名导出文件**：`download()` 中使用 `pid`（页面 ID）作为文件名前缀，而非固定的 `export`。

3. **导出数据逻辑修正**：确保不同格式（JSON/RDF-Turtle/Markdown）均正确导出**当前页面**的数据。当前实现已通过 `wiki:pageRendered` 事件的 `pid` 和 `front` 获取当前页面数据，但需验证：
   - JSON：完整输出 frontmatter + PN 区块 + wikilink
   - RDF/Turtle：正确序列化页面 URI 和语义关系
   - Markdown：输出人类可读的页面摘要
   - 在移动注入点后不破坏这些数据管道

4. **注入方式**（两种备选）：
   - 方案 A：export 插件导出 `enhanceH1` 函数，renderer.js 在 `mkTab` 追加后调用
   - 方案 B：renderer.js 新增 `plugins` 钩子点，export 插件注册自己的 h1 按钮

## Test case

1. 打开任意 wiki 页面，确认：
   - 导出按钮出现在 h1 标题区，与 Source/History 相邻
   - 按钮样式与 Source/History 一致（小字号 pill 按钮）
   - 导航栏（topnav）不再有导出按钮
2. 点击导出按钮，确认下拉菜单显示 JSON / RDF/Turtle / Markdown 三项
3. 选择 JSON，下载的文件名应为 `<pid>.json`（非 `export.json`）
4. 选择 RDF/Turtle，文件名应为 `<pid>.ttl`
5. 选择 Markdown，文件名应为 `<pid>.md`
6. 导航到不同页面，确认导出按钮刷新到新页面的 h1 位置，不残留

## Implementation

**Review**: faithful
**Date**: 2026-05-24
**Commits**:
- baojie/memex@de28edabb9d890f0697089b00e644403491e21bc: implement RFC-memex-0026

**实施清单**：
1. 导出按钮从 topnav → h1：移除 `document.querySelector('.topnav .spacer')` 注入，改为 `articleEl.querySelector('h1')` + `h1.appendChild(wrap)`
2. 按钮样式从 `topnav-link topnav-btn` → `src-tab`，与 Source/History 视觉一致
3. 下载文件名从固定 `'export'` → `pid + ext`（页面 slug 命名）
4. 修复旧代码中 `fn()` 返回值未传递给 `download()` 的数据管道 bug（pre-existing bug）
5. 注入方式采用方案 A 变体：export 插件自包含，不修改 renderer.js
