---
id: SCN28-wanted-discover
group: SCN
wu: 40
diff_limit: queue.md ≤ 20行新增
sources: [wikilinks, corpus]
scope: general
applicable: true
born: 2026-05-20
tags: [discover, scan, wikilink, broken-link, wanted, llm]
---

# SCN28 wanted-discover — 红链与 LLM 词条发现

**定义**：执行两阶段发现——先用 `discover_wanted.py` 扫描 broken wikilinks（红链），再由 Butler 直接读取 `type:chapter` 页面正文，发现值得建立词条的实体；结果经 Phase 3 反思与 SCN6 质量门过滤后写入 queue.md。是 W1 三大食物源（源A/源B）的标准执行基因，也是 SCN1-discover 的具体实现。

## 与相关基因的关系

| | SCN1-discover | SCN7-wanted-pages-scan | SCN28-wanted-discover |
|---|---|---|---|
| 定位 | 抽象发现流程（泛称） | 大规模批量操作后效扫描 | **常规轮次的标准发现基因** |
| 触发 | 每 11 轮自动 | 批量操作（BLK）后 | 每 11 轮自动（实现 SCN1） |
| 工具 | 未指定 | `discover_wanted.py --top 100 --json` | `discover_wanted.py --top 60` + LLM 读页面 |
| 输出 | queue.md | `wanted_pages.json` + queue.md | queue.md |

## 执行步骤

### Phase 1 — 红链扫描（源B · Broken Wikilinks）

```bash
python3 wiki/scripts/butler/discover_wanted.py --top 60
```

扫描全库所有 `[[wikilink]]`，统计指向不存在页面的引用次数，返回频率排行。脚本内部已用 jieba 过滤明显截断的候选词。

**入队规则**：

| 引用次数 | 优先级 |
|---------|--------|
| ≥ 3 次  | P1 create |
| 1–2 次  | P2 stub |

### Phase 2 — LLM 词条发现（源A · corpus）

若 Phase 1 返回候选 < 10 条，对每个 `type:chapter` 页面逐一阅读正文，直接发现值得建立词条的实体。

**操作**：读取 `type:chapter` 页面的正文（去掉 frontmatter 和已有 `[[]]` 标注的词），判断其中哪些词条：

- 人名、地名、机构名、作品名
- 专有概念、技术术语、算法、理论
- 重要历史事件、项目名称

……尚未在 wiki 中建立独立页面（用 `corpus_search` 或文件存在性确认）。

**入队规则**：

| 出现/重要程度 | 决策 |
|-------------|------|
| 多章反复出现 | P1 create |
| 单章重要实体 | P2 stub |
| 一笔带过     | P3 或跳过 |

### Phase 3 — 候选词反思

在写入 queue.md 之前，对每个候选词逐一判断：

1. **完整性**：该词是否完整？（如"伯特兰"可能是"伯特兰·罗素"的截断 → 补全或跳过）
2. **独特性**：该词在本 wiki 叙事中是否有独特含义？（`东西`、`论文`、`方法` 等通用词 → 跳过）
3. **可建页性**：`corpus_search` 能检索到该词 ≥ 2 次？若不能 → 降级或跳过

通过反思的候选继续 Phase 4；未通过的记录原因并丢弃。

### Phase 4 — 质量门与写入

1. 对通过 Phase 3 的候选执行 SCN6 质量门过滤
2. 去重：同一 target 已在 queue.md 中 → 跳过
3. 去重：target 已有对应页面 → 跳过
4. 按优先级追加到 queue.md 对应节

## queue.md 写入格式

```markdown
- [ ] P1 create | 词条A | person | 红链 ×8 次
- [ ] P1 create | 词条B | concept | LLM 发现，多章出现
- [ ] P2 stub   | 词条C | event   | 红链 ×2 次
```

## 后置检查

- queue.md 有新增条目，无重复
- 未将已有页面重复入队
- SCN6 过滤日志中记录被拒绝的候选数量

## 相关

- [SCN1-discover](SCN1-discover.md) — 抽象发现流程（SCN28 是其具体实现）
- [SCN6-source-quality-gate](SCN6-source-quality-gate.md) — 质量门
- [SCN7-wanted-pages-scan](SCN7-wanted-pages-scan.md) — 大规模后效扫描
- [W1 探索与队列](../../SKILL_W1_Butler探索队列.md) — 食物源定义
