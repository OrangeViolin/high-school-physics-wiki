---
id: SCN27-type-pilot-build
group: SCN
wu: 80
diff_limit: 每次建 5 个 pilot 页（每页≤80 行）
sources: [corpus]
scope: general
applicable: true
born: 2026-05-18
priority: H-P1
tags: [pilot, type-system, build, quality-baseline]
post: EVV5
---

# SCN27 type-pilot-build — 类型 Pilot 批量建页

**定义**：Phase 8 循环的建页单元。每次执行针对**同一类型**从语料中选出 5 个代表性实体，按类型模板建立 `standard` 质量示范页，完成后触发 EVV5 对本批次进行反思。每种类型执行三轮（r1/r2/r3），每轮各建 5 页，三轮结束后触发 EVV6 元反思。

对应 BIRTH.spec.md Phase 8 循环中的建页环节。

## 触发条件

- Phase 8 启动，当前类型尚有未完成的轮次（r1/r2/r3）
- 人工审核上一轮 EVV5 日志通过后，继续同一类型下一轮

## 执行流程

### Step 1 — 确认当前类型与轮次

读取 `local/BIRTH.md` Phase 8 进度表，确认：
- 当前处理的类型 `{type}`
- 当前轮次 `{round_in_type}`（r1 / r2 / r3）

```bash
grep -A 20 "Phase 8 进度" local/BIRTH.md | head -20
```

若本轮日志文件已存在（中断续跑），跳至 Step 3 直接读日志执行。

### Step 2 — 选页并先写日志计划

从语料中为当前类型选出 5 个尚未建页的实体：

**选页标准**：
- 语料中有实质性内容（定义/算法/历史叙述），被 ≥2 章讨论
- 尚无对应 wiki 页面（避免重建）
- r2/r3 轮次优先选 r1 未覆盖的子领域或边缘案例，增加多样性

**搜索工具**：
```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "{类型关键词}" --max 20
```

选定后，**立即创建本轮日志文件**（路径见"执行日志"节），在"本轮建页计划"表中填写 5 个实体的 slug、词条名、主要 PN 来源、选页理由。

> **日志先于执行**：具体建哪些页，记录在日志里，不写入 BIRTH.md。BIRTH.md 只更新轮次状态（R 编号 + 进行中/完成）。

### Step 3 — 读日志并逐页建页

读取本轮日志文件中的"本轮建页计划"表，按计划逐行执行。

读取类型模板：`local/template/{type}-schema.md`（无则用 `concept-schema.md`；若 EVV5/EVV6 已更新模板，使用最新版本）。

对 5 个实体逐一执行：

**3-A 定位语料 PN**（每页至少 3 处）：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "{实体名}" --max 10
```

> ⚠️ **只能使用 corpus_search.py 返回的 PN，禁止自行推导。**
> 搜索结果中的 `[PN=NNN-PPP]` 是章节页已有锚点，直接取用即可。
> 不得通过行号计算、段落计数或 `ln2pn.py` 自行生成 PN——那些方法只在 PRE7 阶段使用，建页时严禁调用。
> 如果搜索结果不足 3 处，换用更宽泛的关键词（英文别名、缩写等）继续搜，而不是自己补造 PN。

**3-B 建页**：
```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/add_page.py" {slug} - \
  --summary "pilot: add {type} {label} (r{round_in_type})" << 'EOF'
---
id: {slug}
type: {type}
label: '{label}'
description: '{one-sentence definition}'
quality: standard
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

**质量要求（standard 档）**：

| 要求 | 标准 |
|------|------|
| 语言 | 符合 `WIKI_LANG` 指定语言 |
| 内容 | 各节有实质内容，无 `{placeholder}` 残留 |
| PN 引注 | ≥3 处，指向具体段落 |
| Wikilink | Related 节链接均指向已存在页面 |
| Frontmatter | 类型专属字段全部填写，`quality: standard` |

### Step 4 — 批量本地验证

```bash
./wiki-daemon.sh restart
```

对 5 个页面逐一在浏览器检查：
- [ ] Infobox 字段无缺失/undefined
- [ ] PN 引注插件正常渲染
- [ ] Wikilink 无 404
- [ ] 节结构完整，无渲染异常

验证通过后，在本轮日志文件的建页结果表中逐行填写验证结果（✓/✗）。

### Step 5 — 更新 BIRTH 进度并等待审核

在 `local/BIRTH.md` Phase 8 进度表中，将本轮状态从"进行中"更新为"待审核"，并填写日志文件路径（供人工审核时查阅）。

**暂停，等待人工审核**。审核通过后由人工触发 EVV5。

## 输出清单

| 产出 | 位置 |
|------|------|
| Pilot 页 ×5（standard） | `docs/wiki/pages/{bucket}/{slug}.md` |
| 本轮执行日志（计划+结果） | `logs/gene-express/YYYY-MM-DD-R{R}-SCN27-{type}-r{n}.md` |
| BIRTH 进度状态更新 | `local/BIRTH.md` Phase 8（仅状态，无页面详情） |

## 后置动作

每轮 SCN27 完成后 → 触发 **EVV5**（对本批 5 页反思，更新模板）。

三轮（r1+r2+r3）全部完成后 → EVV6 读取三份 EVV5 日志做元反思。

## 执行日志

**文件路径**：`logs/gene-express/YYYY-MM-DD-R{R}-SCN27-{type}-r{round_in_type}.md`

例：`2026-05-18-R3-SCN27-concept-r1.md`、`2026-05-20-R7-SCN27-concept-r2.md`

日志文件分两阶段写入：**Step 2 写计划，Step 4 补结果**。

**日志模板**：

```markdown
# SCN27 R{R} — {type} 第 {round_in_type} 轮（5 页）

- **日期**: YYYY-MM-DD
- **Wiki**: <wiki-name>
- **轮次**: R{R}（{type} 第 {round_in_type} 轮）
- **类型**: {type}
- **使用模板**: `local/template/{type}-schema.md`（{版本日期}）

---

## 本轮建页计划（Step 2 填写，执行前）

| # | Slug | 词条名 | 主要 PN 来源 | 选页理由 |
|---|------|--------|------------|---------|
| 1 | {slug1} | {label1} | Ch.NN×N处 | {理由} |
| 2 | {slug2} | {label2} | Ch.NN×N处 | {理由} |
| 3 | {slug3} | {label3} | Ch.NN×N处 | {理由} |
| 4 | {slug4} | {label4} | Ch.NN×N处 | {理由} |
| 5 | {slug5} | {label5} | Ch.NN×N处 | {理由} |

---

## 执行结果（Step 4 填写，建页后）

| # | Slug | PN引注 | Wikilink | Infobox | 整体 |
|---|------|--------|---------|---------|------|
| 1 | {slug1} | ✓ N处 | ✓ N个 | ✓ | ✓ |
| 2 | {slug2} | ✓ N处 | ✓ N个 | ✓ | ✓ |
| 3 | {slug3} | ✓ N处 | ✓ N个 | ✓ | ✓ |
| 4 | {slug4} | ✓ N处 | ✓ N个 | ✓ | ✓ |
| 5 | {slug5} | ✓ N处 | ✓ N个 | ✓ | ✓ |

## 建页中发现的模板问题

> 建页过程中发现模板不适配的地方，供 EVV5 参考。无则删除本节。

## 待审核问题

> 需人工确认的内容或疑问。无则删除本节。
```

## WU 说明

80 WU（选页×5 15 / 建页×5 45 / 验证 15 / 日志 5）。
