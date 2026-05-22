---
id: QUO20-entity-citation-search
group: QUO
wu: 30
diff_limit: 每候选 3-5 行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
tags: [detect, pn, citation, scan]
born: 2026-05-14
---

# QUO20 entity-citation-search — 实体引文检索

**定义**：以实体名称（人名、地名、术语）为关键词，在 `data/pn-source.json` 中搜索该实体在原文中出现的所有段落，与页面已有引文取差集，输出可新增的候选引文。

## 前置条件

- 页面已有 frontmatter（`type`、`label`、`aliases`）
- `data/pn-source.json` 已构建（PRE20 输出）

## 执行步骤

### 第一步：搜索候选段落

```bash
# 使用 corpus_search.py 按实体名搜索
python3 wiki/scripts/butler/corpus_search.py "实体名" --max 30

# 或直接调用
python3 wiki/scripts/butler/corpus_search.py "刚平" --max 20
```

对于有别名的实体，逐一搜索各别名后合并去重：

```python
import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_data_dir
from butler.corpus_search import search

WIKI_ROOT = get_wiki_root()

def search_entity_citations(label: str, aliases: list[str], max_results: int = 30) -> list[dict]:
    """搜索实体及其别名在 pn-source.json 中的所有出现段落。"""
    seen_pns: set[str] = set()
    results = []
    for keyword in [label] + aliases:
        for r in search(keyword, max_results):
            if r['pn'] not in seen_pns:
                seen_pns.add(r['pn'])
                results.append(r)
    return results
```

### 第二步：评估候选

| 保留 | 跳过 |
|------|------|
| 实体是段落叙述的主角/核心 | 仅路过性提及 |
| 有具体历史事件 | 年表流水账 |
| 与页面主题直接相关 | 同名异地/同名异人 |
| 引文简短完整（＜150字） | 超长段落且核心内容少 |

与页面已有引文取差集（跳过已收录的 PN）：

```python
def get_existing_pns(wiki_content: str) -> set[str]:
    import re
    return set(re.findall(r'（(\d{3,4}-\d{3,4})）', wiki_content))
```

### 第三步：追加引文

按 append-only 原则追加到 `## 引文` 节：

```markdown
> 出自 [[NNN_章节名]] （NNN-PPP）：原文……（150字以内）
```

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


### 第四步：记录修订

```bash
python3 wiki/scripts/record_revision.py PAGE_ID \
  --summary "quote: 补引文N条" --author quote
```

## WU 说明

30 WU（corpus_search 搜索 5 WU + 别名合并去重 5 WU + 候选评估 10 WU + 差集计算 5 WU + 写入 5 WU）。