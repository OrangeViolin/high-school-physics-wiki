---
id: NEW20-idiom-page
group: NEW
wu: 60
diff_limit: 每轮≤8个成语/典故词条
sources: [shiji-kb]
scope: classical-chinese
applicable: true
tags: []
born: 2026-05-12
origin: tongjian wiki 为出自《资治通鉴》的成语（草木皆兵/风声鹤唳/口蜜腹剑/请君入瓮等）建立专项词条，含语料验证和出处结构；2026-05 实践
---

# NEW20 idiom-page — 成语/典故词条专项构建

**定义**：为出自原始语料（或与语料记载事件直接相关）的成语、典故和固定表达建立专项词条，通过语料精确验证出处，以"出处故事+原文引注+词义演变"为核心结构，区别于通用概念词条和名句词条。

## 与相关动作的区别

| | NEW8 quote-page | NEW20 idiom-page |
|--|----------------|-----------------|
| 对象 | 广为引用的哲学/叙事金句 | 语言固化的四字/成语/典故 |
| 入选标准 | 粉丝/读者引用频率高 | 语料中有明确出处故事 |
| 核心内容 | 语境分析+作者意图 | 出处事件+词义固化过程 |
| 验证方式 | 网络引用频率 | corpus_search 字面匹配验证 |
| 页面类型 | type: quote | type: concept |

## 语料验证（必须执行）

```python
def verify_idiom_in_corpus(idiom: str, corpus_search_fn) -> dict:
    """
    验证成语是否真实出现于语料原文（避免"相关典故"被错误认定为出处）
    """
    # 直接字面搜索
    direct_hits = corpus_search_fn(idiom, max=20)
    
    # 近似搜索（成语可能以不同形式出现）
    # 如"草木皆兵"可能以"草木皆为兵"形式出现
    key_chars = idiom[:2]  # 取前两字作为关键词
    context_hits = corpus_search_fn(key_chars, max=10)
    
    return {
        'direct_match': len(direct_hits) > 0,
        'best_pn': direct_hits[0]['pn'] if direct_hits else None,
        'context_hits': context_hits,
        'verdict': 'confirmed' if direct_hits else 'needs_review'
    }
```

## 词条结构模板

```markdown
---
id: 草木皆兵
type: concept
label: 草木皆兵
aliases: [风声鹤唳草木皆兵]
tags: [成语, 东晋, 战役, 典故]
description: 出自《资治通鉴》淝水之战，形容兵败后疑神疑鬼、草木皆以为兵的恐惧心理
dynasty: 东晋
---

# 草木皆兵

"草木皆兵"是出自[[淝水之战]]的汉语成语，形容……

## 出处故事

> [原文段落，verbatim 引用通鉴原文]
> （NNN-PPP）

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


[背景说明：苻坚兵败后逃跑过程中的心理描写]

## 典故人物

- [[苻坚]]——前秦皇帝，此战失败者
- [[谢玄]]——东晋名将，淝水之战指挥者

## 词义演变

- **原义**（通鉴语境）：战败者望风而逃，将草木误认为追兵
- **引申义**（后世）：形容极度恐惧，疑神疑鬼
- **现代用法**：常与"风声鹤唳"连用

## 相关词条

- [[淝水之战]]（出处事件）
- [[苻坚]]（典故主角）
- [[风声鹤唳]]（同源成语）
```

## 入选标准（满足任意两条）

1. 语料中有 verbatim 字面命中（`corpus_search` 直接找到）
2. 语料中有该成语所描述的具体事件段落（即使措辞略有不同）
3. 该成语在后世被广泛引用，且明确注明出自史书原典
4. 该成语所描述的历史事件在 wiki 中有独立词条

## 适用范围扩展

此模式可适用于：
- ai-history 领域术语的出处故事（如"人工智能"一词最早出现的论文语境）
- 科学史名言的典源考证（如"站在巨人的肩膀上"的真实语境）

## WU 说明

60 WU（含语料验证 15 WU + 出处故事梳理 20 WU + 页面撰写 20 WU + 词义演变分析 5 WU）。