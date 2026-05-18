# Local Execution Context

This file is read at the start of every butler round.
Fill in project-specific settings.

## Project Root
{{absolute path to project root}}

## PN System
- Format: CCC-PPP (chapter-paragraph)
- Chapter range: 001–NNN

## Page Write Tools (IRON LAW)
- Create new pages: `python3 wiki/scripts/add_page.py`
- Edit existing pages: `python3 wiki/scripts/edit_page.py`
- NEVER use Edit/Write tools directly on pages

## Page Types
List the valid `type` values for this project:
- person
- concept
- event
- {{add more as needed}}

## Quality Tiers
- stub: placeholder, body < 100 words
- basic: body ≥ 100 words
- standard: body ≥ 200 words + ≥ 2 sections
- featured: body ≥ 200 words + ≥ 3 sections + ≥ 3 PN citations
- premium: body ≥ 1000 words + image + ≥ 5 sections + ≥ 8 PN citations

## 路径约定（写 gene 时必须遵守）

| 用途 | 正确路径 | 禁止写法 |
|------|---------|---------|
| 页面目录 | `docs/wiki/pages/` | ~~`wiki/public/pages/`~~ |
| 注册表 | `docs/wiki/pages.json` | ~~`wiki/public/pages.json`~~ |
| 反向链接 | `docs/wiki/backlinks.json` | ~~`wiki/public/backlinks.json`~~ |
| 数据目录 | `docs/wiki/data/` | ~~`wiki/public/data/`~~ |
| 图片目录 | `docs/wiki/images/` | ~~`wiki/public/images/`~~ |

`wiki/public` 是旧路径，现在各 wiki 仅以软链形式保留兼容。**新 gene 必须写 `docs/wiki/`。**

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
- Discover wanted: `python3 wiki/scripts/butler/discover_wanted.py`
- Corpus search: `python3 wiki/scripts/butler/corpus_search.py "QUERY"`
- Record action: `python3 wiki/scripts/butler/record_action.py ROUND ACTION SLUG SCORE "NOTE"`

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
