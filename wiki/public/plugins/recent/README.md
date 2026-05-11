# recent — 修订历史插件

提供四个视图：

| 路由 | 视图 |
|------|------|
| `Special:Recent` | 最近修订列表（分页） |
| `#?history=<page>` | 单页修订历史 |
| `#?revision=<page>&rev=<id>` | 查看某一历史版本 |
| `#?diff=<page>&rev=<id>` | 与上版行级 diff |

## 脚本依赖

### `wiki/scripts/record_revision.py`

记录页面修订，**每次页面更新时调用**。

```bash
python3 wiki/scripts/record_revision.py <页面ID>
```

- **输出**：`site/wiki/history/<页面ID>.jsonl`（每行一条修订记录）
- **聚合**：`site/wiki/history/recent.lite.jsonl`（最近修订摘要，供 Special:Recent 使用）

## 数据依赖

| 文件 | 说明 | 缺失时影响 |
|------|------|------------|
| `history/<page>.jsonl` | 单页修订历史 | 该页无修订历史，其他页正常 |
| `history/recent.lite.jsonl` | 最近修订摘要 | Special:Recent 无法加载 |

## local config 必须项

文件：`local/config/recent.js`（可选）

| 导出名 | 类型 | 默认值 | 说明 |
|--------|------|--------|------|
| `DISPLAY_LIMIT` | `number` | `500` | 最多加载的修订条数 |
| `PAGE_SIZE` | `number` | `50` | Special:Recent 每页显示条数 |

示例：

```js
// local/config/recent.js（可省略，使用内置默认值）
export const DISPLAY_LIMIT = 500;
export const PAGE_SIZE = 50;
```
