# Butler Local Configuration

## Project Root
{{absolute path, e.g. /home/user/work/knowledge/my-wiki}}

## Corpus
- Source text: `corpus/raw/{{filename}}`
- Sentence index: `wiki/data/sentence_index/` (if built)

## Butler Instances (customize as needed)
Each instance has a focus area. Suggested defaults:

- **Explorer** — `--focus discover` (scan corpus for new entries)
- **Creator** — `--focus create` (build new stubs)
- **Enricher** — `--focus enrich` (upgrade quality tiers)
- **Housekeeper** — `--focus housekeeping` (maintenance)
- **Publisher** — `--focus publish` (periodic /wiki)

## Project-Specific Overrides
{{List any project-specific rule overrides here}}
