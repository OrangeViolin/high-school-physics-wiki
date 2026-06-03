---
id: NEW36-seed-showcase-build
group: NEW
wu: 60
diff_limit: 单次 ≤5 页，单轮总投入 ≤15 页
sources: [ai-history, aima, shiji-kb, three-body, honglou, tongjian]
scope: general
applicable: true
priority: H-P0
tags: [pilot, seed, quality-baseline, build, birth]
post: EVV5
born: 2026-06-02
related_summary: summary/premium-seed-pages.md
---

# NEW36 seed-showcase-build — 首批精品样板页打造

**定义**：在 wiki 早期（词条 < 50、批量发现 SCN1 尚未开启）阶段，集中投入打造 10–15 页 `quality: featured` 样板，覆盖 3–5 种核心类型，作为后续大规模建页的质量基线与模板溯源。**与 SCN27 的区别**：SCN27 是 Phase 8 的滚动循环（每类型 5×3 轮），NEW36 是 Phase 7 与 Phase 8 之间的一次性「奠基投入」，目标是先把"样板池"建起来，让 SCN27 后续每轮都有清晰参照。

详细方法论见 `skills/gene/summary/premium-seed-pages.md`。

## 触发条件

满足任一即触发：
- BIRTH Phase 7 试验章完成，进入 Phase 8 前未先做奠基投入
- 词条总数 < 50 且 `quality: featured` 页数 < 类型数 × 2
- 用户显式要求"打造首页样板/精品页"
- enrich / butler 发现批量建页质量低落，溯源至缺乏样板参照

## 前置检查

```bash
# 1. LAW.spec.md 中 frontmatter 字段集（type / quality / aliases / description / tags / seealso）必须已固定
grep -E '^### .*Frontmatter|^### .*字段' LAW.md LAW.spec.md 2>/dev/null

# 2. 章节原文页（type: chapter）已可被 corpus_search 命中
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "<任一核心实体>" --max 3

# 3. ref/template/ 是否已有任何类型模板（有则警告：本 gene 应在模板固化之前）
ls ref/template/ 2>/dev/null
```

任一未满足，先补，再执行本 gene。

## 执行流程

### Step 1 — 选 3–5 个核心类型

打开 `LAW.md` §四「页面类型」表，选 3–5 个 wiki 最重要的类型（必含 `person` 与至少一个非人物类型）。常见组合：

| Wiki 类别 | 推荐核心类型 |
|----------|------------|
| 历史/纪传 | person, event, location, list |
| 文学/小说 | person, location, concept, event |
| 学术/技术 | concept, person, application, list |
| 哲学/思想 | concept, person, work, school |

记入本轮日志「核心类型」节。

### Step 2 — 每类型选 2–4 个高反链实体

对每个核心类型，执行：

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "<候选实体>" --max 20
```

**选页判据**（三项全满足才入选）：

1. **高反链密度**：corpus 命中 ≥ 10 段
2. **类型代表性**：是该类型的典型形态，不是边缘/罕用案例
3. **跨类型可达**：与已选样板间有 `seealso` 关系，避免孤岛

最终入选 10–15 页，类型分布形如：person × 4 / event × 3 / location × 3 / concept × 3。

### Step 3 — 先写日志计划，再动笔

创建本轮日志 `logs/birth/SHOWCASE-r{N}.md`：

```markdown
# Showcase 奠基 r{N}（YYYY-MM-DD）

## 核心类型
person, event, location, concept

## 本轮 12 页清单

| # | slug | 类型 | 主要 PN 源 | 选页理由 | 拟互引样板 |
|---|------|------|-----------|---------|----------|
| 1 | 林黛玉 | person | 003-001, 003-027, 023-... | 主角，反链密度最高 | 贾宝玉, 大观园 |
| ... | | | | | |

## 八要素自检模板
（每页建好后填）
| slug | FM | 导语≥3链 | H2 章节 | blockquote≥2 | 结构化元素 | 链密度 | seealso | 被引≥2 |
```

**日志先于执行**：清单未写完不动笔；BIRTH.md 只更新 R 编号，明细只进日志。

### Step 4 — 逐页建页（套八要素）

对清单中每页：

```
[ ] 1. frontmatter 完整：type, quality: featured, description (40–100 字), aliases, tags
[ ] 2. 开篇导语 1–2 段，含 ≥3 个 wikilink 引向其他样板页
[ ] 3. H2 章节 3–6 个，单章 200–400 字（递进而非堆叠）
[ ] 4. 至少 2 处 blockquote 原著引文，带 PN 引注
[ ] 5. 至少 1 处结构化元素（表格 / 列表 / ::: image）
[ ] 6. 内部 wikilink 密度 ≥ 每 200 字 1 个
[ ] 7. 章尾 seealso 列表，引向同类型与跨类型样板
[ ] 8. 跨样板互引：本页被 ≥2 个其他样板 wikilink 指向
```

H2 章节按类型选骨架（见 summary §3.1）：

| 类型 | H2 骨架 |
|------|--------|
| person | 身世 / 思想或贡献 / 重要关系 / 关键事件 / 影响与评价 |
| concept | 定义 / 历史脉络 / 关键变体 / 应用 / 与相邻概念关系 |
| event | 背景 / 经过 / 关键人物 / 后果 / 史料与考辨 |
| location | 地理沿革 / 重要建筑或景观 / 关联人物 / 关联事件 / 文化意涵 |
| overview/list | 引言 / 分类维度 / 条目列表 / 关键节点 / 索引导航 |

每页建好后立即在日志「八要素自检」表填一行，任一项不满足必须补到满足才进入下一页。

### Step 5 — 触发 EVV5 反思（每 5 页一次）

每完成 5 页，按 `EVV5-type-pilot-reflect` 流程对本批 5 页做结构反思，识别共性结构与薄弱处。EVV5 输出进入本轮日志「反思」节。

### Step 6 — 全部完成后触发 EVV6 元反思

10–15 页全部完成后，按 `EVV6-type-template-meta-reflect` 跨类型归纳出 `ref/template/<type>.md` 模板，作为 Phase 8 后续 SCN27 滚动建页的底模。

## 完成判据

- [ ] 10–15 页 `quality: featured` 已建
- [ ] 八要素自检表每行全 ✓
- [ ] 至少跑过 2 次 EVV5（每 5 页一次）
- [ ] EVV6 已固化出至少 3 个类型模板
- [ ] 样板间互引图无孤岛（每页被引 ≥2）

未满足任一项不得宣告本 gene 完成，亦不得开 SCN1 / NEW14 等批量建页。

## 反模式

| ❌ | ✅ |
|----|---|
| 分散建 50 个 stub 凑数量 | 集中 10–15 页打磨到 featured |
| 边建边定 frontmatter 字段 | 先固化 LAW.spec 字段集再建页 |
| 跳过 EVV5/EVV6，直接进 SCN27 | 必须反思后才进入 Phase 8 滚动 |
| 样板页之间互不引用 | 强制 seealso 互引、被引 ≥2 |
| 用训练知识替代原文 | 每段断言走 corpus_search → PN 标注 |

## 与相关 gene 关系

| 关系 | gene | 说明 |
|------|------|------|
| 前置 | NEW2 / BIRTH Phase 7 | 章节原文页与试验章先于本 gene |
| 同期 | NEW1 | 本 gene 调用 NEW1 实际写页 |
| 后置（必须）| EVV5 | 每批 5 页后反思 |
| 后置（必须）| EVV6 | 全部完成后固化模板 |
| 后置（衔接）| SCN27 | 本 gene 完成后进入 Phase 8 滚动 |
| 后置（升级）| SCN14 / enrich | 后期持续升档存量页 |
