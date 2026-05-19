---
id: FIX9-quote-attribution-audit
group: FIX
wu: 40
diff_limit: 每轮≤20条引文校验
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body wiki 发现 Butler 生成的引文存在三类问题：PN 错误（引文在错误章节）、归因错误（话语归属错误人物）、虚构引文（语料中根本不存在）；需系统性校验；2026-04 实践
tags: [detect, audit, citation, fix, hallucination]
born: 2026-05-12
---

# FIX9 quote-attribution-audit — 引文溯源与归因审计

**定义**：对 wiki 页面中的引文（`::: quote` 块及正文引用）进行三层次审计：(1) PN 定位准确性，(2) 发言人归因正确性，(3) 引文文本在原始语料中实际存在。检测并修复错误，删除虚构引文。

## 为什么需要此动作

LLM 生成引文时存在系统性错误：
- **PN 错误**：引文确实存在，但 PN 标记指向错误章节（如实际在第3章但标了第5章）
- **归因错误**：引文存在，但归属的人物不是实际发言者（对话中张冠李戴）
- **幻觉引文**：引文完全是 LLM 编造的，语料中根本不存在

这三类问题的危害递增：PN 错误影响导航，归因错误扭曲理解，幻觉引文是虚假信息。

## 数据源

所有层次的查询统一使用 `data/pn-source.json`：

```python
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_data_dir

WIKI_ROOT = get_wiki_root()
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)
```

## 三层审计流程

### 第一层：PN 存在性校验

```python
def verify_pn_exists(pn: str) -> bool:
    """验证 PN 在 pn-source.json 中是否存在。"""
    return pn in pn_source
```

### 第二层：文本相似度校验

```python
def verify_quote_text(quote_text: str, pn: str, threshold: float = 0.7) -> dict:
    """验证引文文本与 pn-source.json 对应段落的相似度。"""
    if pn not in pn_source:
        return {'status': 'pn_not_found'}

    corpus_text = pn_source[pn]
    quote_chars = set(quote_text)
    corpus_chars = set(corpus_text)
    overlap = len(quote_chars & corpus_chars) / max(len(quote_chars), 1)

    return {
        'status': 'found' if overlap >= threshold else 'mismatch',
        'overlap': overlap,
        'corpus_excerpt': corpus_text[:200]
    }
```

### 第三层：全语料搜索（幻觉检测）

```python
def search_quote_in_corpus(quote_text: str, min_match_chars: int = 10) -> list:
    """
    在 pn-source.json 全语料中搜索引文文本。
    找到则返回所有匹配的 PN；找不到则为幻觉引文。
    """
    key_phrase = quote_text[:min_match_chars]
    matches = [
        {'pn': pn, 'excerpt': text[:100]}
        for pn, text in pn_source.items()
        if key_phrase in text
    ]
    return matches  # 空列表 = 幻觉引文
```

## 引文审计工作流

```
对每条引文：
  step1: verify_pn_exists(pn)
    → 失败: 标记 "PN不存在"，进入 step3
    → 成功: 进入 step2

  step2: verify_quote_text(text, pn)
    → 相似度 >= 0.7: ✅ 通过
    → 相似度 < 0.7: 标记 "文本不匹配"，进入 step3

  step3: search_quote_in_corpus(text)
    → 找到1个匹配: 修复 PN 到正确位置
    → 找到多个: 人工选择最相关的
    → 找到0个: 标记 "幻觉引文"，删除或替换
```

## 归因审计

```python
def verify_speaker(pn: str, expected_speaker: str) -> dict:
    """在 pn-source.json 对应段落中验证发言人是否出现。"""
    if pn not in pn_source:
        return {'status': 'pn_not_found'}
    para_text = pn_source[pn]
    if expected_speaker in para_text:
        return {'status': 'speaker_confirmed'}
    return {
        'status': 'speaker_not_found',
        'para_excerpt': para_text[:300]
    }
```

## 修复策略

| 问题类型 | 修复操作 | 是否需要人工 |
|---------|---------|------------|
| PN 指向错误 | 更新 PN 到搜索结果 | 多匹配时人工选择 |
| 发言人归因错误 | 更正引文中的说话者 | ✅ 需要人工 |
| 幻觉引文（短） | 删除该 `::: quote` 块 | 建议人工确认 |
| 幻觉引文（长）| 替换为真实相关引文 | ✅ 需要人工 |

## 与 QUO10 的关系

- **QUO10**（cross-chapter-pn-verify）：检查 PN 语义是否与词条主题一致（"此段落是否适合引用来说明X"）
- **FIX9**（quote-attribution-audit）：检查引文是否真实存在（"此引文是否真的在这个位置"）
- 执行顺序：先 FIX9（存在性），再 QUO10（语义相关性）

## WU 说明

40 WU（含 PN 存在性校验 5 WU + 文本相似度校验 10 WU + 全语料搜索 12 WU + 归因审计 5 WU + 修复写入 8 WU）。每增加 10 条引文 +8 WU。
