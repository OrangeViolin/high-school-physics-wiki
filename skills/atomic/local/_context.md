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

## Key Script Paths
- Registry: `python3 wiki/scripts/build_registry.py wiki/public/pages --out wiki/public/pages.json`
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
git add wiki/public
git commit -m "wiki: update"
git push
```
