---
id: BLK8-reference-batch-create
group: BLK
wu: 500
diff_limit: 每轮≤100篇建页
sources: [shiji-kb]
scope: academic-text
applicable: true
tags: []
born: 2026-05-10
origin: ai-history wiki refman.py解析书末参考文献章节批量建立type=reference页面；已建392页；含citation_type分类/BibTeX解析/slug冲突检测/butler队列生成；create-reference-page.md；2026-05 实践
---

# BLK8 reference-batch-create — 参考文献批量建页

**定义**：用 `refman.py` 解析书末参考文献列表（或已有章节 wiki 页），批量生成 `type=reference` 词条（含 BibTeX、内容提要框架、citation_type 分类），并将高优先级词条注入 butler 队列。

## 与 BLK5（结构化数据源建页）的区别

| | BLK5 | BLK8 |
|--|------|------|
| 数据源 | 结构化表格（CSV/JSON）| 书末参考文献文本 |
| 解析方式 | 直接字段映射 | BibTeX解析+非结构化文本处理 |
| 特殊处理 | 无 | 作者机构推断、slug冲突检测 |
| 后处理 | 无 | butler队列生成 |

## refman.py 命令

```bash
# 步骤1：解析参考文献章节（章节 wiki 页为源）
python3 wiki/scripts/refman.py parse \
    --source $(find docs/wiki/pages -name "参考文献.md" | head -1) \
    --output /tmp/refs.json

# 步骤2：批量建立 stub 页面
python3 wiki/scripts/refman.py build \
    --input /tmp/refs.json \
    --skip-existing \
    --dry-run  # 先预览

python3 wiki/scripts/refman.py build \
    --input /tmp/refs.json \
    --skip-existing

# 步骤3：生成 butler 队列（按优先级排序）
python3 wiki/scripts/refman.py queue \
    --input /tmp/refs.json \
    --output wiki/logs/butler/queue.md \
    --min-pn-hits 2  # 至少2次被书中引用才入队

# 步骤4：触发 affiliation 推断
python3 wiki/scripts/affiliation_infer.py --apply --batch 100
```

## citation_type 分类逻辑

```python
def classify_citation_type(bib_entry: dict) -> str:
    """根据 BibTeX 字段判断 citation_type"""
    
    # 优先级从高到低
    if bib_entry.get('archivePrefix') == 'arXiv' or bib_entry.get('eprint'):
        return 'arxiv'
    
    if bib_entry.get('school'):
        return 'thesis'  # 学位论文
    
    if bib_entry.get('booktitle') and not bib_entry.get('publisher'):
        return 'chapter'  # 会议论文或书章节 → 用 inproceedings
    
    if bib_entry.get('journal'):
        return 'article'  # 期刊论文
    
    if bib_entry.get('publisher'):
        return 'book'  # 书籍
    
    return 'other'
```

## Slug 冲突检测

```python
def detect_slug_conflict(proposed_slug: str, pages_json: dict) -> str | None:
    """
    检测 slug 冲突：参考文献页 slug 与已有其他类型页面同名
    返回冲突的页面类型，或 None 表示无冲突
    """
    if proposed_slug in pages_json:
        existing_type = pages_json[proposed_slug].get('type')
        if existing_type != 'reference':
            return existing_type  # 冲突
    return None

def resolve_slug_conflict(slug: str, conflict_type: str) -> str:
    """生成不冲突的参考文献 slug"""
    # 如 "感知机" 已是 type=concept 页面，参考文献用 "感知机（书）"
    return f'{slug}（书）' if conflict_type == 'concept' else f'{slug}（参考文献）'
```

## 生成的 Stub 结构

```markdown
---
id: attention-is-all-you-need
type: reference
label: Attention Is All You Need
aliases: [注意力机制论文, Transformer论文]
tags: [论文, 深度学习, NLP]
description: 瓦斯瓦尼等人2017年提出Transformer架构的论文。
year: 2017
citation_type: arxiv
arxiv: "1706.03762"
affiliation: [谷歌]
---

# Attention Is All You Need

## 完整引用

Vaswani, A. et al. (2017). Attention Is All You Need. *NeurIPS*.

```bibtex
@misc{attention-is-all-you-need,
  author={Vaswani, Ashish and others},
  title={Attention Is All You Need},
  year={2017},
  archivePrefix={arXiv},
  eprint={1706.03762}
}
```

## 内容提要

待补充。

## 涉及概念

待补充。

## 本书引用

待补充。

## 关联页面

待补充。
```

## WU 说明

500 WU（首次全库392篇：解析 50 WU + 分类判断 50 WU + 批量建页写入 200 WU + 队列生成 50 WU + affiliation推断 150 WU）。
