---
id: SCN15-pn-accuracy-audit
group: SCN
wu: 30
diff_limit: 每轮≤50个词条
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 审计词条"本书引用"节的PN引文是否准确对应corpus原文，验证段落编号对齐和引文文字匹配；2026-05 实践
tags: [detect, audit, pn, citation, hallucination]
---

# SCN15 pn-accuracy-audit — PN 引文准确性审计

**定义**：核查 wiki 词条"本书引用"节中 `（NNN-PPP）` 标注的 PN 引文，是否与 `corpus/人工智能简史3版定.md` 中对应段落实际内容一致，检测引文文字错位、段落编号漂移等问题。

## 审计维度

```python
PN_AUDIT_DIMENSIONS = {
    'pn_exists': '该 PN 编号在 corpus 中存在',
    'text_match': '引文文字与 corpus 原文吻合（≥85% 字符重叠）',
    'person_relevant': '该段落与词条主题确实相关',
    'no_drift': 'PN 编号未发生漂移（corpus 修改后编号位移）',
}
```

## 审计实现

```python
import difflib

def audit_pn_citations(
    slug: str,
    wiki_content: str,
    corpus_pn_index: dict,  # {(chapter, pn): paragraph_text}
    min_similarity: float = 0.85
) -> list[dict]:
    """
    审计单个词条的 PN 引文准确性
    返回：问题列表
    """
    issues = []
    
    # 提取"本书引用"节中的所有 PN 引文
    quotes_section = re.search(
        r'## 本书引用\n\n(.*?)(?=\n##|\Z)', wiki_content, re.DOTALL
    )
    if not quotes_section:
        return [{'type': 'missing_section', 'message': '缺少"本书引用"节'}]
    
    quotes_text = quotes_section.group(1)
    
    # 匹配引文块：> 引文文字\n> （NNN-PPP）
    QUOTE_PATTERN = re.compile(
        r'>\s*(.+?)\n>\s*（(\d{3})-(\d{3})）',
        re.DOTALL
    )
    
    for m in QUOTE_PATTERN.finditer(quotes_text):
        quote_text = m.group(1).strip()
        chapter_num = int(m.group(2))
        pn_num = int(m.group(3))
        
        # 检查1：PN 是否存在于 corpus
        corpus_key = (chapter_num, pn_num)
        if corpus_key not in corpus_pn_index:
            issues.append({
                'type': 'pn_not_found',
                'pn': f'{chapter_num:03d}-{pn_num:03d}',
                'message': f'PN {chapter_num:03d}-{pn_num:03d} 在 corpus 中不存在'
            })
            continue
        
        # 检查2：引文文字相似度
        corpus_text = corpus_pn_index[corpus_key]
        similarity = compute_text_similarity(quote_text, corpus_text)
        
        if similarity < min_similarity:
            issues.append({
                'type': 'text_mismatch',
                'pn': f'{chapter_num:03d}-{pn_num:03d}',
                'similarity': round(similarity, 3),
                'wiki_quote': quote_text[:60] + '...',
                'corpus_text': corpus_text[:60] + '...',
                'message': f'引文相似度 {similarity:.1%}，低于阈值 {min_similarity:.0%}'
            })
    
    return issues

def compute_text_similarity(text_a: str, text_b: str) -> float:
    """计算两段文字的字符级相似度（忽略标点和空格）"""
    clean_a = re.sub(r'[^一-鿿\w]', '', text_a)
    clean_b = re.sub(r'[^一-鿿\w]', '', text_b)
    return difflib.SequenceMatcher(None, clean_a, clean_b).ratio()
```

## 批量审计

```python
def bulk_pn_audit(
    pages_dir: str, pages_json: dict,
    corpus_path: str,
    slugs: list = None
) -> dict:
    """
    批量审计 PN 引文准确性
    """
    # 建立 corpus PN 索引
    corpus_pn_index = build_pn_index(corpus_path)
    
    report = {'audited': 0, 'pages_with_issues': 0, 'issues': {}}
    
    target_slugs = slugs or [
        s for s, info in pages_json.items()
        if '## 本书引用' in (read_page(s, pages_dir) or '')
    ]
    
    for slug in target_slugs:
        content = read_page(slug, pages_dir)
        if not content:
            continue
        
        report['audited'] += 1
        issues = audit_pn_citations(slug, content, corpus_pn_index)
        
        if issues:
            report['pages_with_issues'] += 1
            report['issues'][slug] = issues
    
    return report
```

## WU 说明

30 WU（corpus PN 索引建立 10 WU + 引文提取 5 WU + 文本相似度计算 10 WU + 报告生成 5 WU）。
