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

1. **A Butler agent** — a perpetual-loop AI agent that reads a corpus and writes wiki pages
2. **A skill system** — structured English skill documents that the agent executes
3. **A quality pipeline** — automatic scoring, reflection cycles, and convergence detection
4. **Safety harness** — Claude Code hooks that enforce hard constraints at the tool-call layer
5. **A static SPA frontend** — zero-dependency wiki viewer, deployable to GitHub Pages

Plug in any text corpus. Define your entity types. Run `/butler`. The wiki builds itself, reflects on its own errors, and improves over time.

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

---

## Architecture

### Multi-Wiki Shared Engine

Memex uses a **single shared engine** model: the JS/CSS engine lives in `wiki/public/` and is distributed via GitHub Pages CDN. Each derived wiki contains only its own content and local config — no engine code is duplicated.

```
memex (shared engine)                each wiki project
─────────────────────                ────────────────
wiki/public/  ──CDN──►  docs/wiki/index.html (onerror fallback)
  js/core.js                docs/wiki/local/    ← wiki-specific config
  css/main.css              docs/wiki/pages/    ← wiki content
  plugins/                  corpus/             ← source texts (read-only)
                            ref/                ← project docs
docs/dist/    ──jsDelivr──► cdn-base in index.html
  memex.min.js
```

**Engine CDN (GitHub Pages):** `https://baojie.github.io/memex/dist/`
- `memex.min.js` — bundled core engine (ES Module)
- Built with `bash wiki/scripts/dist_build.sh`; published on push to `main`

**Local development:** `wiki-daemon.sh` runs `serve.js` with `--fallback wiki/public/` so local engine files are served transparently without any CDN.

### Repository Layout

```
memex/
├── wiki/
│   ├── public/              # Engine source (JS/CSS/plugins — shared across all wikis)
│   │   ├── js/core.js       # Main engine entry point
│   │   ├── css/main.css
│   │   └── plugins/         # Plugin system
│   ├── server/serve.js      # Dev server with --fallback support
│   └── scripts/             # Build and maintenance scripts
│       ├── dist_build.sh    # Bundle engine → docs/dist/memex.min.js
│       └── build_registry.py
├── docs/dist/               # Built engine artifacts (GitHub Pages source)
│   └── memex.min.js
├── ref/                     # Project reference docs (workflows, specs, architecture)
├── skills/                  # Agent skill definitions
│   ├── SKILL_W0_butler.md   # Butler master protocol
│   ├── SKILL_W1_explore.md  # Discovery and queue management
│   ├── SKILL_W2_actions.md  # Atomic operations
│   ├── SKILL_W3_quality.md  # Quality standards
│   ├── SKILL_W5_reflect.md  # Self-reflection and improvement
│   └── SKILL_W9_schema.md   # Schema reflection
├── CONSTITUTION.md          # Cross-wiki iron laws
├── BIOS.example.md          # New wiki setup guide (Phase 0–5)
├── queue.md                 # Content creation queue (P1/P2/P3)
├── rules.md                 # Accumulated error patterns
└── .claude/
    ├── settings.json        # Harness deny list + hooks
    └── skills/
        ├── butler/          # /butler — perpetual loop
        └── wiki/            # /wiki   — publish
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
  4. Execute one atomic action (W2)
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

### PreToolUse Hook

Fires before every Edit/Write tool call:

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
Non-zero exit → edit blocked → error returned to agent → agent must revise.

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

### Week 0 — Minimum Viable Ontology

1. Put your source texts in `corpus/raw/`
2. Define 3–5 entity types (almost every domain needs: person, place, event)
3. Run PN assignment script on your corpus
4. Process 5–10% of the text; aim for coverage, not perfection
5. Start `/butler`

### Week 1–2 — First Reflection

1. Tally what types appeared most; which boundaries were ambiguous?
2. Identify systematic errors (same mistake repeating across entries)
3. Add correction rules to `rules.md`; update relevant SKILL files
4. Expand entity types as needed — add them to `SKILL_W3_quality.md`

### Week 3+ — Breadth and Depth in Parallel

- Breadth: more corpus coverage
- Depth: quality-tier upgrades for existing stubs
- Every 29 rounds: mandatory W5 reflection
- Merge lessons into SKILL files so the next project starts ahead

---

## Running Locally

```bash
# Start local server (port 1453 by default)
bash wiki/wiki.sh

# Or specify port
bash wiki/wiki.sh 9001
```

Then open http://localhost:1453.

## Publishing

```bash
/wiki
```

Or manually:
```bash
python3 wiki/scripts/build_registry.py wiki/public/pages --out wiki/public/pages.json
python3 wiki/scripts/compute_quality.py
bash wiki/scripts/publish.sh
git add wiki/public docs
git commit -m "wiki: update"
git push
```

---

## Skills Reference

| Skill | Purpose |
|-------|---------|
| `SKILL_W0_butler.md` | Master protocol — roles, invariants, perpetual loop |
| `SKILL_W1_explore.md` | Discovery: scanning broken links, corpus mining, queue management |
| `SKILL_W2_actions.md` | Atomic operations: create stub, enrich, link, housekeeping |
| `SKILL_W3_quality.md` | Quality standards, tier definitions, scoring rubrics |
| `SKILL_W5_reflect.md` | Self-reflection: root cause analysis, rule codification |
| `SKILL_W9_schema.md` | Schema reflection: type audit, ontology evolution |

All skills are English Markdown documents. The agent reads them; humans can read and edit them.

---

## Shared Rules (Cross-Project Iron Laws)

Inherited from `../shared-rules.md` — hard-won lessons from all three wikis:

1. **Append-only** — never overwrite existing content; only add
2. **Source everything** — every factual claim needs a PN citation
3. **Corpus is read-only** — never modify files in `corpus/`
4. **Git safety** — no `git commit`, `git add -A`, `git push --force`, `git reset --hard` except via `/wiki`
5. **Wikilink format** — `[[entry name]]` or `[[entry name|display text]]`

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
