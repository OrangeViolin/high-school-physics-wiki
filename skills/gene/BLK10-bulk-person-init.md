---
id: BLK10-bulk-person-init
group: BLK
wu: 100
diff_limit: 每轮≤50个人物页
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 从人名对照表批量初始化type=person词条（仅stub级，避免大量空白重复页），中英文名/生卒年/国籍/领域基础字段；2026-05 实践
tags: []
born: 2026-05-12
---

# BLK10 bulk-person-init — 人名对照表驱动批量人物初始化建页

**定义**：从结构化人名对照表（CSV/JSON）批量创建 `type=person` 词条的 stub 级页面，填充基础 frontmatter 字段，避免大量空白占位页。

## 输入格式

```csv
# person_list.csv
slug,label,en_name,born,died,nationality,field,affiliation,description
司马贺,司马贺,Herbert A. Simon,1916,2001,美国,认知科学,卡内基梅隆大学,美国认知科学家和人工智能先驱
辛顿,辛顿,Geoffrey Hinton,1947,,英国/加拿大,深度学习,多伦多大学,深度学习奠基人之一
```

## 批量建页流程

```python
def bulk_init_persons(
    person_list: list[dict],
    pages_dir: str,
    pages_json: dict,
    dry_run: bool = True
) -> dict:
    """
    person_list: 人名对照表（从CSV/JSON加载）
    返回：创建报告
    """
    report = {'created': 0, 'skipped_exist': 0, 'skipped_invalid': 0}
    
    for person in person_list:
        slug = person.get('slug', '').strip()
        
        if not slug:
            report['skipped_invalid'] += 1
            continue
        
        # 幂等检查：已存在则跳过
        if slug in pages_json:
            report['skipped_exist'] += 1
            continue
        
        content = build_person_stub(person)
        
        if not dry_run:
            create_via_add_page(slug, content)
            report['created'] += 1
    
    return report

def build_person_stub(person: dict) -> str:
    """构建 stub 级人物页内容"""
    slug = person['slug']
    label = person.get('label', slug)
    en_name = person.get('en_name', '')
    born = person.get('born', '')
    died = person.get('died', '')
    nationality = person.get('nationality', '')
    field = person.get('field', '')
    affiliation = person.get('affiliation', '')
    description = person.get('description', f'{label}，{field}领域人物。')
    
    frontmatter = {
        'id': slug,
        'type': 'person',
        'label': label,
        'description': description,
        'status': 'stub',
    }
    
    if en_name:
        frontmatter['aliases'] = [en_name]
    if born:
        frontmatter['born'] = int(born) if born.isdigit() else born
    if died:
        frontmatter['died'] = int(died) if died.isdigit() else died
    if nationality:
        frontmatter['nationality'] = nationality
    if field:
        frontmatter['field'] = field
    if affiliation:
        frontmatter['affiliation'] = [affiliation]
    
    # 生成 stub 正文
    body = f"""## 简介

{label}（{en_name}，{born}–{died or ''}），{description}

## 生平年表

| 年份 | 事件 | 机构 |
|------|------|------|
| 待补充 | | |

## 本书引用

（待补充）
"""
    
    fm_yaml = yaml.dump(frontmatter, allow_unicode=True, sort_keys=False)
    return f'---\n{fm_yaml}---\n\n{body}'
```

## 人名对照表质量检查

```python
def validate_person_list(person_list: list[dict]) -> list[str]:
    """建页前检查对照表质量"""
    issues = []
    seen_slugs = set()
    
    for i, person in enumerate(person_list):
        slug = person.get('slug', '')
        
        # 检查1：slug 重复
        if slug in seen_slugs:
            issues.append(f'行{i+1}: slug={slug} 重复')
        seen_slugs.add(slug)
        
        # 检查2：description 过短
        desc = person.get('description', '')
        if len(desc) < 15:
            issues.append(f'{slug}: description 过短（{len(desc)}字）')
        
        # 检查3：born 格式
        born = person.get('born', '')
        if born and not re.match(r'^\d{4}$', str(born)):
            issues.append(f'{slug}: born 格式异常（{born}）')
    
    return issues
```

## WU 说明

100 WU（人名对照表解析 10 WU + 质量检查 10 WU + stub 内容生成 50 WU + 批量建页 20 WU + 校验报告 10 WU）。
