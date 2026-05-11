# {{Project Name}} Wiki — Claude Rules

> **Important**: This project follows [CONSTITUTION.md](CONSTITUTION.md).
> All rules in the constitution apply fully and take priority over this file.
> In case of conflict, the constitution prevails.

---

## Project Overview

{{Brief description of the wiki project}}

## Project-Specific Configuration

### Paragraph Number (PN) Mapping

| Range | Content |
|-------|---------|
| 001–NNN | Chapter 1–N |

### Page Types

| type | meaning |
|------|---------|
| person | People |
| concept | Concepts/technologies |
| event | Events |
| organization | Organizations |

### Frontmatter Fields

```yaml
---
id: entry-name
type: person
label: Display Name
aliases: []
tags: []
description: One-sentence description
---
```

### Workflow

```bash
# Create new entry (must use script, never direct Edit/Write)
python3 wiki/scripts/add_page.py SLUG - --summary "add: SLUG" << 'EOF'
[frontmatter + content]
EOF

# Local preview
bash wiki/wiki.sh   # http://localhost:1453

# Publish
bash wiki/scripts/publish.sh
git add wiki/public
git commit -m "wiki: update entries"
git push
```
