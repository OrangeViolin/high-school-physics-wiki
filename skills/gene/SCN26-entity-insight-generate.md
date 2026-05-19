---
id: SCN26-entity-insight-generate
group: SCN
wu: 30
diff_limit: 只写 insight_queue.md，diff ≤20行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: H-P3（每10轮）
tags: [discover, entity]
born: 2026-05-18
---

# SCN26 entity-insight-generate — 实体关联洞察生成

**定义**：主动提出实体间的关联假设，检索古籍原文和知识图谱寻找证据，将有价值的洞察写入 `wiki/logs/butler/insight_queue.md`，驱动新页面创建或已有页面增补。洞察发现不是等待任务分配，而是主动提问"这两个实体之间有没有还未被表达的知识连接？"

与 SCN18（`scope: literary-fiction`，发现文学隐藏内容）的区别：SCN26 面向古籍史学 wiki，发现实体间的史实关联，侧重可证伪的历史关系假设。

## 8 类洞察类型

| 类型标记 | 问题模式 | 示例 |
|---------|---------|------|
| `COLLAB` | A 与 B 是否在同一政治场域共事？ | 刘肥与曹参都在齐国，关系如何？ |
| `CONFLICT` | A 与 B 有无直接冲突或竞争？ | 张仪与苏秦真的势不两立？ |
| `LINEAGE` | A 与 B 是否有师承、亲缘或传承关系？ | 孔子弟子中谁承继了礼学？ |
| `COMPARE` | A 与 B 在类似处境下有何异同？ | 商鞅与吴起的变法命运为何相似？ |
| `CHAIN` | A→B→C，中间的 B 角色是什么？ | 刘邦封韩信→韩信封陈豨→陈豨叛乱 |
| `BLANK` | 史书提到 A 做了 X，但接受者/影响者 B 无页面 | 范雎献计，秦昭王的反应未被 wiki 表达 |
| `CROSSREF` | 同一人物在 N 个章节分别出现，全貌是什么？ | 郦食其在高祖本纪/郦生陆贾列传/齐世家各扮演什么角色？ |
| `ANOMALY` | 史书某段记载与常识或其他章节矛盾，为何？ | 太史公评"项羽无政治才能"，但军事成就如何解释？ |

## 3 种生成方法

### 方法 A：共现分析（轻量，每10轮自动运行）

```bash
# 同章出现 ≥3 次但无 wikilink 互连的实体对
python3 wiki/scripts/butler/insight_scan.py --mode cooccur --top 10
```

### 方法 B：时空重叠分析

```bash
# 生卒年/任职期重叠但无关系记录的人物对
python3 wiki/scripts/butler/insight_scan.py --mode overlap --top 10
```

### 方法 C：主动思考（处理页面时随机触发）

当前处理某页面时，用以下 4 个问题自问：
1. 这个人物的同时代人是谁？他们是否有互动记载？
2. 这个事件的受益者/受害者还有谁未被 wiki 表达？
3. 这段话提到 A，紧接着提到 B，他们的关联是否已建立？
4. 有没有两个功能相似的历史人物（同为谋士/同为将领）值得比较？

## 洞察条目格式

写入 `wiki/logs/butler/insight_queue.md`：

```markdown
## 洞察假设 #NNN

**假设**：[一句话陈述，如"战国纵横家普遍有出身低微→权贵的成长轨迹"]

**类型**：COLLAB / CONFLICT / LINEAGE / COMPARE / CHAIN / BLANK / CROSSREF / ANOMALY

**来源**：方法A自动 / 方法B自动 / 方法C主动

**证据线索**：
- 已观察到：[支持假设的初步证据，含章节引用]
- 待验证：[需要检索的关键词/PN段落]

**优先级**：P1（有 ≥2 条初步证据）/ P2（仅 1 条线索）

**状态**：open
```

## 执行步骤

1. 选择一种生成方法（轮次末尾用方法 A/B；处理页面时用方法 C）
2. 获得候选实体对或问题
3. 初步检索原文：
   ```bash
   python3 wiki/scripts/butler/corpus_search.py "实体A" --max 10
   python3 wiki/scripts/butler/corpus_search.py "实体B" --max 10
   ```
4. 判断是否有至少 1 条证据线索支持假设
5. 有证据 → 按格式写入 insight_queue.md；无证据 → 丢弃
6. 每轮最多写入 3 条洞察假设

## 后置检查

- 每个条目包含：假设/类型/来源/证据/优先级/状态 六个字段
- 有初步证据的条目才写入（避免纯猜测）
- 未直接修改任何 wiki 页面
- diff ≤ 20 行（只写 insight_queue.md）
