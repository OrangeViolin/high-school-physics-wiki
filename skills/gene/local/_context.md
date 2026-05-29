# Global Execution Context

This file is read by butler via `$MEMEX_ROOT`. It contains **global rules only** — rules that apply to all wiki instances unchanged.

For wiki-specific configuration (PN format, page types, chapter range, etc.), butler reads `local/gene/_context.md` in the wiki instance directory. Create that file for each wiki.

---

## Page Write Tools (IRON LAW)

- Create new pages: `python3 wiki/scripts/add_page.py`
- Edit existing pages: `python3 wiki/scripts/edit_page.py`
- NEVER use Edit/Write tools directly on page files

**任何页面内容变更后，必须留下 wiki 修订记录。** `add_page.py` 和 `edit_page.py` 已内置此步骤，自动调用 `record_revision.py`。

**如果通过其他任何途径修改了页面文件（批量脚本、直接写入等），必须立即补调：**

```bash
python3 wiki/scripts/record_revision.py SLUG \
  --summary "操作描述（如：enrich: 补充生平年表）" \
  --author butler
```

- `SLUG`：页面文件名，不含 `.md`（中文 slug 直接用，如 `内在价值`）
- `--summary`：本次修改的一句话描述，写入修订历史供 Recent Changes 展示
- `--author`：操作者，默认 `butler`
- 写入三处：`history/<bucket>/<slug>.jsonl`、`recent.lite.jsonl`、`recent.diff.jsonl`

违反此规则会导致 Recent Changes 缺条目、页面 revision 历史断裂，CHK9 出口质量门会检测并报告。

## Wiki Revision vs Git History

In wiki context, **"revision", "修改记录", "历史", "history" always refers to the wiki page revision system** — the `.jsonl` incremental chains under `wiki/history/` and `wiki/recent.lite.jsonl` / `wiki/recent.diff.jsonl` — NOT git history (`git log`).

- If a user asks "why is there no revision history for this page?", check `wiki/history/` and `wiki/recent.*`, not `git log`.
- Editing wiki pages via `edit_page.py` automatically records a wiki page revision. Direct Edit/Write tool usage bypasses this and must never be used on page files.

## 路径约定（写 gene 时必须遵守）

| 用途 | 正确路径 | 禁止写法 |
|------|---------|---------|
| 页面目录 | `docs/wiki/pages/` | ~~`wiki/public/pages/`~~ |
| 注册表 | `docs/wiki/pages.json` | ~~`wiki/public/pages.json`~~ |
| 反向链接 | `docs/wiki/backlinks.json` | ~~`wiki/public/backlinks.json`~~ |
| 数据目录 | `docs/wiki/data/` | ~~`wiki/public/data/`~~ |
| 图片目录 | `docs/wiki/images/` | ~~`wiki/public/images/`~~ |

`wiki/public` 是废弃路径，不再创建。**gene 必须写 `docs/wiki/`。**

Python 代码优先使用 `page_utils`：
```python
from page_utils import get_wiki_root, get_pages, get_public, get_registry
WIKI_ROOT  = get_wiki_root()
PAGES_DIR  = get_pages(WIKI_ROOT)      # docs/wiki/pages/
PUBLIC_DIR = get_public(WIKI_ROOT)     # docs/wiki/
PAGES_JSON = get_registry(WIKI_ROOT)   # docs/wiki/pages.json
```

## Key Script Paths

- Registry: `python3 wiki/scripts/build_registry.py docs/wiki/pages --out docs/wiki/pages.json`
- Quality: `python3 wiki/scripts/compute_quality.py`
- Discover wanted: `python3 wiki/scripts/butler/discover_by_broken_link.py`
- Corpus search: `python3 wiki/scripts/butler/corpus_search.py "QUERY"`
- Record action: `python3 wiki/scripts/butler/record_action.py --round N --gene GENE-CODE --page SLUG --result accept|fail|skip --desc "NOTE"`

## Queue Files

- Content queue: `logs/butler/queue.md`
- Butler log: `wiki/logs/butler/`

## Publish Flow

```bash
bash wiki/scripts/publish.sh
git add docs/wiki
git commit -m "wiki: update"
git push
```

## Quality Tiers (global defaults)

- stub: placeholder, body < 100 words
- basic: body ≥ 100 words
- standard: body ≥ 200 words + ≥ 2 sections
- featured: body ≥ 200 words + ≥ 3 sections + ≥ 3 PN citations
- premium: body ≥ 1000 words + image + ≥ 5 sections + ≥ 8 PN citations
