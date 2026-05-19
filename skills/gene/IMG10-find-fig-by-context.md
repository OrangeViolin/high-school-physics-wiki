---
id: IMG10-find-fig-by-context
group: IMG
wu: 15
diff_limit: "无（插图为外部资源引用，不改页面结构）"
sources: [aima]
scope: academic-text
applicable: partial
tags: [figure, illustration, image]
born: 2026-05-19
---

# G10 find-fig-by-context — 基于图注+上下文寻找配图

**定义**：为 wiki 页面从教材 chapter 文件中寻找最相关的插图，依据是图注（caption）及其紧邻的正文上下文。只为直接相关的页面配图，无关页面留空。

## 前置条件

- page 不是 stub 级别（quality=stub 不配图）
- 存在可访问的 chapter 文件目录（如 `wiki/pages/ch/`）
- 页面对应的概念在教材中有插图说明

## 执行步骤

### Step 1: 构建插图索引

从所有 chapter 文件中提取插图，对每张图记录：

```python
{
  "fig_num": 168,
  "chapter": 13,
  "file": "images/Fig-168.jpg",
  "caption": "图注文字（alt text 或紧邻的强调文本）",
  "context_before": ["前第3行", "前第2行", "前第1行"],
  "context_after": ["后第1行", "后第2行", "后第3行"]
}
```

提取方法：在 chapter 文件中搜索 `![...](images/Fig-NNN.jpg)` 模式，取匹配行作为插图标记，取该行前 3-5 行和后 3-5 行作为上下文。

> 插图索引可缓存至 `/tmp/fig_index.json`，仅在 chapter 文件更新时重建。

### Step 2: 解析页面核心概念

分析页面内容，提取约 3-8 个核心概念词：

- 从页面 title 和 frontmatter `label` 字段提取首要概念
- 从 H2 章节标题提取次要概念
- 排除 AI 领域通用高频词（model、algorithm、learning、system、data 等）
- 保留领域特定词（Bayesian、reinforcement、probabilistic、convolutional 等）

### Step 3: 计算图-页相关性

对插图索引中的每张图，计算与页面的相关性得分：

```
得分 = match(caption, concepts) × 0.4 + match(context, concepts) × 0.6
```

其中 `match(text, concepts)` = 概念词在文本中出现的比例（去重后）。

上下文权重高于图注，因为：
- 图注通常很短（5-15 词），容易误配
- 上下文提供了更丰富的语义限定
- 图周围的正文明确说明了该图展示什么

### Step 4: 筛选与输出

- 最高分 < 0.3：不配图（无直接相关）
- 最高分 ≥ 0.3：输出候选图列表（最多 3 张，含得分和理由），供人工确认
- 人工确认后写入 1 张（取最高分；避免页面多图）
- 优先配给 algorithm、model、theory 类型页面
- 每次批量配图后必须输出映射表（page_id → fig_num + reason）供审核

### Step 5: 写入页面

在 frontmatter 中追加 `image` 字段：

```yaml
image: images/Fig-NNN.jpg
image_caption: 图注原文
```

图片文件必须已存在于 `docs/wiki/images/` 目录。

## 后置检查

- [ ] `image` 字段存在且格式正确
- [ ] 图片文件实际存在
- [ ] 图注与页面内容直接相关（人工复核）

## 错误案例（教训）

| 错误方式 | 具体表现 | 教训 |
|---------|---------|------|
| 章节级映射 | AC-3 在 Ch.5 → 给 AC-3 配 Ch.5 的图 | 同一章不同节的主题不同，图只属于特定段落 |
| 纯关键词匹配 | Viterbi 匹配到 "activation function" 图 | 关键词重叠但语义无关 |
| 强行配图 | stub 页也配图，图不相关 | 无直接相关就留空 |
| 忽略上下文 | 只看图注不看周围文字 | 图注短，容易误判 |

## 本项目适用性

AIMA 教材有 29 个结构化 chapter 文件，含 428 幅插图，每幅都有明确图注和上下文。适合此基因的场景：

- `algorithm` 页面（如 minimax → Fig-072 博弈树）
- `model` 页面（如 bayesian-network → Fig-168 贝叶斯网）
- `theory` 页面（如 bias-variance-tradeoff → 学习曲线图）
- `person` 页面（书中有人物照片的极少数情况）
- `misc` 页面（概念图，如 agent → Fig-004 智能体交互图）

不适合的场景：
- `stub` 页面（内容太少，无法判断相关性）
- `reference`/`dataset` 页面（教材没有对应插图）
- 某些 `person` 页面（教材没有该人物的插图）

## Test case

**输入**：页面 `bayesian-network`，内容含 "A Bayesian network is a directed acyclic graph..."

**预期**：
- Fig-168（图注："A Bayesian network representing the dependencies..."，相关性得分 ≥ 0.3）排名第一
- 输出候选列表（含得分和理由），等待人工确认后写入 `image: images/Fig-168.jpg`

**反例**（应被过滤）：
- Fig-074（博弈树图，caption: "A game tree for tic-tac-toe"）：与 bayesian-network 无上下文重叠，得分 < 0.3 → 不配图
- Fig-321（激活函数图）：属于 neural network 章节上下文，与 bayesian-network 语义无关 → 不配图
