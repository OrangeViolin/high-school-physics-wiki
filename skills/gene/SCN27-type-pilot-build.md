---
id: SCN27-type-pilot-build
group: SCN
wu: 60
diff_limit: 每次建 1 个 pilot 页（≤80 行），选页表更新≤1 行
sources: [corpus]
scope: general
applicable: true
priority: H-P1
tags: [pilot, type-system, build, quality-baseline]
post: EVV5
---

# SCN27 type-pilot-build — 类型 Pilot 选页与建页

**定义**：在 butler 批量内容生产启动前，为每种主要词条类型从语料中选出信息最丰富的 1 个实体，按类型模板建立 `standard` 质量示范页，完成后触发 EVV5 进行结构反思与模板进化。

对应 BIOS.spec.md Phase 8-A（选页）和 Phase 8-B（建页）。

## 触发条件

以下任一满足时执行：
- BIOS Phase 7 完成，尚未执行任何 pilot 建页
- 类型体系新增类型，该类型尚无 pilot 页

## 执行流程

### Step 1 — 确认待处理类型

读取 `BIOS.md` Phase 8-A 选页表，找出尚未建页的类型（Slug 列为空）：

```bash
grep -A 999 "8-A" local/BIOS.md | grep "^|" | grep -v "Slug\|---\|(slug)" | head -20
```

若所有类型均已建页，输出"SCN27：所有类型 pilot 已完成，直接触发 EVV5"，跳至 Step 6。

每次执行只处理 **1 个类型**（WU 限制）。选优先级：未建页类型中依赖最少的基础类型优先。

### Step 2 — 选页（Phase 8-A）

对当前处理的类型，从语料中选 1 个最适合的实体：

**选页标准**：
- 语料中被多章节讨论（PN 来源跨 ≥2 章）
- 有完整定义、算法描述或历史叙述
- 在其他页面中被频繁提及（预期 wikilink 多）
- 不选 chapter / list / overview 等元数据类型页

**搜索语料**：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/corpus_search.py" . "{类型关键词}" --limit 10
```

选定后更新 `BIOS.md` Phase 8-A 表格对应行（填写 Slug、词条名、主要 PN 来源、选页理由）。

### Step 3 — 定位语料 PN（Phase 8-B Step 1）

从语料章节文件搜索至少 3 处可引注的 PN：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/corpus_search.py" . "{实体名}" --limit 10
```

记录 PN 列表（格式：`NNN-PPP`）备用。

### Step 4 — 建页（Phase 8-B Steps 2–3）

读取类型模板：`local/template/<type>-schema.md`（无专属模板则用 `concept-schema.md`）。

按模板节结构写实质内容，每节至少 1–2 段，嵌入 PN 引注。

**质量要求（standard 档）**：

| 要求 | 标准 |
|------|------|
| 语言 | 符合 `local/config.md` 中 `WIKI_LANG` 指定语言 |
| 内容 | 各节有实质内容，无 `{placeholder}` 残留 |
| PN 引注 | ≥3 处，指向具体段落 |
| Wikilink 目标 | Related 节链接均指向已存在页面 |
| Frontmatter | 类型专属字段全部填写，`quality: standard` |

建页命令：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/add_page.py" {slug} - \
  --summary "pilot: add {type} {label}" << 'EOF'
---
id: {slug}
type: {type}
label: '{label}'
quality: standard
description: '{one-sentence definition}'
...（类型专属字段）
---

# {label}

{one-sentence definition}

## Overview
...

## Related

- [[...]]

## Source Citations

> ...
> — （NNN-PPP）
EOF
```

### Step 5 — 本地验证（Phase 8-B Step 4）

```bash
./wiki-daemon.sh restart
```

在浏览器打开 `http://localhost:<PORT>#{slug}`，逐项确认：
- [ ] Infobox 字段正确显示，无缺失/undefined
- [ ] PN 引注格式正确，插件可渲染
- [ ] Wikilink 可跳转（已存在页面不报 404）
- [ ] 节结构完整，无渲染异常

验证通过后在 `BIOS.md` Phase 8-B 对应 checkbox 打勾。

### Step 6 — 判断是否继续

检查是否还有未建页的类型：

- **有**：记录当前进度，返回 Step 1 执行下一个类型（下一轮 butler 调用时处理）
- **无**：所有 pilot 页建完，**触发 EVV5**（type-pilot-reflect）

```
→ 所有类型 pilot 建完，触发 EVV5-type-pilot-reflect
```

## 输出清单

| 产出 | 位置 |
|------|------|
| Pilot 页（standard） | `docs/wiki/pages/{bucket}/{slug}.md` |
| 选页表更新 | `local/BIOS.md` Phase 8-A |
| 建页进度勾选 | `local/BIOS.md` Phase 8-B |

## 后置动作

**所有类型 pilot 建完后**，必须执行 `EVV5-type-pilot-reflect`：

EVV5 基于本基因产出的 pilot 页执行结构审查（识别 wiki 特有必选节）、质量评估（SCN14）、未链接实体扫描、模板进化、memory 固化。SCN27 只负责"选页与建页"，EVV5 负责"反思和进化"。

## 执行日志

每个类型建页完成后，写入独立日志文件。

**文件路径**：`logs/gene-express/YYYY-MM-DD-SCN27-R{R}-{type}-{slug}.md`

辅助信息规则：`{type}` 为词条类型，`{slug}` 为建页 slug（可截短至 20 字符）。

例：`2026-05-18-SCN27-R3-concept-backpropagation.md`

**日志模板**：

```markdown
# SCN27 type-pilot-build R{R} — {type}：{label}

- **日期**: YYYY-MM-DD
- **Wiki**: <wiki-name>
- **轮次**: R{R}
- **类型**: {type}
- **Slug**: {slug}
- **词条名**: {label}

## 选页依据

- 主要 PN 来源：Ch.NN §N.N（共 N 处）
- 选页理由：{理由}

## 建页结果

- quality: standard
- PN 引注：{N} 处
- Wikilink：{N} 个，均指向已存在页面

## 本地验证

- [ ] Infobox 字段无缺失/undefined
- [ ] PN 引注插件正常渲染
- [ ] Wikilink 无 404
- [ ] 节结构完整

## 待审核问题（若有）

> 若有模板不适配、PN 找不到等问题，在此说明。无则删除本节。
```

## WU 说明

60 WU（选页+语料搜索 10 / 内容写作 30 / 建页+验证 15 / 进度记录 5）。
