# Memex Wiki Framework

## 1. Framework Overview

Memex is a portable, self-contained wiki framework built on a pure static SPA (Single-Page Application) frontend. It is designed to host any knowledge base — a book annotation wiki, a research index, a project knowledge graph — without requiring a database or backend service.

Key design properties:

- **Content-addressable pages**: Each wiki page is a Markdown file with YAML frontmatter in `wiki/public/pages/`.
- **Zero-dependency frontend**: The SPA runs entirely in the browser; all plugins are loaded dynamically.
- **Butler automation**: An AI-driven butler system continuously enriches pages through a two-queue workflow (content / housekeeping).
- **Atomic skill library**: Every butler action corresponds to a single-responsibility atomic skill file in `skills/atomic/`.
- **Git-native**: All content is plain text committed to git; publishing is a `git push`.

---

## 2. Directory Structure

```
memex/
├── CLAUDE.md                    # Project-specific Claude rules (fill in template)
├── CONSTITUTION.md              # Universal wiki project constitution (don't modify)
├── CHANGELOG.md                 # Project changelog
├── README.md                    # Project README
├── queue.md                     # Butler task queue (P1/P2/P3)
├── rules.md                     # Accumulated rules from W5 reflection cycles
├── .gitignore
│
├── .claude/
│   ├── settings.json            # Claude Code permission allowlist/denylist
│   └── skills/
│       ├── butler/              # Butler slash-command skill definition
│       └── wiki/                # Wiki publish slash-command skill definition
│
├── corpus/
│   └── raw/                     # Source texts (txt/pdf, usually gitignored)
│       └── .gitkeep
│
├── docs/
│   └── FRAMEWORK.md             # This file
│
├── skills/
│   ├── README.md                # Skills index
│   ├── SKILL_W0_Butler总则.md   # Butler master rules
│   ├── SKILL_W1_Butler探索与队列.md
│   ├── SKILL_W2_Butler原子行动.md
│   ├── SKILL_W3_Butler质量标准.md
│   ├── SKILL_W4_Butler评估与检验.md
│   ├── SKILL_W5_Butler反思与自改.md
│   ├── SKILL_W6_Butler原文标注规范.md
│   ├── SKILL_W9_Butler页面图式反思.md
│   ├── SKILL_W10_Butler内务整理.md
│   ├── atomic/
│   │   ├── README.md            # Atomic task catalog
│   │   ├── *.md                 # Generic atomic task definitions (180+)
│   │   └── local/
│   │       ├── README.md        # Local override instructions
│   │       └── _context.md      # REQUIRED: butler execution context (fill in)
│   └── butler/
│       ├── SKILL.md             # Butler skill entry point
│       └── local/
│           ├── README.md
│           └── config.md        # Butler instance configuration (fill in)
│
└── wiki/
    ├── wiki.sh                  # Start local dev server (port 1453)
    ├── wiki-daemon.sh           # Background daemon variant
    │
    ├── logs/
    │   ├── butler/              # Per-round butler logs (.gitkeep)
    │   └── recent/              # Recent activity logs (.gitkeep)
    │
    ├── public/                  # Web root (served by Node.js / GitHub Pages)
    │   ├── index.html           # SPA entry point
    │   ├── search.html          # Full-text search page
    │   ├── pages.json           # Page registry (generated, gitignored)
    │   ├── pages.lite.json      # Lightweight registry (generated, gitignored)
    │   ├── backlinks.json       # Backlink index (generated, gitignored)
    │   ├── plugins.json         # Plugin manifest
    │   ├── pages/               # Wiki page Markdown files (one per entry)
    │   │   └── .gitkeep
    │   ├── history/             # Page revision history (generated)
    │   ├── images/              # Page images
    │   ├── local/               # Project-specific CSS/asset overrides
    │   │   └── local.css        # Project CSS customizations
    │   ├── css/
    │   │   └── main.css         # Core stylesheet
    │   ├── js/                  # SPA JavaScript core
    │   │   ├── main.js          # App bootstrap
    │   │   ├── router.js        # Hash-based router
    │   │   ├── renderer.js      # Markdown→HTML renderer
    │   │   ├── registry.js      # Page registry access
    │   │   ├── parser.js        # Frontmatter + wikilink parser
    │   │   ├── wikilink.js      # Wikilink resolution
    │   │   ├── frontmatter.js   # YAML frontmatter parser
    │   │   ├── hooks.js         # Plugin hook system
    │   │   ├── special.js       # Special page handlers
    │   │   ├── core.js          # Shared utilities
    │   │   └── util.js          # Low-level helpers
    │   └── plugins/             # Feature plugins (each in its own directory)
    │       ├── autolink/        # Automatic wikilink detection
    │       ├── backlinks/       # "What links here" panel
    │       ├── bold-terms/      # Bold term highlighting
    │       ├── browse/          # Browse/category index
    │       ├── category/        # Category pages
    │       ├── chapter/         # Chapter navigation
    │       ├── diff/            # Page diff viewer
    │       ├── event-linkify/   # Event link generation
    │       ├── footnote/        # Footnote rendering
    │       ├── geomap/          # Geographic map widget
    │       ├── hero/            # Hero image header
    │       ├── home/            # Homepage widget
    │       ├── infobox/         # Infobox sidebar
    │       ├── math/            # LaTeX math rendering
    │       ├── page-footer/     # Page footer
    │       ├── pn-citation/     # Paragraph-number citation
    │       ├── recent/          # Recent changes
    │       ├── route-map/       # Route/path map
    │       └── sealso/          # "See also" section
    │
    ├── server/
    │   └── serve.js             # Node.js local dev server
    │
    ├── templates/
    │   └── page.md              # New page template
    │
    └── scripts/
        ├── publish.sh           # Rebuild registry + sync local assets
        ├── add_page.py          # Create a new wiki page (IRON LAW: always use this)
        ├── edit_page.py         # Edit an existing wiki page (IRON LAW: always use this)
        ├── build_registry.py    # Build pages.json + pages.lite.json
        ├── build_backlinks.py   # Build backlinks.json
        ├── build_fts_index.py   # Build full-text search index
        ├── compute_quality.py   # Compute quality tier for pages
        ├── record_revision.py   # Record page revision to history
        ├── hooks/
        │   └── auto_record_revision.py   # Git hook: auto-record on commit
        └── butler/              # Butler automation scripts
            ├── claim_round.py       # Claim a butler round (locking)
            ├── release_round.py     # Release a butler round
            ├── increment_round.py   # Advance round counter
            ├── lock_manager.py      # Distributed lock primitives
            ├── record_action.py     # Log a butler action
            ├── complete_task.py     # Mark a task done in queue
            ├── cleanup_queue.py     # Prune completed tasks
            ├── discover_wanted.py   # Find entities missing pages
            ├── corpus_search.py     # Search corpus for a query
            ├── check_citations.py   # Verify PN citations exist
            ├── build_wanted_pages.py  # Build wanted-pages list
            └── find_unlinked_entities.py  # Find unlinked entity mentions
```

---

## 3. Component Descriptions

### 3.1 Frontend SPA

The frontend is a hash-based SPA that requires no build step. Pages are fetched as raw Markdown and rendered in the browser using `renderer.js` (backed by markdown-it + Shiki syntax highlighting). Plugins are loaded dynamically via `plugins.json`.

Key contracts:
- `:::` semantic blocks (`::: infobox`, `::: query`, `::: image`) **must** be preceded by a blank line or they will not render.
- Wikilinks use the `[[Slug]]` or `[[Slug|Display]]` syntax.
- The router uses URL hash fragments: `#/page/SLUG`.

### 3.2 Page Registry

`build_registry.py` scans `wiki/public/pages/*.md`, reads frontmatter, and produces:
- `pages.json` — full registry with all fields
- `pages.lite.json` — lightweight version (id, label, type, aliases) for fast autocomplete

Both files are gitignored and must be rebuilt before serving.

### 3.3 Script Iron Law

**Never use Edit/Write tools directly on `wiki/public/pages/*.md`.**

Always use:
- `python3 wiki/scripts/add_page.py SLUG - --summary "MESSAGE" << 'EOF' ... EOF` to create
- `python3 wiki/scripts/edit_page.py SLUG - --summary "MESSAGE" << 'EOF' ... EOF` to update

These scripts handle revision recording, history, and registry invalidation.

### 3.4 Butler System

The butler is an AI agent that runs in a continuous loop, picking tasks from `queue.md` and executing atomic skill files from `skills/atomic/`. The loop has two sub-queues:

- **Content queue**: create stubs, enrich pages, add citations
- **Housekeeping queue**: fix formatting, repair wikilinks, audit citations

Periodic events (every N rounds):
- Every 11 rounds: `discover_wanted.py` + housekeeping scan
- Every 17 rounds: `/wiki` publish
- Every 29 rounds: W5 reflection (update `rules.md`)
- Every 37 rounds: H17 coverage scan

### 3.5 Quality Tiers

Pages progress through quality tiers tracked in frontmatter (`quality:` field):

| Tier | Criteria |
|------|---------|
| stub | Body < 100 words |
| basic | Body ≥ 100 words |
| standard | Body ≥ 200 words + ≥ 2 sections |
| featured | Body ≥ 200 words + ≥ 3 sections + ≥ 3 PN citations |
| premium | Body ≥ 1000 words + image + ≥ 5 sections + ≥ 8 PN citations |

### 3.6 Atomic Skills

`skills/atomic/` contains 180+ single-responsibility task files. Each atomic file defines:
- Task ID (e.g. `HKP29`, `FIX6`, `BLK5`)
- Preconditions
- Step-by-step execution
- Expected output / verification

Project-specific overrides go in `skills/atomic/local/`. The `_context.md` file there is **required** for the butler to know project paths.

---

## 4. Starting a New Wiki (Week 0 Setup)

Follow these steps to bootstrap a new wiki project from this framework:

### Step 1: Initialize git

```bash
cd /path/to/my-wiki
git init
git remote add origin https://github.com/USER/REPO.git
```

### Step 2: Fill in configuration placeholders

1. **`CLAUDE.md`** — Replace `{{Project Name}}` and `{{Brief description}}`, add project-specific page types and PN ranges.

2. **`skills/atomic/local/_context.md`** — Set the absolute project root path, PN format, and valid page types.

3. **`skills/butler/local/config.md`** — Set the project root and corpus file location.

4. **`wiki/public/index.html`** — Update the `<title>` and any project-specific meta tags.

### Step 3: Add your corpus

```bash
# Copy source text(s) into corpus/raw/
cp /path/to/source.txt corpus/raw/

# Build sentence index if using PN citations
python3 wiki/scripts/build_sentence_index.py  # if available
```

### Step 4: Create your first pages

```bash
python3 wiki/scripts/add_page.py my-first-page - --summary "add: my-first-page" << 'EOF'
---
id: my-first-page
type: concept
label: My First Page
aliases: []
tags: []
description: The first page in my wiki.
quality: stub
---

## Overview

Content goes here.
EOF
```

### Step 5: Start the local server

```bash
bash wiki/wiki.sh
# Open http://localhost:1453
```

### Step 6: Publish to GitHub Pages

```bash
# Configure GitHub Pages to serve from /docs or root of main branch
# Then:
bash wiki/scripts/publish.sh
git add wiki/public
git commit -m "wiki: initial publish"
git push
```

### Step 7: Start the butler

Once you have ~10 pages and a corpus, activate the butler:

```bash
# In Claude Code:
/butler
```

---

## 5. Project-Specific Configuration Checklist

The following files contain `{{placeholder}}` values that **must** be filled in before the wiki is operational:

| File | What to fill in |
|------|----------------|
| `CLAUDE.md` | Project name, description, PN ranges, page types |
| `skills/atomic/local/_context.md` | Project root path, PN format, page types, quality tiers |
| `skills/butler/local/config.md` | Project root, corpus file, butler instance configuration |
| `wiki/public/index.html` | Page title, project name in meta tags |
| `wiki/public/local/local.css` | Project-specific CSS overrides (fonts, colors, etc.) |

Files that are **ready to use** without modification:
- All `wiki/scripts/*.py` — generic, path-agnostic
- All `wiki/scripts/butler/*.py` — generic, path-agnostic
- `wiki/server/serve.js` — generic Node.js server
- `wiki/wiki.sh` and `wiki/scripts/publish.sh` — use relative paths
- `skills/atomic/*.md` — generic atomic task library (adapt as needed)
- `CONSTITUTION.md` — universal project constitution (do not modify)
- `.claude/settings.json` — safe default permission policy
