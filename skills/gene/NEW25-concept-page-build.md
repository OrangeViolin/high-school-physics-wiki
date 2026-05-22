---
id: NEW25-concept-page-build
group: NEW
wu: 40
diff_limit: 每轮≤5个概念页
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 按docs/技术概念词条建设工作流.md v1.1建设type=concept/theory/system词条；三类导语写法+发展历程时间表+相关人物节规范；已验证10页迭代；2026-05 实践
tags: []
born: 2026-05-12
---

# NEW25 concept-page-build — 技术概念词条标准化建设

**定义**：按已沉淀的工作流建设 `type=concept`（含 theory/system/algorithm）的技术概念词条，三分类导语写法（算法类/范式类/测试类）和发展历程时间表是区别于人物词条的核心特点。

## 三类导语写法

```python
CONCEPT_TYPES = {
    'algorithm': {
        # 针对具体算法（反向传播、梯度下降等）
        'intro_template': '{算法名}是一种{功能描述}的{技术类型}，由{发明者}于{年份}提出。'
                          '核心思想是{核心思想}，广泛应用于{应用领域}。',
    },
    'paradigm': {
        # 针对研究范式或技术路线（联结主义、符号主义等）
        'intro_template': '{范式名}是{AI研究领域}中的一个主要{思潮/范式/路线}，'
                          '强调{核心主张}，与{对立范式}形成对照。',
        # "提出背景"节改名为"历史语境"
        'background_section': '历史语境',
    },
    'test': {
        # 针对测试/评估方法（图灵测试、MNIST等）
        'intro_template': '{测试名}是用于评估{评估对象}的{测试类型}，'
                          '由{提出者}于{年份}提出，核心标准是{核心标准}。',
    },
}
```

## 标准节结构

```markdown
# {概念名}

{导语段落，≤200字，按三类模板之一}

## 提出背景（算法类/测试类）/ 历史语境（范式类）

[概念被提出时的历史背景、解决的问题]（PN引注）

## 核心原理

[概念的技术原理、工作机制]（PN引注）

## 发展历程

| 年份 | 事件 | 主要人物 |
|------|------|---------|
| 1958 | 感知机提出 | [[弗兰克·罗森布拉特]] |
| 1969 | XOR批判 | [[明斯基]], [[佩珀特]] |
| 1986 | 反向传播复兴 | [[鲁梅尔哈特]], [[辛顿]] |

（此节可选；适用于有明显时间脉络的概念）

## 历史影响

[此概念对AI发展的深远影响]（PN引注）

## 相关人物

- [[发明者姓名]]（提出者）
- [[推广者姓名]]（重要推广者）
- [[批评者姓名]]（提出著名批评）

## 参见

- [[相关概念A]]
- [[相关系统B]]（使用此概念的系统）

## 原文引用

> [书中最重要的原文段落]（NNN-PPP）
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## PN 密度要求

```
最低要求：每个 H2 节至少1个 PN 引注
标准要求：整篇 PN 数 ≥ 5
featured 要求：整篇 PN 数 ≥ 10 + blockquote ≥ 3
```

## 与人物词条的区别

```
概念词条：无生平年表节 / 无人物关系节 / 有发展历程时间表
         "相关人物"只列提出者/推广者，不建人物关系图谱
         
人物词条：有生平年表 / 有人物关系（father/spouse/employer）
         "相关概念"列出人物提出的概念，而非双向图谱
```

## 跨章节概念处理

```python
# 跨多个章节出现的概念需多章 corpus_search，按 PN 前缀过滤
def search_cross_chapter_concept(concept_name: str, chapter_range: list) -> list:
    # corpus_search 返回全库命中，按章节前缀过滤（如 '024-'）
    all_hits = corpus_search(concept_name, max=50)
    results = [h for h in all_hits if any(h['pn'].startswith(f'{ch}-') for ch in chapter_range)]
    return sorted(results, key=lambda x: x['pn'])
```

## WU 说明

40 WU（类型判断+导语起草 10 WU + corpus搜索 10 WU + 正文撰写 15 WU + 原文引用格式化 5 WU）。