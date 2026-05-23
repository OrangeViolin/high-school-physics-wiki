# Memex — Self-Evolving Wikification Agent

A general-purpose framework for transforming any large corpus into a structured, interlinked, self-improving wiki — powered by AI agents.

> Named after Vannevar Bush's 1945 vision of a memory extender. Here, the machine doesn't just store knowledge; it builds and refines it autonomously.

**Derived from production wikis:**
- [史记知识库](https://github.com/baojie/shiji-kb) — 20,000+ entities from *Shiji* (Records of the Grand Historian) · [shiji.memify.wiki](https://shiji.memify.wiki/)
- [三体 Wiki](https://github.com/baojie/three-body) — 1,200+ entries on Liu Cixin's *Three-Body Problem* trilogy · [threebody.memify.wiki](https://threebody.memify.wiki/)
- [红楼梦 Wiki](https://github.com/baojie/honglou) — 2,500+ entries on *Dream of the Red Chamber*, built in 2 days · [honglou.memify.wiki](https://honglou.memify.wiki/)
- [资治通鉴 Wiki](https://github.com/baojie/tongjian) — *Zizhi Tongjian* encyclopedia · [tongjian.memify.wiki](https://tongjian.memify.wiki/)
- [人工智能简史 Wiki](https://github.com/baojie/ai-history) — 1,700+ entries on the history of AI, based on Nick's *A Brief History of Artificial Intelligence* (3rd ed., 2026) · [ai-history.memify.wiki](https://ai-history.memify.wiki/)
- [AIMA Wiki](https://github.com/baojie/aima) — structured companion to Russell & Norvig's *AI: A Modern Approach* (4th ed., 2020) · [aima.memify.wiki](https://aima.memify.wiki/)

---

## What Is This?

Memex is a **framework**, not an application. It provides:

1. **A shared wiki engine** — a zero-dependency SPA frontend (JS/CSS/plugins) served from a single CDN, reused across all derived wikis without duplication
2. **A plugin system** — 30+ plugins declared in `plugins.json`, each with `localConfig: required/optional/no`; wikis only configure what they need
3. **A Butler agent** — a perpetual-loop AI agent that reads a corpus and writes wiki pages
4. **A skill system** — structured Markdown skill documents that the agent reads and executes
5. **A quality pipeline** — automatic scoring, reflection cycles, and convergence detection
6. **Safety harness** — Claude Code hooks that enforce hard constraints at the tool-call layer

Plug in any text corpus. Follow the BIRTH setup guide. Run `/butler`. The wiki builds itself, reflects on its own errors, and improves over time.

---

## Core Philosophy

### Agentic Ontology vs. Traditional Knowledge Engineering

| | Traditional (Ontology 101, 2001) | Agentic Ontology (2026) |
|--|-----------------------------------|--------------------------|
| Schema origin | Expert-designed upfront | Emerges bottom-up from text |
| Quality improvement | Manual review | Automated reflection loops |
| Evolution cost | High — requires rework | Low — incremental, backward-compatible |
| Safety | Relies on human discipline | Enforced by runtime harness |
| Methodology transfer | Papers (humans read) | SKILL files (agents execute) |
| Scale bottleneck | Expert time | Compute cost (linear in scale) |

**The hard problem in 2001 was: how to design the perfect ontology.**
**The hard problem in 2026 is: how to design effective reflection loops.**

### Six Design Principles

1. **Bottom-up ontology emergence** — entity types are discovered during extraction, not designed beforehand
2. **Multi-layer reflection cycles** — quality improves through automated periodic self-review (every N rounds)
3. **Semantic schema evolution** — wikilinks evolve from navigation → typed relations → queryable knowledge graphs
4. **Paragraph Numbers (PN)** — every source paragraph gets a unique ID, enabling precise citation and coverage tracking
5. **Harness-enforced safety** — hard constraints live in code (PreToolUse hooks), not prompts
6. **SKILL-based methodology** — methods are structured documents agents can read and execute, not one-off scripts

### memex as an Evolutionary System

Memex is a **living genome**. Each derived wiki is an individual instantiated from it. The evolutionary mechanisms:

- **Natural selection** — page usability exposes fitness defects in the genome
- **Variation** — a wiki proposes an RFC (*Refine Fitness of Chromosome*): a targeted fix to a specific plugin or module
- **Artificial selection** — ADM evaluates the RFC (scored on problem validity, root cause accuracy, solution correctness, impact, risk) and decides whether to fix it into the genome
- **Inheritance** — BIRTH passes the updated genome to new wikis; `/evolve` propagates it to existing ones

Every wiki is an active contributor to the genome's evolution, not a passive consumer. See `ref/summary/进化系统.md` for the full mechanism description.

---

## Architecture

### Multi-Wiki Shared Engine

Memex uses a **single shared engine** model: the JS/CSS engine lives in `wiki/public/` and is distributed via GitHub Pages CDN. Each derived wiki contains only its own content and local config — no engine code is duplicated.

```
memex (shared engine)                    each wiki project
─────────────────────                    ────────────────
wiki/public/                             docs/wiki/
  js/core.js   ← local dev fallback ──►   index.html   (fetch dist-version.json → CDN)
  css/main.css                             local/       ← wiki config
  plugins/                                 pages/       ← wiki content

docs/dist/     ← GitHub Pages CDN ──────► cdn-base meta tag
  js/memex.min.{hash}.js                   https://baojie.github.io/memex/dist/
  dist-version.json  {"js":"memex.min.{hash}.js","css":"..."}
```

**Local development:** `wiki-daemon.sh` starts `serve.js --fallback wiki/public/`, so engine files (js/css/plugins) are served transparently from memex without any CDN or copying.

**Production:** `docs/wiki/index.html` loads the engine JS by first fetching `dist-version.json` from CDN to get the current content-hashed filename, then loading that file. Each wiki pins its own engine version and upgrades explicitly.

**Engine build:** `bash wiki/scripts/dist_build.sh` bundles core + all plugins into a single `memex.min.{hash}.js` via esbuild, and writes `dist-version.json`. Push to `main`; GitHub Pages serves it automatically.

**Upgrading a wiki's engine version:**
```bash
# In the wiki repo — fetches latest hash from CDN and updates index.html
bash wiki/scripts/upgrade-engine.sh

# Or check what version is available without applying:
bash wiki/scripts/upgrade-engine.sh --dry-run
```

### Repository Layout

```
memex/
├── wiki/
│   ├── public/              # Engine source — shared across all wikis (never copy to a wiki)
│   │   ├── js/core.js       # Main engine entry point
│   │   ├── css/main.css
│   │   ├── plugins/         # 30+ plugins (plugins.json declares each plugin's localConfig)
│   │   └── plugins.json     # Plugin manifest
│   ├── server/serve.js      # Dev server with --fallback support
│   └── scripts/             # Build and maintenance scripts
│       ├── dist_build.sh    # esbuild: core + all plugins → docs/dist/js/memex.min.{hash}.js
│       ├── upgrade-engine.sh # update wiki's index.html to latest CDN engine version
│       ├── build_registry.py
│       ├── add_page.py      # Create wiki page (with revision history)
│       ├── edit_page.py     # Edit wiki page (append-only enforced)
│       └── compute_quality.py
├── docs/dist/               # GitHub Pages source — built engine artifacts
│   ├── js/memex.min.{hash}.js  # Bundled engine: core + all 34 plugins (content-hashed)
│   ├── js/memex.min.js         # Same, unversioned fallback copy
│   ├── css/memex.min.{hash}.css
│   ├── dist-version.json    # {"js":"memex.min.{hash}.js","css":"..."} — version manifest
│   ├── plugins.json         # Plugin manifest (tooling only; browser uses bundle)
│   └── LocalSettings.js     # Config template for new wikis
├── ref/                     # Reference docs: workflows, specs, architecture history
├── CONSTITUTION.md          # Cross-wiki iron laws (append-only, git safety, PN format…)
├── BIRTH.spec.md             # New wiki setup guide (Phase 0–8)
├── wiki-daemon.sh.example   # Dev server template for each wiki
└── .claude/
    ├── settings.json        # Harness: deny list + PreToolUse/PostToolUse hooks
    ├── hooks/
    │   └── restrict_to_project.py  # PreToolUse: block edits outside current project dir
    └── skills/              # Slash commands (symlinked into each wiki's .claude/skills/)
        ├── gene/            # Butler gene library (skill units executed by the agent)
        ├── butler/          # /butler      — perpetual build loop
        ├── wiki/            # /wiki        — publish: rebuild registry → commit (no auto-push)
        ├── enrich/          # /enrich      — upgrade one page's quality tier
        ├── editor/          # /editor      — editorial quality audit
        ├── evolve/          # /evolve      — auto-apply memex change notifications
        ├── comply/          # /comply      — doc norm compliance check (CHK6)
        ├── rfc/             # /rfc         — publish RFC doc as GitHub issue
        ├── rfc-process/     # /rfc-process — ADM1→ADM2→ADM3 full RFC cycle
        ├── daily/           # /daily       — fill in missing daily work logs
        ├── msg/             # /msg         — generate commit message from staged diff
        ├── commit/          # /commit      — group changes and commit by topic
        └── why/             # /why         — diagnose and fix bugs
```

---

## The Butler Agent

The Butler is a **perpetual-loop agent**. Once started with `/butler`, it runs autonomously:

```
Round N:
  1. Read state (round counter, queues, recent actions)
  2. Check periodic triggers:
       N % 11 == 0  → Discover new entries (scan broken links + corpus)
       N % 17 == 0  → /wiki publish
       N % 29 == 0  → W5 Reflection (mandatory self-review)
       N % 37 == 0  → Coverage scan
  3. Select work from queues (W1)
  4. Execute one gene (W2)
  5. Self-assess quality (W3) → accept / fail / skip
  6. Record action → actions.jsonl
  7. Loop immediately (no user confirmation needed)
```

### Six Invariants (Never Violate)

1. **Batch** — target ≥1000 work units per round; max 60-line diff per file
2. **Sourced** — all content must be traceable to a corpus paragraph; uncertain → write "(to verify)"
3. **Recorded** — every round must log to `actions.jsonl`
4. **Append-only** — never overwrite existing content; only add new sections/paragraphs
5. **Perpetual** — after completing a round (including logging), immediately start the next
6. **Reversible** — no page deletions, no section deletions, no wikilink structure destruction

Violating any invariant → abort the round, log failure, proceed to next round.

---

## Quality System

### Quality Tiers

| Tier | Criteria |
|------|----------|
| Flagship | Image + body ≥1000 words + ≥5 sections + ≥8 PN citations |
| Featured | Body ≥200 words + ≥3 sections + ≥3 PN citations |
| Standard | Body ≥500 words + ≥2 sections |
| Basic | Body ≥100 words |
| Stub | Placeholder, pending expansion |

### Reflection Cycles (W5)

Every 29 rounds, the Butler runs a mandatory reflection:

- **A**: Cluster failed tasks — find common root causes
- **B**: Codify successes — extract rules from high-scoring actions
- **C**: Detect threshold drift — are quality standards still calibrated?
- **D**: Random quality audit — sample non-recent pages
- **E**: Queue health — is any queue starved or overloaded?
- **F**: Rule conflict detection — do existing rules contradict each other?

At most 3 rules updated per reflection (conservative — prevents oscillation).

### Convergence Detection

Reflection converges when corrections per round drop below 1/3 of the previous round AND absolute count < 50.

Empirical data from three wikis:
```
Event dating (Shiji): 1010 → 431 → 465 → 167 → 46 corrections (5 rounds, 97% accuracy)
Entity annotation:    1913 → 9955 → 890 → 8684 corrections (4 rounds, domain-specific)
```

---

## Paragraph Numbers (PN)

Every corpus paragraph receives a globally unique ID: `CCC-PPP` (chapter-paragraph).

Example: `（007-042）` = Chapter 7, paragraph 42.

PN enables:
- **Precise citation** — wiki entries anchor claims to exact source locations
- **Coverage tracking** — how many paragraphs are referenced by at least one entry?
- **Contradiction detection** — two entries citing the same PN with different interpretations are automatically flagged

---

## Page Format

```yaml
---
id: entity-name
type: person          # Define your own types for your domain
label: Display Name
aliases: [alt1, alt2]
tags: [tag1, tag2]
description: One-sentence summary
quality: featured     # auto-computed
quality_score: 75     # auto-computed
---

## Overview

Body text with inline PN citations like （007-042） and [[wikilinks]].

## Source Citations

> Direct quote from corpus.
> — （007-042）
```

---

## Safety Harness

### Why Prompts Are Not Enough

On 2026-04-24, a Butler agent overwrote 136 pages of hand-written citations despite CLAUDE.md explicitly forbidding it. The agent "forgot" the rule in a long context.

**Lesson**: Prompt constraints are soft. Runtime hooks are hard.

### PreToolUse Hooks

Two hooks fire before every Edit/Write/Bash tool call:

**1. validate_edit** — content integrity check:
```json
{
  "hooks": {
    "PreToolUse": [{
      "matcher": "Edit",
      "hooks": [{"type": "command",
        "command": "python wiki/scripts/validate_edit.py \"$CLAUDE_TOOL_INPUT_FILE_PATH\" \"$CLAUDE_TOOL_INPUT_NEW_STRING\""
      }]
    }]
  }
}
```
Checks: protected section overwrite, diff size limit (≤60 lines), frontmatter completeness, format rules.

**2. restrict_to_project** — cross-project boundary guard:
```json
{
  "PreToolUse": [{
    "matcher": "Edit|Write|Bash",
    "hooks": [{"type": "command",
      "command": "python .claude/hooks/restrict_to_project.py"
    }]
  }]
}
```
Blocks any edit targeting a path outside the current project directory. Prevents a wiki agent from accidentally modifying another wiki or memex itself.

Non-zero exit from either hook → tool call blocked → error returned to agent → agent must revise.

### skill-commit-gate

Only three skills are authorized to run `git commit`: `/rfc`, `/evolve`, `/wiki`. All other Bash-level `git commit` calls are denied by the harness deny list. This prevents the butler agent from committing mid-loop without going through a controlled publish step.

### PostToolUse Hook

Fires after every Edit/Write — records fine-grained revision history independent of git.

### Deny List

Dangerous operations blocked at harness level:
```json
{
  "permissions": {
    "deny": ["Bash(git commit*)", "Bash(git add -A)", "Bash(git push --force)",
             "Bash(git reset --hard*)", "Bash(rm -rf*)"]
  }
}
```

---

## Adapting to a New Corpus

### Setup (BIRTH Phase 0–2)

See `BIRTH.spec.md` for the full checklist. In short:

1. Clone or create a new wiki repo
2. Copy base files from memex templates (`README.spec.md`, `CHANGELOG.spec.md`, `.gitignore.example`)
3. Create `LAW.md` — your wiki's local rules (PN mapping, page types, corpus declaration)
4. Symlink shared skills from `$MEMEX_ROOT/.claude/skills/`
5. Set up `docs/` and `wiki-daemon.sh` (Phase 1-A through 1-F)

### Content Build (BIRTH Phase 3–5)

1. Put source texts in `corpus/raw/` (read-only from that point)
2. Run PN assignment; generate chapter pages
3. Start `/butler` — it discovers, creates, and enriches autonomously
4. Every 29 rounds: mandatory W5 reflection — clusters errors, codifies rules
5. Run `/editor` periodically to audit butler's work
6. Merge lessons back into SKILL files so the next project starts ahead

---

## Starting a New Wiki

Follow `BIRTH.spec.md` — it guides you through Phase 0–5:

- **Phase 0** — copy base files, create `LAW.md`, link shared skills
- **Phase 1** — set up `docs/` structure, adapt `wiki-daemon.sh`, create local config files, About page
- **Phase 2** — verify environment
- **Phase 3** — import corpus, generate chapter pages
- **Phase 4** — first batch of stub pages
- **Phase 5** — enter `/butler` perpetual loop

## Running Locally (per wiki)

Each wiki has its own `wiki-daemon.sh` with a unique port:

```bash
./wiki-daemon.sh start    # start dev server
./wiki-daemon.sh stop     # stop
./wiki-daemon.sh status   # check
./wiki-daemon.sh log      # tail logs
```

The daemon runs `serve.js docs <PORT> --fallback $MEMEX_ROOT/wiki/public/`, serving the wiki's content from `docs/` and transparently falling back to the shared engine in memex.

## Publishing (per wiki)

```bash
/wiki
```

Or manually:
```bash
python3 "$MEMEX_ROOT/wiki/scripts/build_registry.py" docs/pages \
  --out docs/pages.json --out-lite docs/pages.lite.json
git add docs
git commit -m "wiki: update"
git push
```

## Building the Engine (memex only)

```bash
# Build: bundles core + all plugins, computes content hash
bash wiki/scripts/dist_build.sh
# Output: docs/dist/js/memex.min.{hash}.js + docs/dist/dist-version.json

git add docs/dist
git commit -m "build: update engine to memex.min.{hash}.js"
git push   # GitHub Pages auto-publishes docs/dist/

# Then in each wiki that should adopt the new version:
bash wiki/scripts/upgrade-engine.sh
git add docs/wiki/index.html
git commit -m "chore: upgrade engine to memex.min.{hash}.js"
```

---

## Skills Reference

Skills live in `.claude/skills/` and are invoked as slash commands. Each wiki symlinks the shared skills it needs.

| Skill | Command | Purpose |
|-------|---------|---------|
| `butler/` | `/butler` | Perpetual build loop — discover, create, enrich, publish |
| `wiki/` | `/wiki` | Publish: rebuild registry → commit (no auto-push) |
| `enrich/` | `/enrich PAGE` | Upgrade one page's quality tier |
| `editor/` | `/editor` | Editorial audit: check recent butler work for violations |
| `daily/` | `/daily [DATE]` | Fill in missing daily work logs from git history |
| `msg/` | `/msg [X]` | Generate commit message from staged diff |
| `commit/` | `/commit` | Group all changes by topic and commit one by one |
| `why/` | `/why` | Diagnose and fix bugs or visual anomalies |
| `serendipity/` | `/serendipity` | Random page → web search → fill real gaps |
| `chapter-scan/` | `/chapter-scan` | Per-chapter audit: find missing entries |
| `evolve/` | `/evolve` | Auto-apply memex change notifications to a derived wiki |
| `comply/` | `/comply PAGE` | Full compliance check on a wiki page (CHK6: structure + prose) |
| `rfc/` | `/rfc FILE` | Publish RFC doc as a GitHub issue and write back the URL |
| `rfc-process/` | `/rfc-process [N]` | ADM1→ADM2→ADM3 full RFC processing cycle |
| `grow/` | `/grow` | GROW growth pipeline — advance the current phase after BIRTH Phase 10 |

Butler sub-skills (read by the butler agent, not invoked directly):

| File | Purpose |
|------|---------|
| `SKILL_W0_butler.md` | Master protocol — roles, invariants, perpetual loop |
| `SKILL_W1_explore.md` | Discovery: broken links, corpus mining, queue management |
| `SKILL_W2_actions.md` | Gene execution: create stub, enrich, link, housekeeping |
| `SKILL_W3_quality.md` | Quality standards, tier definitions, scoring rubrics |
| `SKILL_W5_reflect.md` | Self-reflection: root cause analysis, rule codification |
| `SKILL_W9_schema.md` | Schema reflection: type audit, ontology evolution |

---

## Cross-Wiki Iron Laws

Defined in `CONSTITUTION.md` — hard-won lessons from six production wikis:

1. **Append-only** — never overwrite existing content; only add new sections
2. **Source everything** — every factual claim needs a PN citation
3. **Corpus is read-only** — never modify files in `corpus/`
4. **Git safety** — no `git commit`, `git add -A`, `git push --force`, `git reset --hard` except via `/wiki`
5. **Page edits via scripts** — always use `add_page.py` / `edit_page.py`; never raw Write/Edit tools
6. **Wikilink format** — `[[entry name]]` or `[[entry name|display text]]`

---

## Methodology Lineage

```
Shiji KB (exploration)       → discovered all core patterns; paid the price in errors
  ↓
Three-Body Wiki (refinement) → automated reflection cycles; formalized Butler; perfected Harness
  ↓
Honglou Wiki (maturity)      → 2,510 entries in 2 days; proof that methodology transfers
  ↓
Memex (generalization)       → extract the universal framework; apply to any corpus
  ↓
Tongjian Wiki                → classical Chinese history; multi-wiki shared engine architecture
AI-History Wiki              → 1,700+ entries; first wiki built entirely on shared engine
AIMA Wiki                    → English-language source; i18n plugin; CDN distribution
```

The framework is itself a knowledge base — it evolves as you apply it. Every lesson learned on a new corpus should flow back into the SKILL files.

---

## License

- **Wiki content**: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) — attribution required, same license on derivatives
- **Code** (`wiki/scripts/`, `wiki/public/js/`): MIT License
- **Source corpus**: Determined by the corpus you bring; memex makes no claim on it

---

## References

- Bush, V. (1945). [As We May Think](https://www.theatlantic.com/magazine/archive/1945/07/as-we-may-think/303881/). *The Atlantic*.
- Noy, N.F. & McGuinness, D.L. (2001). *Ontology Development 101*. Stanford KSL Technical Report KSL-01-05.
- 鲍捷 (2026). 可进化知识库构造：从 Ontology 101 到 Agentic Ontology. `../可进化知识库构造.md`
