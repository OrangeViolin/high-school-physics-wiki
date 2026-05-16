# RFC-memex-0006: 统一所有插件生成链接为 `#page$anchor` 格式

- **Source wiki**: memex
- **Target**: `$MEMEX_ROOT/wiki/public/plugins/` 全部插件
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/40

---

## Problem

RFC-aima-0032 和 RFC-aima-0033 确立了 `#page$anchor` 作为页内锚点链接的标准格式（`#` 专用于页链接，`$` 专用于页内锚点），router 也已支持该格式和旧 `#page#anchor` 向后兼容。但目前各插件生成的链接格式不统一：

1. **anchor 插件**：注释已更新为 `$` 格式，但文档仍可能引导用户使用 `#` 格式的 wikilink
2. **page-marker 插件**：跨页引用链接仍以旧 `#page#page-N` 格式在文档中示范
3. **其他插件**（如 autolink、sealso、backlinks 等）：可能生成 `#` 格式的页内链接
4. **用户手写内容**：Markdown 正文中存在大量 `[[PageId#anchor]]` 旧格式链接

缺乏统一规范导致：
- 新用户不知道该用哪种格式
- 旧格式无法被逐步淘汰
- `$` 格式的优势（消除歧义）无法充分发挥

## Proposed change

### 规范声明

规定所有插件、脚本在**生成输出**时，必须使用 `#page$anchor` 格式：

| 场景 | 旧格式 | 新格式 |
|------|--------|--------|
| 跨页锚点 wikilink | `[[PageId#anchor\|显示]]` | `[[PageId$anchor\|显示]]` |
| 同页锚点链接 | `[显示](#anchor)` | `[显示]($anchor)` |
| page-marker 跨页引用 | `#PageId#page-N` | `#PageId$page-N` |
| anchor 插件引用 | `[[PageId#a-id\|显示]]` | `[[PageId$a-id\|显示]]` |

### 具体改动

1. **anchor/index.js**：
   - 注释格式引导改为 `$`
   - 功能上不做改动（anchor 只生成 `<span>`，不生成链接）

2. **page-marker/index.js**：
   - 注释格式引导改为 `$`
   - 文档示例改为 `#PageId$page-N`
   - （已在 RFC-0032 中完成）

3. **toc/index.js**：
   - TOC 链接使用 `$s` 格式（已在 RFC-0032 中完成）

4. **sealso / backlinks / autolink 等可链接生成插件**：
   - 检查输出中的链接 href，确保使用 `$` 格式

5. **发布脚本 / enrich 脚本**：
   - 批量扫描 wiki/pages/ 目录，将正文中的 `[[PageId#anchor]]` 旧语法替换为 `[[PageId$anchor]]`
   - 提供 `--dry-run` 预览模式和 `--apply` 执行模式

6. **兼容期**：
   - router 继续支持 `#page#anchor` 旧格式（向后兼容）
   - 发布脚本迁移后，旧链接仍可访问
   - 待所有内容迁移完成后再考虑弃用旧格式

### Test case

- 对 `sealso` / `backlinks` 插件生成的链接格式做抽样检查
- 对批量替换脚本做 dry-run 验证（不误伤非链接 `#`）
- 手动验证替换后：`#Chapter-1$section` 可导航、`#Chapter-1#section` 仍可导航

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@7d836813bf722b35584b54bd94a989d6e119c1e9: implement RFC-memex-0006

**Note**: anchor/page-marker/toc 已在 RFC-0032/0033 完成。sealso/backlinks/autolink 审计确认只生成纯页链接，无需改动。

## Rationale

- 统一格式降低维护成本，新插件开发直接遵循标准
- 路由优先级无误：`$` 不会与任何页面 ID 冲突
- 旧格式逐步淘汰，不给用户造成即时破坏
- 批量替换脚本提供安全网（dry-run + apply 分离）
