---
id: BLK9-book-paper-tag-classify
group: BLK
wu: 50
diff_limit: 每轮全库扫描一次
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 为type=reference词条批量分类书籍/论文标签，按citation_type字段推断，用于前端过滤和统计；2026-05 实践
tags: []
born: 2026-05-17
---

# BLK9 book-paper-tag-classify — 参考文献书/论文标签批量分类

**定义**：扫描全库 `type=reference` 词条，根据 `citation_type` 字段批量添加 `书籍` 或 `论文` 标签，用于前端过滤器和统计查询。

## 分类规则

```python
def classify_reference_tag(citation_type: str) -> str | None:
    """
    返回 '书籍' 或 '论文'（或 None 表示无法分类）
    优先依据：citation_type 字段
    """
    BOOK_TYPES = {'book'}
    PAPER_TYPES = {'article', 'arxiv', 'chapter', 'thesis'}
    
    if citation_type in BOOK_TYPES:
        return '书籍'
    elif citation_type in PAPER_TYPES:
        return '论文'
    elif citation_type == 'other':
        return None  # other类型需人工判断
    return None
```

## 批量分类执行

```python
def bulk_classify_references(pages_dir: str, pages_json: dict,
                              dry_run: bool = True) -> dict:
    """
    为所有 type=reference 词条添加书籍/论文标签
    """
    report = {
        'total': 0, 'book': 0, 'paper': 0,
        'other_unclassified': 0, 'skipped': 0
    }
    
    for slug, info in pages_json.items():
        if info.get('type') != 'reference':
            continue
        
        report['total'] += 1
        citation_type = info.get('citation_type', 'other')
        new_tag = classify_reference_tag(citation_type)
        
        if new_tag is None:
            report['other_unclassified'] += 1
            continue
        
        current_tags = info.get('tags', [])
        
        # 幂等检查：已有正确标签则跳过
        has_book = '书籍' in current_tags
        has_paper = '论文' in current_tags
        
        if (new_tag == '书籍' and has_book) or (new_tag == '论文' and has_paper):
            report['skipped'] += 1
            continue
        
        # 清除已有的互斥标签
        clean_tags = [t for t in current_tags if t not in ('书籍', '论文')]
        clean_tags.append(new_tag)
        
        if not dry_run:
            update_frontmatter_field(slug, 'tags', clean_tags)
        
        if new_tag == '书籍':
            report['book'] += 1
        else:
            report['paper'] += 1
    
    return report
```

## other 类型人工分类规则

```python
# citation_type=other 时的降级推断
def infer_other_type(content: str, info: dict) -> str | None:
    """对 other 类型尝试降级推断"""
    label = info.get('label', '')
    description = info.get('description', '')
    
    # 线索1：BibTeX 块中有 @book 或 @misc
    bib_match = re.search(r'@(\w+)\{', content)
    if bib_match:
        bib_type = bib_match.group(1).lower()
        if bib_type == 'book':
            return '书籍'
        if bib_type in ('article', 'inproceedings', 'misc', 'phdthesis'):
            return '论文'
    
    # 线索2：description 含关键词
    if re.search(r'[（(](\d{4})[）)].*论文|会议|期刊', description):
        return '论文'
    if re.search(r'[（(](\d{4})[）)].*专著|手册|教材', description):
        return '书籍'
    
    return None  # 仍无法判断
```

## WU 说明

50 WU（全库 citation_type 扫描 10 WU + 分类逻辑执行 15 WU + other 类型降级推断 15 WU + 标签写入 10 WU）。
