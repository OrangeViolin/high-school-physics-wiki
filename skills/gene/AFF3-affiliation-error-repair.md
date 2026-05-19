---
id: AFF3-affiliation-error-repair
group: AFF
wu: 30
diff_limit: 每轮≤100处修复
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki fix_affiliations.py识别并修复四类affiliation字段系统性错误（Intel子串/CSV格式/作者混淆/期刊错标）；第4批71处修复；2026-05 实践
tags: []
born: 2026-05-17
---

# AFF3 affiliation-error-repair — affiliation 字段错误模式修复

**定义**：对已赋值的 `affiliation` 字段进行系统性错误诊断，识别四类已知错误模式并批量修复，是 AFF2 推断过程的质量保障补充。

## 四类错误模式

```python
def classify_affiliation_error(slug: str, affiliation: str,
                                 info: dict, bib_data: dict) -> str | None:
    """
    返回错误类型或 None（无错误）
    """
    # === 错误类型1：子串误配（Intel 误配 Intelligence）===
    ORG_ALIASES = {'Intel': '英特尔', 'Apple': '苹果', 'Amazon': '亚马逊'}
    for short_name, full_name in ORG_ALIASES.items():
        if affiliation == full_name:
            # 检查是否真的是该公司，而非标题中包含"Intelligence"等字样
            title = info.get('label', '')
            author_is_from_org = verify_author_org(bib_data, short_name)
            if not author_is_from_org and short_name in title:
                return 'substring_mismatch'
    
    # === 错误类型2：CSV字符串格式（应为YAML数组）===
    if isinstance(affiliation, str) and (',' in affiliation or '、' in affiliation):
        return 'csv_string_format'
    
    # === 错误类型3：作者混淆（文献关于X，被误标为X的机构）===
    # 典型：《图灵传》→affiliation="图灵奖委员会"（实际作者是 Andrew Hodges，机构是牛津大学）
    first_author = extract_first_author(bib_data)
    if first_author:
        expected_org = lookup_person_org(first_author)
        if expected_org and affiliation != expected_org:
            # 检查是否是"文献主题人物"的机构（而非作者机构）
            subject_person = extract_subject_person(info.get('description', ''))
            if subject_person and affiliation == lookup_person_org(subject_person):
                return 'subject_person_confusion'
    
    # === 错误类型4：期刊被错误标注 affiliation ===
    label = info.get('label', '')
    JOURNAL_MARKERS = ['学报', 'Journal', 'Transactions', 'Letters',
                       'Review', 'Bulletin', 'Proceedings']
    citation_type = info.get('citation_type', '')
    if citation_type == 'article' and any(m in label for m in JOURNAL_MARKERS):
        # 期刊本身不应有 affiliation
        return 'journal_shouldnt_have_affiliation'
    
    return None  # 无错误

def batch_repair(pages_dir: str, pages_json: dict, dry_run: bool = True) -> dict:
    report = {'total_checked': 0, 'errors_found': 0, 'repaired': 0, 'details': []}
    
    for slug, info in pages_json.items():
        if info.get('type') != 'reference':
            continue
        affiliation = info.get('affiliation')
        if not affiliation:
            continue
        
        bib_data = extract_bibtex_data(slug, pages_dir)
        error_type = classify_affiliation_error(slug, affiliation, info, bib_data)
        
        report['total_checked'] += 1
        
        if error_type:
            report['errors_found'] += 1
            fix = compute_fix(slug, error_type, info, bib_data)
            report['details'].append({'slug': slug, 'error': error_type, 'fix': fix})
            
            if not dry_run and fix:
                apply_fix(slug, fix)
                report['repaired'] += 1
    
    return report
```

## 各类错误的修复策略

```python
def compute_fix(slug: str, error_type: str, info: dict, bib_data: dict) -> dict | None:
    if error_type == 'substring_mismatch':
        # 重新推断：排除子串误配后的正确机构
        correct_aff = re_infer_without_substring(bib_data)
        return {'action': 'update', 'value': correct_aff}
    
    elif error_type == 'csv_string_format':
        # 转换为 YAML 数组格式
        parts = re.split(r'[,，、]', info['affiliation'])
        return {'action': 'update', 'value': [p.strip() for p in parts]}
    
    elif error_type == 'subject_person_confusion':
        # 使用第一作者的机构，而非文献主题人物的机构
        first_author = extract_first_author(bib_data)
        correct_aff = lookup_person_org(first_author)
        return {'action': 'update', 'value': correct_aff}
    
    elif error_type == 'journal_shouldnt_have_affiliation':
        return {'action': 'delete'}  # 删除 affiliation 字段
    
    return None
```

## WU 说明

30 WU（全库错误扫描 10 WU + 分类诊断 10 WU + 批量修复执行 10 WU）。
