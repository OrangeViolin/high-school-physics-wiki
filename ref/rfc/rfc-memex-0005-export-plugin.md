# RFC-memex-0005: 新增 export 插件 — 页面及区块元数据多格式导出

- **Source wiki**: memex
- **Target**: `wiki/public/plugins/export/index.js`（新建）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/38

## Problem

wiki 页面积累了丰富的结构化信息（frontmatter、PN 区块、语义标注、wikilink），
目前没有机制将单页内容和结构以机器可读格式导出。
这使得知识库内容难以被外部工具（知识图谱、数据分析、引用管理）消费。

用户如需将某页面的结构化知识共享或导入其他系统，当前只能手工整理，
无法程序化批量或按需导出。

## Root cause

缺少专门的 export 插件，将页面的 frontmatter + 区块元数据（id、label、type、PN、wikilink 等）
序列化为标准格式。现有渲染流程只产出 HTML，不保留结构化中间产物供导出。

## Proposed change

新建 `wiki/public/plugins/export/index.js` 插件，在页面工具栏新增"导出"下拉按钮。

### 导出范围

- 页面 frontmatter（id、type、label、aliases、tags、description）
- 页面中所有 PN 区块的元数据（PN 编号、heading text）
- 页面中所有 wikilink 引用（`[[target|label]]`）

### 导出格式

| 格式 | 扩展名 | 说明 |
|------|--------|------|
| JSON | `.json` | 结构化对象，方便程序处理 |
| RDF/Turtle | `.ttl` | 使用 `https://memium.com/rdf/` 命名空间，支持知识图谱导入 |
| Markdown | `.md` | 人可读的元数据摘要 |

### RDF 命名空间

```turtle
@prefix wiki: <https://memium.com/rdf/> .
@prefix schema: <https://schema.org/> .
```

### 触发方式

页面工具栏新增"⬇ 导出"下拉按钮（格式选择后触发浏览器下载）。

## Alternatives

- 在后端（build 时）批量导出 — 不够灵活，用户无法按需选单页
- 仅支持 JSON — 范围太窄，RDF/Turtle 对知识图谱场景是必要格式

## Test case

打开任意页面，点击导出按钮选择 JSON，下载文件包含：
- `id`、`type`、`label` 等 frontmatter 字段
- 页面中所有 PN 区块列表及 heading 文本
- 页面中所有 wikilink 引用列表

选择 RDF/Turtle 格式，导出文件包含 `@prefix wiki: <https://memium.com/rdf/> .` 声明
及页面实体三元组。

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@ab470114a190e2599120ae8c7f0f0e8fcc15dd5f: implement RFC-memex-0005: 新增 export 插件 — 页面及区块元数据多格式导出
