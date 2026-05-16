# SRH1 Build FTS Index — Local Override

This file overrides `../SRH1-build-fts-index.md` for this project.

## Configuration

Create `local/config/srh1.config.json` to customize FTS index build:

```json
{
  "pagesDir": "wiki/public/pages",
  "outputPath": "wiki/public/data/fts-index.json",
  "pageType": "chapter",
  "chapterNumField": "chapter_num",
  "chapterTitleField": "chapter_title",
  "idField": "id",
  "paragraphJoin": " "
}
```

## Usage

```bash
python3 "$MEMEX_ROOT/wiki/scripts/build_fts_index.py" .
```

## Publish Hook

Add to `publish.sh` after page import / before git add:

```bash
echo "→ build FTS index"
python3 "$MEMEX_ROOT/wiki/scripts/build_fts_index.py" .
```
