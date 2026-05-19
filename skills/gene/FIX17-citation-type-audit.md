---
id: FIX17-citation-type-audit
group: FIX
wu: 25
diff_limit: 每轮全库扫描一次
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 修复refman.py将会议论文误标为arxiv/book章节误标等citation_type字段系统性错误；BibTeX字段优先级规则；2026-05 实践
tags: [detect, fix, citation, batch]
born: 2026-05-17
---

# FIX17 citation-type-audit — 参考文献 citation_type 字段审计修复

**定义**：对 `type=reference` 词条的 `citation_type` 字段进行系统审计，识别 `refman.py` 解析阶段产生的误分类（会议论文被标为 `arxiv`、书籍章节被标为 `book` 等），批量修复为正确值。

## 误分类根因

```python
# refman.py 已知误分类场景：
# 1. 论文既有 arxiv 预印本又有会议版本 → 误标为 arxiv（应为 chapter/inproceedings）
# 2. 书籍章节 → 误标为 book（因有 publisher 字段但也有 chapter 字段）
# 3. 技术报告 → 误标为 other（应为 article）
# 4. 博士论文 → 误标为 book（因为有大学出版社）
```

## BibTeX 字段优先级规则（正确判定）

```python
def correct_citation_type(bib_data: dict) -> str:
    """
    按字段优先级重新判定 citation_type
    优先级：arxiv_id > school > booktitle > journal > publisher > other
    """
    # 规则1：有 arxiv eprint → arxiv（仅当没有更精确的会议/期刊信息）
    has_arxiv = bool(bib_data.get('eprint') or bib_data.get('archivePrefix'))
    has_venue = bool(bib_data.get('booktitle') or bib_data.get('journal'))
    
    if has_arxiv and not has_venue:
        return 'arxiv'  # 纯预印本
    
    # 规则2：有 school → 学位论文
    if bib_data.get('school'):
        return 'thesis'
    
    # 规则3：有 booktitle（且非会议集本身）→ 会议论文
    booktitle = bib_data.get('booktitle', '')
    if booktitle and not bib_data.get('editor'):
        return 'chapter'  # 使用 chapter 表示 inproceedings
    
    # 规则4：有 journal → 期刊论文
    if bib_data.get('journal'):
        if has_arxiv:
            return 'chapter'  # arxiv预印本的期刊版 → 正式算作期刊
        return 'article'
    
    # 规则5：有 publisher（且无 booktitle）→ 书籍
    if bib_data.get('publisher') and not booktitle:
        return 'book'
    
    return 'other'

def audit_all_references(pages_dir: str, pages_json: dict) -> list:
    """返回所有 citation_type 不正确的词条"""
    mismatches = []
    
    for slug, info in pages_json.items():
        if info.get('type') != 'reference':
            continue
        
        current_type = info.get('citation_type', 'other')
        bib_data = extract_bibtex_data(slug, pages_dir)
        
        if not bib_data:
            continue
        
        correct_type = correct_citation_type(bib_data)
        
        if correct_type != current_type:
            mismatches.append({
                'slug': slug,
                'current': current_type,
                'correct': correct_type,
                'reason': determine_reason(bib_data, current_type, correct_type),
            })
    
    return mismatches
```

## 同步修复 BibTeX 格式

```python
BIBTEX_TYPES = {
    'book': '@book',
    'article': '@article',
    'arxiv': '@misc',
    'chapter': '@inproceedings',
    'thesis': '@phdthesis',
    'other': '@misc',
}

def sync_bibtex_type(content: str, new_citation_type: str) -> str:
    """同步更新 BibTeX 代码块中的文档类型"""
    old_type_pattern = re.compile(r'@\w+\{')
    new_type = BIBTEX_TYPES.get(new_citation_type, '@misc')
    return old_type_pattern.sub(f'{new_type}{{', content, count=1)
```

## WU 说明

25 WU（全库 BibTeX 字段解析 10 WU + 误分类判断 5 WU + 批量修复+BibTeX同步 10 WU）。
