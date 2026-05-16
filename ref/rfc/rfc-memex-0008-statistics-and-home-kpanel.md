# RFC-memex-0008: Special:Statistics 数据接入 + 首页知识量面板

- **Source wiki**: memex
- **Target**: `wiki/scripts/publish.sh`、`wiki/public/plugins/home/index.js`（新增 k-panel）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/42

---

## Problem

memex 已完整实现 `Special:Statistics` 页（`wiki/public/js/special.js:146-292`），包含：
- K 值增长折线图
- 旗舰页数增长图
- 质量分布堆叠面积图
- 公式说明、Top-10 页面

但该页面在实际使用中**始终显示"暂无数据"**，原因如下：

### 缺口 1：数据文件未生成

`Special:Statistics` 需要两个 JSON 文件：
- `wiki/public/data/knowledge_latest.json` — 最新快照
- `wiki/public/data/knowledge_timeline.jsonl` — 历史时间线

`wiki/scripts/compute_knowledge.py` 已能生成这两个文件，
但该脚本**未被接入 `publish.sh` 流程**，每次发布不会自动运行。

### 缺口 2：首页没有知识量面板

shiji-kb 首页有一个 k-panel 组件，展示：
- 当前 K 值 + 小折线图（sparkline）
- 页数、旗舰页数、链接命中率、总字节数
- Top-5 高分页面链接

memex 的 `home` 插件没有对应实现，导致用户无法在首页快速感知知识库成长状态。

## Proposed Change

### Part A：接入 compute_knowledge.py 到发布流程

在 `wiki/scripts/publish.sh` 的 `build_registry` 之后、`git add` 之前，插入：

```bash
echo "→ compute knowledge snapshot"
python3 wiki/scripts/compute_knowledge.py
```

这样每次发布自动更新 `knowledge_latest.json` 和 `knowledge_timeline.jsonl`，
`Special:Statistics` 页面在下次加载时即可显示完整图表。

### Part B：首页新增知识量面板（k-panel）

在 `wiki/public/plugins/home/index.js` 的 `renderHome` 函数中，
在主体内容渲染完毕后，异步加载并插入 k-panel：

```js
// 首页底部插入知识量面板（异步，不阻塞首屏）
injectKPanel(core);
```

k-panel HTML 结构：

```html
<div id="k-panel" class="k-panel">
  <h3>
    <a href="#Special:Statistics" class="k-title-link">知识量</a>
    <span class="k-value">{K}</span>
    {sparkline SVG}
  </h3>
  <div class="k-row">
    <span>{page_count} 页</span>
    <span>{premium} 旗舰</span>
    <span>链接命中 {pct}%</span>
    <span>{kb} KB</span>
  </div>
  <div class="k-row k-top">
    TOP: {top5 links}
  </div>
  <div class="k-row muted">快照: {generated}</div>
</div>
```

sparkline 为 120×28 SVG 折线图，取 `knowledge_timeline.jsonl` 最近 30 条。

### Part C：在 Special:All 中确认 Statistics 链接

`Special:All` 已通过 `SPECIAL_PAGES` 数组硬编码了 `Special:Statistics` 条目，
无需改动。只需确认 i18n strings 中 `sp_statistics` 等 key 已翻译（已在 strings.js 中存在）。

## Implementation Steps

1. 修改 `wiki/scripts/publish.sh`，插入 `compute_knowledge.py` 调用（Part A）
2. 在 `home/index.js` 中添加 `injectKPanel` 函数（Part B）
3. 在 `wiki/public/css/` 中补充 `.k-panel` 样式（参考 shiji-kb 实现）
4. 本地运行 `python3 wiki/scripts/compute_knowledge.py` 生成初始数据
5. 验证 `Special:Statistics` 页面正常显示图表
6. 验证首页 k-panel 正常显示

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@d78116ddb3d66aeb7164dea1ead447dbc665d557: implement RFC-memex-0008: Special:Statistics 数据接入 + 首页知识量面板

## Non-Goals

- 不修改 K 值计算公式（`compute_knowledge.py` 已稳定）
- 不实现实时/增量更新（每次 publish 全量重算即可）
- 不将 k-panel 抽取为独立插件（作为 home 插件的子函数即可）
