# RFC-memex-0011: skills/atomic/ 代码示例 glob → rglob 适配分桶结构

- **Source wiki**: memex
- **Target**: `skills/atomic/*.md`（25 个文件，约 40 处）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/50

## Problem

RFC-aima-0037 已将 `wiki/scripts/` 下的实际脚本（28 个文件，38 处）从 `.glob("*.md")` 改为 `.rglob("*.md")`，但 `skills/atomic/` 下的原子动作 spec 文件中的代码示例未同步修复。

这些 spec 文件的代码示例会被 butler 和 wiki 建设者复制到各 wiki 中实际使用。分桶后（pages/ 迁移至桶子目录），这些示例代码会静默失败——扫描结果为空但不报错，导致操作无效。

已确认问题分布（2026-05-17 审计）：

| 问题类型 | 文件数 | 处数 |
|---------|--------|------|
| `.glob("*.md")` 非递归 | 22 | 35 |
| Shell 命令 `pages/*.md` | 5 | 8 |
| **合计** | **25** | **~43** |

代表性问题示例：

```python
# HKP35-orphan-pn-merge.md
pages.glob('*.md')          # 分桶后返回空集

# FIX10-pn-format-repair.md
pathlib.Path(pages_dir).glob('*.md')   # 同上
```

```bash
# RCH8-chapter-overview.md
for f in wiki/public/pages/*.md; do    # 分桶后无匹配

# SCN19-zero-revision-discovery.md
ls wiki/public/pages/*.md | xargs      # 同上
```

## Root cause

`skills/atomic/` 的代码示例与 `wiki/scripts/` 的实际脚本独立维护，RFC-aima-0037 只修了脚本层，未触及 spec 层，造成两者不一致。

## Proposed change

### 1. Python 代码示例：glob → rglob

对所有 spec 文件中的 `.glob("*.md")` 和 `.glob('*.md')` 做批量替换：

```python
# 修改前
pages.glob('*.md')
pathlib.Path(pages_dir).glob('*.md')
Path('wiki/public/pages').glob('*.md')

# 修改后
pages.rglob('*.md')
pathlib.Path(pages_dir).rglob('*.md')
Path('wiki/public/pages').rglob('*.md')
```

章节专属模式（`glob("第???.md")`、`glob("第*章.md")`）同样需要改为 `rglob`，因为分桶后章节页也在子目录中。

### 2. Shell 命令：glob → find

```bash
# 修改前
ls wiki/public/pages/*.md | xargs ...
for f in wiki/public/pages/*.md; do ...

# 修改后
find wiki/public/pages -name "*.md" | xargs ...
find wiki/public/pages -name "*.md" | while read f; do ...
```

### 3. 受影响文件列表

```
skills/atomic/HKP35-orphan-pn-merge.md
skills/atomic/HKP13-format-check.md
skills/atomic/HKP22-page-format-check.md
skills/atomic/HKP31-fix-dash-density.md
skills/atomic/HKP34-high-citation-enrich.md
skills/atomic/FIX6-cot-text-repair.md
skills/atomic/FIX10-pn-format-repair.md
skills/atomic/FIX11-compound-wikilink-merge.md
skills/atomic/FIX12-backfill-revision-history.md
skills/atomic/FIX15-frontmatter-wikilink-repair.md
skills/atomic/FIX16-wikilink-false-positive-purge.md
skills/atomic/LNK13-wikilink-bonding.md
skills/atomic/LNT11-footnote-completeness.md
skills/atomic/LNT12-non-latin-ocr.md
skills/atomic/PRE5-schema-migrate.md
skills/atomic/PRE16-image-table-transcription.md
skills/atomic/QUO9-empty-bracket-repair.md
skills/atomic/QUO10-cross-chapter-pn-verify.md
skills/atomic/BLK6-external-link-migrate.md
skills/atomic/SCN22-entity-scan-pipeline.md
skills/atomic/RFT3-segment-paragraphs.md
skills/atomic/RFT4-chapter-cross-link.md
skills/atomic/RCH8-chapter-overview.md
skills/atomic/SCN19-zero-revision-discovery.md
skills/atomic/LNT5-table-format-lint.md
```

## Alternatives considered

**方案 A：在 spec 文件顶部加"分桶注意"说明，不改代码**  
维护成本高，使用者仍会复制错误代码，治标不治本。

**方案 B：只修 wiki/scripts/ 实际脚本，spec 保持原样作为"概念示意"**  
已被 RFC-aima-0037 否定——spec 代码示例实际上被复制使用，不是纯概念文档。
