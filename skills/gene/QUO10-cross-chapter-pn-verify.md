---
id: QUO10-cross-chapter-pn-verify
group: QUO
wu: 20
diff_limit: 每轮≤100条PN核验
sources: [shiji-kb]
scope: general
applicable: true
origin: honglou SKILL_W10l_引文PN一致性.md + SKILL_W7_引文真实性核验.md 两层分工，跨章PN错对应问题频发
tags: [detect, audit, pn, citation, hallucination]
born: 2026-05-12
---

# QUO10 cross-chapter-pn-verify — 跨章 PN 引文一致性核验

**定义**：验证页面中 PN 引注与其对应的 blockquote 引文内容是否语义一致——即 PN 所指向的原文段落确实包含该引文。与 QUO6（格式检查）的区别：QUO6 检查格式合规性，QUO10 检查语义对应关系。

## 与 QUO6 的区别

| | QUO6-pn-verify | QUO10-cross-chapter-pn-verify |
|---|---|---|
| 检查内容 | PN 格式是否合规（章节号范围、括号格式）| PN 所指原文与引文内容是否一致 |
| 触发方式 | 格式巡检 | 怀疑引文错位或跨章引用不准确 |
| 工具依赖 | 正则 | corpus_search（需要访问原文语料）|
| 修复方式 | 改格式 | 改 PN 编号 或 改引文内容 |

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 错误类型

```
类型1 WRONG_PN：PN 指向的段落不含引文关键词
  → 说明 PN 编号本身错了
  → 修复：用引文内容搜索正确的 PN

类型2 FABRICATED_QUOTE：PN 正确，但引文内容与原文不符
  → 说明引文被 AI 改写或捏造
  → 修复：替换引文为原文内容

类型3 NEAR_MATCH：引文与原文相似但有出入（繁简/异体字/节略）
  → 说明是轻微改写
  → 修复：视情况保留或对齐原文
```

## 执行步骤

### 步骤一：提取所有 PN 引文对

```python
import pathlib, re

pages = pathlib.Path('docs/wiki/pages')
pn_pattern = re.compile(r'（(\d{3}-\d{3})）')  # 按项目PN格式调整
quote_pattern = re.compile(r'^> (.+)$', re.MULTILINE)

records = []
for f in pages.rglob('*.md'):
    text = f.read_text()
    # 找每个blockquote块及其紧跟的PN
    blocks = re.split(r'\n(?!> )', text)
    for block in blocks:
        quotes = quote_pattern.findall(block)
        pns = pn_pattern.findall(block)
        if quotes and pns:
            records.append({
                'page': f.stem,
                'quote': ' '.join(quotes),
                'pn': pns[-1]  # 取块内最后一个PN
            })

print(f'共提取 {len(records)} 条 PN-引文对')
```

### 步骤二：语料核验

```python
import json
from pathlib import Path

def load_pn_source(wiki_root: str) -> dict:
    path = Path(wiki_root) / 'data' / 'pn-source.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}

def verify_pn_quote_match(pn, quote_text, pn_source):
    """
    1. 用 pn 直接从 pn-source.json 取原文段落
    2. 检查 quote_text 的关键词是否出现在原文段落中
    3. 返回匹配类型：MATCH / WRONG_PN / FABRICATED / NEAR_MATCH
    """
    original = pn_source.get(pn, '')
    if not original:
        return 'UNKNOWN_PN'

    keywords = extract_keywords(quote_text, n=3)
    match_count = sum(1 for kw in keywords if kw in original)

    if match_count == len(keywords):
        return 'MATCH'
    elif match_count == 0:
        return 'WRONG_PN'
    else:
        return 'NEAR_MATCH'
```

### 步骤三：生成审查清单

```tsv
page    pn      quote_snippet   error_type  suggested_fix
林黛玉  043-010 花落人亡两不知  WRONG_PN    实际应为 043-012
```

### 步骤四：分类修复

- `MATCH` → 跳过
- `WRONG_PN` → 更新 PN 编号（corpus_search 找正确位置）
- `FABRICATED_QUOTE` → 用 LLM 替换引文为原文内容
- `NEAR_MATCH` → 人工逐一判断

## 与 QUO6/QUO7 / W7 的分工（honglou 经验）

```
发现层（QUO6/QUO7）：页面中所有 PN 引注格式检查 → 产出 TSV 候选列表
                  ↓
核验层（QUO10）：对每条 PN-引文对做语义一致性检查 → 分类错误类型
                  ↓
修复层（W7）：WRONG_PN 改编号，FABRICATED 改引文内容
```

## WU 说明

20 WU（含提取 3 WU + 语料核验 10 WU + 生成清单 4 WU + 分类修复 3 WU）。每 100 条 PN 增加 10 WU。