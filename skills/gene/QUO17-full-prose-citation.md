---
id: QUO17-full-prose-citation
group: QUO
wu: 25
diff_limit: 每轮≤10篇全文引用
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 对重要诏令/奏疏/史论等整篇散文进行不截断的全文引用，避免断章取义；含全文引用的特殊格式规范（blockquote嵌套+PN标注）；2026-05 实践
tags: []
born: 2026-05-12
---

# QUO17 full-prose-citation — 整篇散文/诏令全文引用

**定义**：对历史典籍中具有独立完整性的散文体文献（诏令、奏疏、史论、传文等）执行不截断的全文引用，使用特殊格式标注原文与译注，避免因引用截断导致的断章取义问题。

## 与普通 blockquote 引用（QUO 系列）的区别

| | QUO1-15（标准引用） | QUO17（全文引用） |
|--|-----------------|----------------|
| 引用长度 | 1-5行关键语句 | 全篇不截断 |
| 适用场景 | 佐证某一观点 | 文献本身是主要内容 |
| 格式 | 单层 blockquote | 嵌套 blockquote + 分段标注 |
| 文献类型 | 任意 | 诏令/奏疏/史论/传记等完整文本 |

## 适用场景判断

```python
def should_use_full_citation(text_length: int, text_type: str,
                              is_primary_content: bool) -> bool:
    """
    判断是否应使用全文引用
    """
    # 诏令、奏疏类：通常完整引用
    if text_type in ['诏令', '奏疏', '策书', '制书', '敕书']:
        return True
    
    # 史论类（臣光曰）：如果是词条主要内容
    if text_type in ['史论', '臣光曰'] and is_primary_content:
        return True
    
    # 短文（500字以内）完整引用更合适
    if text_length <= 500 and is_primary_content:
        return True
    
    # 超长文本（>1000字）分段引用
    if text_length > 1000:
        return False  # 应使用 QUO7 精选重点段落
    
    return False
```

## 全文引用格式规范

```markdown
## 原文

::: full-citation
> **〔诏令名称/题目〕**（NNN-PPP）

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。

>
> 第一段原文……
>
> 第二段原文……
>
> 第三段原文……
:::

## 译注

> **白话译文**（可选，对文言程度较深的文本）
>
> [现代汉语翻译]

## 文献价值

[说明此文献的历史意义和学术价值]
```

## 多段诏令的特殊处理

```python
def format_full_prose_citation(text: str, pn: str,
                                title: str = '') -> str:
    """
    将整篇散文格式化为全文引用块
    """
    # 分段处理（按段落分隔符）
    paragraphs = [p.strip() for p in text.split('\n\n') if p.strip()]
    
    if not paragraphs:
        return ''
    
    # 构建 blockquote
    lines = []
    if title:
        lines.append(f'> **〔{title}〕**（{pn}）')
        lines.append('>')
    
    for i, para in enumerate(paragraphs):
        # 每段作为独立 blockquote 段落
        lines.append(f'> {para}')
        if i < len(paragraphs) - 1:
            lines.append('>')  # 段间空行
    
    return '\n'.join(lines)
```

## 与 NEW22 的协同

```
NEW22（历史名句）+ QUO17（全文引用）往往配合使用：
- 名句词条中，在"出处"节用 QUO17 给出完整原文语境
- 避免名句脱离上下文被误解

例：
[[以人为镜]] 词条 → 出处节用 QUO17 引用唐太宗悼魏征的完整段落
[[贞观之治]] 词条 → 引用唐太宗的完整诏书
```

## ai-history 适用性

历史性科学文献的全文引用：
- 图灵 1950 年论文摘要全文（QUO17）+ 关键句（NEW22）
- 香农《通信的数学理论》摘要
- 麦卡锡 Dartmouth 提案全文
- Minsky 和麦卡锡的经典辩论记录

## WU 说明

25 WU（原文定位 5 WU + 分段处理 5 WU + 格式化 5 WU + 译注撰写 10 WU）。