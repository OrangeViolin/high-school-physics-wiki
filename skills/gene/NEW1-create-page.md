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

## 前置读 LAW

开始执行前，先阅读目标 wiki 的 LAW.md：
- **§三 段落编号（PN）映射规则** — PN 格式、括号风格、NNN 分配表
- **§五 页面 slug 命名规范** — `WIKI_LANG=zh` 时 slug 必须使用汉字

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

### Step 2.5 — 兜底类型判定（TPG1）

若 Step 2 未找到 `{type}` 模板，**不直接 fallback 到 concept**，先执行 TPG1 判定：

1. 运行 `skills/gene/TPG1-type-classify.md` 的四层优先级链确认 `{type}`
2. 用判定结果重新尝试加载模板（`local/template/{type}-schema.md`）
3. 若仍无匹配模板，最终 fallback 到 `local/template/concept-schema.md`
4. 在 commit 中注明 "TPG1判定：{type}"（如 `TPG1判定：organization`）

```bash
# TPG1 兜底：只有所有模板都不存在时才执行
ls local/template/{type}*.md 2>/dev/null || { echo "TPG1: 兜底类型判定"; ls local/template/concept-schema.md; }
```

### Step 3 — 起草页面内容

> **铁律：每句有据**。正文中的每一句断言必须满足以下条件之一：
> 1. 直接来自 corpus_search.py 命中的某个段落（可转述/拼接）
> 2. 是多个命中段落之间的逻辑推理（须标注推理所依赖的 PN）
> 3. 是 frontmatter 中已填写的元信息（如 origin_region、domestication_date）
>
> **禁止**：
> - 以训练数据中的"常识"替代原文依据
> - 在原文没有给出具体数字时自行填写产量、日期、百分比等数据
> - 编写任何无法标记 PN 来源的断言
>
> 每条断言写完后，在括号中标注其来源 PN。若一段话整合了多处来源，按顺序标注：
> `安第斯山脉独立驯化了马铃薯（005-021），其传播受南北轴线限制（010-036）。`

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

## 后置检查

- frontmatter 含 id/type/label/description/quality；`description` 字段禁止使用半角引号（`"`），应使用中文引号（`「」`）或不加引号
- **无捏造检查（逐句验证）**：正文中的每个断言，都可在 corpus_search.py 命中的段落中找到明确依据。不确定的依据标注 `[citation needed]` 而非假装有 PN
- 每段 prose 至少关联 1 个 PN 引用（导语段落除外）
- ≥ 2 条 wikilink 指向已有页面
- 注册表已更新

## 模板体系

类型模板由 **MTD3**（W9 反思轮）从高质量词条归纳，存放于 `local/template/`；每次建页后若发现模板不适配，记录供下次 EVV5/MTD3 更新参考。
