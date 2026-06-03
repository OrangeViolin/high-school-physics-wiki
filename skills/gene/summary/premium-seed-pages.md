# 高质量样板页打造方法论

> 跨 wiki 实践提炼：在词条总数 < 50 的早期阶段，如何用少量精雕页面奠定后续大批量建页的质量基线。
>
> 调查样本：ai-history、aima、shiji-kb、three-body、honglou、tongjian
> 形成时间：2026-06-02

---

## 1. 为什么需要样板页

样板页（seed showcase）在 wiki 早期承担三个职责：

| 角色 | 说明 |
|------|------|
| **质量锚点** | 后续批量建页（NEW1）的结构、深度、引文密度参照物 |
| **导航入口** | 首页/精选区展示，建立读者首次印象 |
| **模板溯源** | 经反思（EVV5/EVV6）固化为类型模板（`ref/template/<type>.md`） |

three-body wiki 的 798 个 featured 页占总词条 56%，说明"样板化"机制可贯穿全周期，但**前 10–20 页是杠杆最大的一次投入**——错过早期窗口，后续批量页会沿袭低质量惯性。

---

## 2. 选页策略：少而精，覆盖类型骨架

### 2.1 数量与多样性

| 维度 | 早期建议 | 出处 |
|------|---------|------|
| 首批样板页总数 | 10–15 页 | honglou/three-body 第一个建页 commit 即 10 页一次性投入 |
| 覆盖类型数 | 3–5 种 | person + concept + location + event + list 中至少 3 种 |
| 每类型样板数 | 2–4 页 | 单类型样板太少不足以归纳模板共性 |

### 2.2 选实体的三个判据

**(a) 高反链密度**——该实体在原文/语料中被反复提及，未来必然成为大量页面的链接目标。
- honglou 首批：林黛玉、贾宝玉、薛宝钗、大观园、木石前盟
- 实操：先跑 `corpus_search.py "<候选实体>" --max 20`，命中 ≥ 10 段者优先

**(b) 类型代表性**——该实体应能代表所属类型的典型形态，便于反思时归纳类型模板。
- aima 首批 person 页选了 Turing、McCarthy 等学派奠基人；不选边缘人物
- 反例：选罕用人名做 pilot，反思无法泛化

**(c) 跨类型可达**——首批样板之间应有 `seealso` 链路相连，避免孤岛。
- shiji-kb：列传人物 ↔ 本纪事件 ↔ 世家国家三类首批互链，形成最小知识图谱

---

## 3. 打磨标准：八要素

每个样板页须满足以下八项（不满足者不进首批）：

```
[ ] 1. frontmatter 完整：type, quality: featured, description (40–100 字), aliases, tags
[ ] 2. 开篇导语 1–2 段，含 ≥3 个 wikilink 引向其他样板页
[ ] 3. H2 章节 3–6 个，单章 200–400 字（递进而非堆叠）
[ ] 4. 至少 2 处 blockquote 原著引文，带 PN 引注
[ ] 5. 至少 1 处结构化元素（表格 / 列表 / ::: image）
[ ] 6. 内部 wikilink 密度 ≥ 每 200 字 1 个
[ ] 7. 章尾 seealso 列表，引向同类型与跨类型样板
[ ] 8. 跨样板互引：本页被 ≥2 个其他样板 wikilink 指向（避免孤页）
```

### 3.1 章节骨架（按类型）

| 类型 | 推荐 H2 序列 |
|------|------------|
| `person` | 身世 / 思想或贡献 / 重要关系 / 关键事件 / 影响与评价 |
| `concept` | 定义 / 历史脉络 / 关键变体 / 应用 / 与相邻概念关系 |
| `event` | 背景 / 经过 / 关键人物 / 后果 / 史料与考辨 |
| `location` | 地理沿革 / 重要建筑或景观 / 关联人物 / 关联事件 / 文化意涵 |
| `overview/list` | 引言 / 分类维度 / 条目列表 / 关键节点 / 索引导航 |

### 3.2 引文密度参考

- ai-history 早期样板：每 5–8 句 1 个 wikilink 或外引
- three-body 样板：每 3–5 句 1 个内链或 PN
- 阈值不是越高越好——超过每 2 句 1 个会导致阅读断裂

---

## 4. 执行节奏：build → reflect → templatize

### 4.1 节奏图

```
Phase 7（试验章 / pilot 章节页）
    ↓
Phase 8 Round 1：选 3–5 个核心类型，各建 2–4 页样板（NEW1 / SCN27 r1）
    ↓
人工评估 + EVV5 单批反思（识别共性结构、薄弱处）
    ↓
Phase 8 Round 2：补完类型多样性，引入边缘案例（SCN27 r2）
    ↓
EVV5 r2 反思
    ↓
Phase 8 Round 3：跨类型互引补齐（SCN27 r3）
    ↓
EVV6 元反思：归纳出 ref/template/<type>.md
    ↓
Phase 9 起，批量建页一律以 ref/template/ 为底
```

### 4.2 关键约束

- **日志先于执行**：每轮 5 页清单先写日志（slug + PN 源 + 选页理由），再动笔
- **反思不可跳过**：每 5 页一次 EVV5，每类型 3 轮后一次 EVV6
- **批量晚于样板**：未完成首批 10–15 页 + 至少一次 EVV6 元反思，禁止开 SCN1 / NEW14 等批量发现/索引建页

---

## 5. 跨 wiki 共性总结

| 实践 | ai-history | aima | shiji-kb | three-body | honglou | tongjian |
|------|-----------|------|----------|-----------|---------|---------|
| 首个建页 commit 页数 | 分散 | 分散 | 逐章 | 10 | 10 | 294 章 + 55 词条 |
| 含 `quality: featured` 标记 | 否 | 否 | 否 | 是 | 是 | 否 |
| 章节原文先行 | 否 | 否 | 是 | 是 | 是 | 是 |
| frontmatter 字段在首批前已固定 | 是 | 是 | 是 | 是 | 是 | 是 |
| 首批后立即跑 EVV5/反思 | 否 | 部分 | 否 | 是 | 是 | 是 |

**强共性**：
1. 章节原文页（type: chapter）作为可索引基础设施，先于实体页
2. frontmatter 约定（type/quality/aliases/seealso）在建第一页**之前**写入 LAW.spec
3. 成批投入（10 页 / commit）远优于零散建页——zero-momentum 期最需要 critical mass

**有效但孤例**：
- `quality: featured` 显式标记（three-body / honglou 用，其他不用）—— 推荐推广
- corpus_search 选页前置（tongjian 走章节驱动，其他靠人选）—— 推荐工具化

---

## 6. 与现有 gene 的映射

| 阶段动作 | 对应 gene |
|---------|----------|
| 章节原文页（type: chapter）批量导入 | NEW2 / BIRTH Phase 5–7 |
| 选 pilot 实体 | NEW36 seed-showcase-build（本方法论新增）→ 早期一次性；SCN27 → 后续滚动 |
| 单类型 5 页建页 | NEW1 + SCN27 |
| 单轮反思 | EVV5 type-pilot-reflect |
| 跨类型元反思 + 模板固化 | EVV6 type-template-meta-reflect |
| 模板复用建批量页 | NEW25 / NEW26 / NEW28 / NEW33 等类型化建页 gene |
| 升档存量页到 featured | enrich skill + SCN14 premium-quality-matrix |

---

## 7. 反模式（不要做）

| ❌ 反模式 | ✅ 替代 |
|----------|--------|
| 早期分散建 50 个 stub 页凑数量 | 集中精力 10 页打磨到 featured |
| frontmatter 字段边建边补 | LAW.spec.md 先定字段集再建页 |
| 一开始就跑 SCN1 大规模发现 | 先 10–15 样板 + EVV6，再开 SCN |
| 样板页互不引用 | 强制 seealso 互引建图谱 |
| 不写 PN 引文，只复述训练知识 | 每段断言来自 corpus_search 命中段 |

---

## 8. 调度建议

| 频率 | gene | 触发条件 |
|------|------|---------|
| BIRTH Phase 8 起，每 5 页一次 | NEW36 / SCN27 + EVV5 | Phase 8 进度表 |
| 每 3 轮（≈15 页）一次 | EVV6 | 单类型 r3 完成 |
| 任意时刻补样板 | NEW36 | featured 页数 < 类型数 × 2 |
| 季度审视 | SCN14 | featured 页饱和度 < 阈值 |
