---
id: NEW1-create-page
group: NEW
wu: 100
diff_limit: 60行
sources: [shiji-kb]
applicable: true
scope: general
tags: [template, type-system]
born: 2026-05-10
---

# NEW1 create-page — 新建页面

**定义**：从语料中提取证据，新建一个 basic 或 standard 级页面。建页时必须先查找并加载对应类型的图式模板，以保证页面结构与质量基线一致。

## 前置条件

- 目标页面文件不存在
- 语料搜索命中 ≥ 3 条（basic 级可降至 2 条）
- 词条已在 queue.md P1 或 P2

## 执行步骤

### Step 1 — 语料搜索

搜索语料，收集命中段落及其 PN（至少 3 处 PN，basic 级可降至 2 处）：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "{实体名}" --max 10
```

> ⚠️ 只能使用 corpus_search.py 返回的 PN，禁止自行推导。

### Step 2 — 加载类型模板

确定词条的 `{type}` 后，按优先级查找模板：

```
local/template/{type}-{cat}-schema.md   # 细分类型模板（优先）
local/template/{type}-schema.md          # 通用类型模板
local/template/concept-schema.md         # 最终 fallback
```

```bash
# 检查模板是否存在
ls local/template/{type}*.md 2>/dev/null || echo "使用 fallback: concept-schema.md"
```

若 EVV5/EVV6 已更新模板，使用最新版本。将模板作为正文骨架，用语料内容填充占位符，删除无内容的可选节。

### Step 3 — 起草页面内容

依据模板和语料，提炼：身份/定义、关键事件/作用、关联词条。

**最低要求（basic 档）**：frontmatter + 1 段导语 + 2 个 h2 节 + ≥2 处 PN + ≥3 个 wikilink

**standard 档额外要求**：

| 要求 | 标准 |
|------|------|
| PN 引注 | ≥3 处，指向具体段落 |
| Wikilink | Related 节均指向已存在页面 |
| Frontmatter | 类型专属字段全部填写，`quality: standard` |
| 内容 | 各节有实质内容，无 `{placeholder}` 残留 |

### Step 4 — 写入并重建注册表

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/add_page.py" {slug} - \
  --summary "add: {type} {label}" << 'EOF'
[frontmatter + 正文]
EOF
```

### Step 5 — QUO7 PN 格式质检

对新建页面执行 PN 格式检查并自动修复——拦截逗号合并、半角括号等违规格式（CONSTITUTION §7.1）：

```bash
python3 "$MEMEX_ROOT/wiki/scripts/butler/pn_format_lint.py" {slug} --fix
```

若有自动修复（脚本输出 `Fixed:`），重新记录修订历史：

```bash
REVISION_LOG="docs/wiki/history/{bucket}/{slug}.md"
if [ -f "$REVISION_LOG" ]; then
  python3 "$MEMEX_ROOT/wiki/scripts/record_revision.py" \
    docs/wiki/pages/{bucket}/{slug}.md \
    --summary "fix: QUO7 auto-fix PN format"
fi
```

## 后置检查

- frontmatter 含 id/type/label/description/quality
- 无捏造内容（每个断言可在语料中找到依据）
- ≥ 2 条 wikilink 指向已有页面
- 注册表已更新

## 模板体系

类型模板由 **MTD3**（W9 反思轮）从高质量词条归纳，存放于 `local/template/`；每次建页后若发现模板不适配，记录供下次 EVV5/MTD3 更新参考。
