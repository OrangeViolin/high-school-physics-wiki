# RFC-memex-0029: 清理 `wiki/public/` 过时路径引用

- **Status**: implemented
- **Date**: 2026-05-25
- **Source wiki**: memex
- **Target**: 全仓库

---

## Problem

`page_utils.py` 已将页面数据的规范路径定义为 `docs/wiki/`（`get_public()`），但全仓库仍有 50+ 文件引用旧路径 `wiki/public/`。这些引用散落在四个层面，影响程度不同：

1. **脚本 docstring/注释**（22 个 .py 文件，约 30 处）：代码实际通过 `page_utils` 使用正确路径，但 docstring 写的是旧路径，误导读者。
2. **共享 skill 文件**（`.claude/skills/*/SKILL.md`，7 个 skill，约 20 处）：`json.load(open('wiki/public/pages.json'))` 等硬编码路径——**实际执行时会读取错误的路径**，是功能性 bug。
3. **BIRTH.spec.md**（2 处数据路径 + 5 处引擎路径）：数据路径已过时，引擎路径正确。
4. **ref/spec/**（16 个文件，约 50 处）：规范文档中的路径示例，年代久远未同步。不影响执行，影响文档准确性。

---

## Inventory

### A. 脚本 docstring 过时（代码正确，注释误导）

共 22 个文件，均为 docstring/注释中写 `wiki/public/pages/` 或 `wiki/public/pages.json`，实际代码通过 `page_utils.get_pages()`/`get_registry()` 使用正确路径。

| 文件 | 处数 | 说明 |
|------|------|------|
| `wiki/scripts/add_page.py` | 1 | docstring 写 `wiki/public/pages/<slug>.md` |
| `wiki/scripts/backfill_recent.py` | 3 | 注释写 `wiki/public/history/`、`recent.lite.jsonl` 等 |
| `wiki/scripts/batch_fetch_portraits.py` | 1 | 提示信息中的参考命令 |
| `wiki/scripts/build_chapter_pages.py` | 1 | 注释 |
| `wiki/scripts/build_list_pages.py` | 1 | docstring |
| `wiki/scripts/build_registry.py` | 1 | docstring |
| `wiki/scripts/build_static_categories.py` | 2 | docstring |
| `wiki/scripts/chapter_scan_progress.py` | 2 | help text 默认值 |
| `wiki/scripts/cleanup_orphan_files.py` | 1 | docstring 示例 |
| `wiki/scripts/compute_knowledge.py` | 2 | docstring |
| `wiki/scripts/content_gap_analysis.py` | 1 | docstring 示例 |
| `wiki/scripts/create_missing_redirects.py` | 1 | docstring 示例 |
| `wiki/scripts/create_person_pages.py` | 1 | 注释 |
| `wiki/scripts/dedup_wiki_pages.py` | 1 | docstring 示例 |
| `wiki/scripts/fmt_md_tables.py` | 1 | docstring 示例 |
| `wiki/scripts/init_security.py` | 1 | 注释 |
| `wiki/scripts/lint_section_position.py` | 1 | docstring |
| `wiki/scripts/migrate_schema.py` | 1 | docstring |
| `wiki/scripts/normalize_xhtml_links.py` | 1 | docstring |
| `wiki/scripts/pn_coverage_mapping.py` | 1 | docstring 示例 |
| `wiki/scripts/quality_assessment_7d.py` | 1 | docstring 示例 |
| `wiki/scripts/scan_missing_type.py` | 3 | help text + 注释示例 |

> **修复方式**：逐文件替换 docstring/注释中的 `wiki/public/pages` → `docs/wiki/pages`，`wiki/public/pages.json` → `docs/wiki/pages.json`。不修改实际代码。

### B. 共享 skill 硬编码路径（影响功能）

7 个技能文件的代码（非注释）中硬编码了 `wiki/public/` 数据路径，**没有通过 `page_utils` 解析**。执行时会尝试读取错误的路径。

| Skill | 文件 | 处数 | 具体引用 |
|-------|------|------|---------|
| beaver | `.claude/skills/beaver/SKILL.md` | 2 | `json.load(open('wiki/public/pages.json'))`、`git add wiki/public/pages/<SLUG>.md` |
| chapter-scan | `.claude/skills/chapter-scan/SKILL.md` | 2 | `cat wiki/public/pages/第N章.md`、`json.load(open('wiki/public/pages.json'))` |
| chapter-scan | `.claude/skills/chapter-scan/local/config.md` | 1 | `CHAPTER_PAGES_DIR: wiki/public/pages/` |
| editor | `.claude/skills/editor/SKILL.md` | 2 | `git diff HEAD~1 wiki/public/pages/SLUG.md`、`build_registry.py wiki/public/pages` |
| editor | `.claude/skills/editor/local/config.md` | 1 | `PAGES_DIR: wiki/public/pages/` |
| grow | `.claude/skills/grow/SKILL.md` | 1 | `json.load(open('wiki/public/backlinks.json'))` |
| serendipity | `.claude/skills/serendipity/SKILL.md` | 2 | `json.load(open('wiki/public/pages.json'))` ×2 |
| why | `.claude/skills/why/SKILL.md` | 8 | 多处 `wiki/public/pages/` bash 命令（grep、ls、head 等） |

> **修复方式**：将硬编码路径替换为 `docs/wiki/` 前缀，或改为通过 `page_utils` 函数解析。注意 `why` 技能中的路径用于诊断命令，替换后需确保路径指向实际位置。

### C. BIRTH.spec.md

| 行号 | 内容 | 判定 | 修复 |
|------|------|------|------|
| 210 | `$MEMEX_ROOT/wiki/public/` 引擎回退 | ✅ 引擎路径 | 不动 |
| 254 | `$MEMEX_ROOT/wiki/public/index.html.template` | ✅ 引擎文件 | 不动 |
| 277 | `ENGINE_DIR="$MEMEX_ROOT/wiki/public"` | ✅ 引擎目录 | 不动 |
| 488 | `$MEMEX_ROOT/wiki/public/plugins.json` | ✅ 引擎文件 | 不动 |
| 498 | `$MEMEX_ROOT/wiki/public/plugins.json` | ✅ 引擎文件 | 不动 |
| 1348 | `wiki/public/pages.lite.json` | ❌ 数据路径 | → `docs/wiki/` |
| 1807 | `git add wiki/public/backlinks.json` | ❌ 数据路径 | → `docs/wiki/` |

### D. ref/spec/ 文档路径示例（不影响执行）

16 个规范文件，约 50 处路径引用为过时代码示例或目录结构说明。

| 文件 | 处数 | 典型内容 |
|------|------|---------|
| `workflow-book-to-wiki.md` | 11 | 章节页生成命令、目录结构 |
| `meta-framework.md` | 8 | wiki 结构说明、build_registry 示例 |
| `sys-dual-env.md` | 6 | 部署路径说明 |
| `bucket-migration.md` | 4 | 分片迁移示例命令 |
| `semantic-query.md` | 4 | query 示例 |
| `content-i18n.md` | 3 | i18n 路径说明 |
| `workflow-phase-quality-check.md` | 3 | 代码示例 |
| `data-page-bucket.md` | 1 | 目录结构说明 |
| `data-sentence-index.md` | 1 | 数据位置说明 |
| `meta-rfc.md` | 1 | RFC 模板路径 |
| `meta-skill-standards.md` | 1 | 技能规范示例 |
| `quality-citation.md` | 1 | 引用检查命令 |
| `skill-commit-gate.md` | 1 | commit 检查路径 |
| `sys-ports.md` | 1 | 端口说明 |
| `workflow-pdf-to-md.md` | 1 | PDF 转换示例 |
| `workflow-rfc-cycle.md` | 1 | 周期说明 |

---

## Proposed change

### Phase 1: 修复功能性 bug（高优先级）

修复 B 类（7 个 skill 文件）和 C 类（BIRTH.spec.md 2 处数据路径）。这些会影响实际执行或实例化。

### Phase 2: 修复 docstring（中优先级）

修复 A 类（22 个 .py 文件的 docstring/注释）。确保注释与代码一致。

### Phase 3: 同步 ref/spec/（低优先级）

修复 D 类（16 个规范文档）。涉及文件多但仅影响可读性，可批量替换。

### 不动

- `wiki/public/` 作为引擎源文件路径（JS/CSS/plugins）是正确定义，不修改。

---

## Implementation

### Phase 1 实施清单

1. `.claude/skills/beaver/SKILL.md` — `pages.json` 和 `pages/` 路径
2. `.claude/skills/chapter-scan/SKILL.md` + `local/config.md` — pages 路径
3. `.claude/skills/editor/SKILL.md` + `local/config.md` — pages 路径
4. `.claude/skills/grow/SKILL.md` — backlinks 路径
5. `.claude/skills/serendipity/SKILL.md` — pages.json 路径
6. `.claude/skills/why/SKILL.md` — pages/ 路径（8 处）
7. `BIRTH.spec.md` — 行 1348（pages.lite.json）+ 行 1807（backlinks.json）

### Phase 2 实施清单

22 个脚本 docstring/注释替换（`wiki/public/pages` → `docs/wiki/pages`，`wiki/public/data` → `docs/wiki/data` 等）。

### Phase 3 实施清单

16 个 ref/spec/ 文件批量替换。

---

## Rollback

每个文件的改动独立且可逆。如某处替换有误，`git checkout <file>` 恢复单个文件即可。

## Implementation

**Review**: faithful
**Date**: 2026-05-25
**Commits**:
- baojie/memex@3abd671a80f0a7a2c34d5c3ab2eaa5552f08dd86: implement RFC-memex-0029: 全仓库 wiki/public/ → docs/wiki/ 数据路径统一
