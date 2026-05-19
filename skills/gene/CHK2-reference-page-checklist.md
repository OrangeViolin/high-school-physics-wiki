---
id: CHK2-reference-page-checklist
group: CHK
wu: 15
diff_limit: 每轮≤10页核查
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 参考文献词条升档standard后的8项质量核查清单；含citation_type/BibTeX格式/affiliation/段落长度专项检查；与CHK1（人物页）互补；2026-05 实践
tags: [detect, audit, citation, gate]
born: 2026-05-12
---

# CHK2 reference-page-checklist — 参考文献词条质量核查

**定义**：参考文献词条升档为 standard 后，按8项检查点逐一核查参考文献词条的特有质量维度（BibTeX 格式、citation_type 一致性、affiliation 正确性等），生成结构化核查报告。

## 与 CHK1（人物页核查）的关系

| 核查维度 | CHK1（人物页）| CHK2（参考文献页）|
|---------|-------------|-----------------|
| 生平年表 | ✅ 三列格式 | ❌ |
| 人物关系 | ✅ bullet格式 | ❌ |
| BibTeX 格式 | ❌ | ✅ |
| citation_type 一致性 | ❌ | ✅ |
| affiliation 字段 | ❌ | ✅ |
| 内容提要段落 | ❌ | ✅ ≤250字/段 |
| 学术思想节 | ✅ | ❌ |
| 本书引用 PN | ✅（可选）| ✅（必填）|

## 8项核查清单

```python
def check_reference_page(slug: str, content: str, info: dict) -> list:
    """
    执行8项核查，返回问题列表
    """
    issues = []
    
    # 核查1：label 清洁度（无 [C][J][M] 等引用格式标记）
    label = info.get('label', '')
    if re.search(r'\[[CJMBR]\]', label):
        issues.append(f'label 含引用格式标记：{label}（需清理 [C]/[J]/[M] 等）')
    
    # 核查2：aliases 完整性（截断标题时 aliases 必须保留全称）
    description = info.get('description', '')
    if '...' in label or '…' in label:
        if not info.get('aliases'):
            issues.append('label 已截断但 aliases 为空（需在 aliases 中保留完整标题）')
    
    # 核查3：citation_type 准确性（与 BibTeX 类型一致）
    citation_type = info.get('citation_type', '')
    bibtex_match = re.search(r'@(\w+)\{', content)
    if bibtex_match:
        bibtex_type = bibtex_match.group(1).lower()
        EXPECTED_BIBTEX = {
            'book': 'book', 'article': 'article', 'arxiv': 'misc',
            'chapter': 'inproceedings', 'thesis': 'phdthesis', 'other': 'misc'
        }
        expected = EXPECTED_BIBTEX.get(citation_type, 'misc')
        if bibtex_type != expected:
            issues.append(f'citation_type={citation_type} 但 BibTeX 类型为 @{bibtex_type}（应为 @{expected}）')
    
    # 核查4：BibTeX 代码块存在且格式正确
    if '```bibtex' not in content:
        if citation_type in ['book', 'article', 'arxiv', 'chapter', 'thesis']:
            issues.append(f'缺少 BibTeX 代码块（citation_type={citation_type} 必须有 BibTeX）')
    else:
        # 检查 BibTeX 内有无 wikilink 污染
        bib_match = re.search(r'```bibtex\n(.*?)\n```', content, re.DOTALL)
        if bib_match and '[[' in bib_match.group(1):
            issues.append('BibTeX 代码块内含 [[wikilink]] 污染（需 FIX14 修复）')
    
    # 核查5：内容提要存在且长度合理
    summary_match = re.search(r'## 内容提要\n\n(.*?)(?=\n##|\Z)', content, re.DOTALL)
    if not summary_match:
        issues.append('缺少"内容提要"节')
    else:
        summary_text = summary_match.group(1).strip()
        if summary_text in ['待补充。', '待补充', '']:
            issues.append('内容提要为占位符，未实际撰写')
        paragraphs = [p for p in summary_text.split('\n\n') if p.strip()]
        for i, p in enumerate(paragraphs):
            if len(p) > 250:
                issues.append(f'内容提要第{i+1}段超过250字（{len(p)}字）')
    
    # 核查6：affiliation 字段（已推断且格式正确）
    affiliation = info.get('affiliation')
    if not affiliation:
        if info.get('citation_type') not in ['other']:
            issues.append('缺少 affiliation 字段（需 AFF2 推断）')
    elif isinstance(affiliation, str) and ',' in affiliation:
        issues.append('affiliation 为 CSV 字符串格式（应为 YAML 数组 [A, B]）')
    
    # 核查7：本书引用节存在且有 PN 标注
    if '## 本书引用' not in content:
        issues.append('缺少"本书引用"节')
    else:
        quotes_section = re.search(r'## 本书引用\n\n(.*?)(?=\n##|\Z)', content, re.DOTALL)
        if quotes_section:
            if not re.search(r'（\d{3}-\d{3}）', quotes_section.group(1)):
                issues.append('"本书引用"节无 PN 引注')
    
    # 核查8：description ≥ 20字
    if len(info.get('description', '')) < 20:
        issues.append(f'description 过短（{len(info.get("description",""))}字，建议≥20字）')
    
    return issues

def generate_checklist_report(pages_dir: str, pages_json: dict, 
                               slugs: list) -> dict:
    """生成批量核查报告"""
    report = {'checked': len(slugs), 'issues': {}}
    
    for slug in slugs:
        info = pages_json.get(slug, {})
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not content_path.exists():
            continue
        content = content_path.read_text()
        
        issues = check_reference_page(slug, content, info)
        if issues:
            report['issues'][slug] = issues
    
    return report
```

## WU 说明

15 WU（8项逐一核查 10 WU + 报告生成 5 WU）。
