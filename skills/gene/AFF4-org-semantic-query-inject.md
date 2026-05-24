---
id: AFF4-org-semantic-query-inject
group: AFF
wu: 20
diff_limit: 每轮≤50个机构页注入
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki add_org_publications.py+add_org_members.py为85个机构页批量注入"发表文献"和"曾有成员"两个:::query块；与affiliation字段体系联动；2026-05 实践
tags: [edit]
born: 2026-05-12
---

# AFF4 org-semantic-query-inject — 机构页双向语义查询注入

**定义**：为 `type=organization` 的机构页批量注入两个 `::: query` 动态块，分别聚合"该机构发表的参考文献"（依赖 reference 词条的 affiliation 字段）和"曾属于该机构的学者"（依赖 person 词条的 affiliation 字段），实现机构的双向关联导航。

## 与 HKP5（补相关词条节）的区别

| | HKP5 add-related | AFF4 org-semantic-query-inject |
|--|-----------------|-------------------------------|
| 操作类型 | 手写静态 wikilink 列表 | 注入动态 ::: query 块 |
| 数据来源 | 手工编辑 | affiliation 字段自动聚合 |
| 更新方式 | 需手动维护 | 随词条数据自动更新 |
| 适用范围 | 任意页面 | 仅 type=organization |

## 注入格式

```markdown
## 发表文献

::: query
type: reference
affiliation: {机构名}
display: table
fields: [label, year, description]
order: year desc
:::

## 曾有成员

::: query
type: person
affiliation: {机构名}
display: table
fields: [label, aliases, field, era]
:::
```

## 批量注入脚本

```python
import pathlib, json

def inject_org_queries(slug: str, pages_dir: str, 
                        org_name: str, aliases: list = None) -> bool:
    """
    为单个机构页注入双向查询块
    幂等：如果已有"发表文献"或"曾有成员"节则跳过
    """
    content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
    if not content_path.exists():
        return False
    
    content = content_path.read_text()
    
    # 幂等检查
    if '## 发表文献' in content or '## 曾有成员' in content:
        return False  # 已有，跳过
    
    # 构建查询块（支持机构别名）
    affiliation_filter = org_name
    # 注意：单值机构名用字符串，多别名机构暂不支持（需要数组过滤）
    
    publications_block = f"""
## 发表文献

::: query
type: reference
affiliation: {affiliation_filter}
display: table
fields: [label, year, description]
order: year desc
:::
"""
    
    members_block = f"""
## 曾有成员

::: query
type: person
affiliation: {affiliation_filter}
display: table
fields: [label, aliases, field, era]
:::
"""
    
    # 插入位置：在"参见"节之前，如果没有"参见"则追加到末尾
    if '## 参见' in content:
        insert_pos = content.index('## 参见')
        new_content = content[:insert_pos] + publications_block + members_block + '\n' + content[insert_pos:]
    else:
        new_content = content.rstrip() + publications_block + members_block
    
    # 通过 edit_page.py 写入（遵守页面写入铁律）
    save_via_edit_page(slug, new_content)
    return True

def batch_inject_all_orgs(pages_dir: str, pages_json: dict) -> dict:
    report = {'total_orgs': 0, 'injected': 0, 'skipped': 0}
    
    for slug, info in pages_json.items():
        if info.get('type') != 'organization':
            continue
        
        report['total_orgs'] += 1
        org_name = info.get('label', slug)
        
        success = inject_org_queries(slug, pages_dir, org_name)
        if success:
            report['injected'] += 1
        else:
            report['skipped'] += 1
    
    return report
```

## 依赖前置条件

```
AFF1（person affiliation 已推断完毕）→ 曾有成员 query 有数据
AFF2（reference affiliation 已推断完毕）→ 发表文献 query 有数据
```

如果 affiliation 字段未完成回填就先注入 query，查询结果将为空（query 本身正确，只是数据未就绪）。

## 机构别名处理

```python
# 当机构有中英文等多个别名时，affiliation 字段可能有不同写法
# 目前 ::: query 的 affiliation 过滤是精确匹配，不支持别名展开
# 解决方案：在机构页 frontmatter 中定义 aliases，
# 并在注入 query 时使用主标准名（与 pages.json 中 label 一致）
# 用户在 person/reference 词条中写 affiliation 时也应使用同一标准名
```

## WU 说明

20 WU（全库85个机构页批量扫描注入；单页手工注入 2 WU）。
