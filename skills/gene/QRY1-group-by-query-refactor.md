---
id: QRY1-group-by-query-refactor
group: QRY
wu: 20
diff_limit: 每轮≤20个统计页
sources: [shiji-kb]
scope: general
applicable: true
origin: "ai-history wiki 将统计页（type=overview/list）中的静态列表改造为::: query块+group_by模式，实现动态自更新；2026-05 实践"
tags: [evolve, fix, content]
born: 2026-05-12---

# QRY1 group-by-query-refactor — 统计页 group_by query 改造

**定义**：将 `type=overview` / `type=list` 页面中的硬编码静态列表替换为 `::: query` 块（含 `group_by` 分组参数），使统计结果随库内容自动更新，消除人工维护成本。

## 目标页面类型

```python
# 适合改造的页面
TARGET_TYPES = ['overview', 'list']

# 改造优先级（高→低）
PRIORITY_PAGES = [
    '按机构索引',      # group_by=affiliation
    '按国籍索引',      # group_by=nationality
    '按年代索引',      # group_by=era
    '按领域索引',      # group_by=field
    '参考文献列表',    # group_by=citation_type
]
```

## group_by query 语法

```markdown
::: query
type=person GROUP_BY nationality ORDER BY count DESC
:::

::: query
type=reference GROUP_BY citation_type
:::

::: query
type=person AND era=1950s GROUP_BY field
:::
```

## 改造流程

```python
def refactor_to_group_by_query(
    slug: str,
    static_content: str,
    group_field: str,
    filter_clause: str = ''
) -> str:
    """
    将静态列表替换为 group_by query 块
    
    static_content: 原有的静态列表内容（用于识别结构）
    group_field: 分组字段（nationality/affiliation/field/era等）
    filter_clause: 可选过滤条件（如 'type=person'）
    """
    # 识别原有分组标题结构
    sections = parse_grouped_sections(static_content)
    
    # 构建 query 替换
    filter_part = f'{filter_clause} ' if filter_clause else ''
    query_block = f"""::: query
{filter_part}GROUP_BY {group_field} ORDER BY count DESC
:::"""
    
    return query_block

def detect_refactorable_sections(content: str) -> list[dict]:
    """
    检测内容中可改造为 group_by query 的静态列表
    返回：[{section_title, group_field, item_count}]
    """
    refactorable = []
    
    # 特征：二级标题下紧跟多个人物/词条链接列表
    SECTION_PATTERN = re.compile(
        r'## (.+?)\n\n((?:\s*[-*]\s*\[\[.+?\]\][^\n]*\n){3,})',
        re.MULTILINE
    )
    
    for m in SECTION_PATTERN.finditer(content):
        title = m.group(1)
        items = m.group(2)
        item_count = len(re.findall(r'\[\[', items))
        
        # 推断分组字段
        group_field = infer_group_field(title)
        if group_field:
            refactorable.append({
                'section_title': title,
                'group_field': group_field,
                'item_count': item_count,
                'original_text': items
            })
    
    return refactorable

def infer_group_field(section_title: str) -> str | None:
    """从标题推断分组字段"""
    TITLE_TO_FIELD = {
        '美国': 'nationality', '英国': 'nationality', '中国': 'nationality',
        '深度学习': 'field', '机器学习': 'field', '自然语言处理': 'field',
        '1950': 'era', '1960': 'era', '1970': 'era',
        '谷歌': 'affiliation', 'MIT': 'affiliation', '斯坦福': 'affiliation',
        '书籍': 'citation_type', '论文': 'citation_type',
    }
    for key, field in TITLE_TO_FIELD.items():
        if key in section_title:
            return field
    return None
```

## 改造质量检查

```python
def verify_group_by_coverage(
    original_count: int,
    group_field: str,
    pages_json: dict,
    filter_type: str = None
) -> bool:
    """
    验证 group_by query 覆盖原静态列表的词条
    原则：query 结果总数应 ≥ 原静态列表数量的 90%
    """
    dynamic_count = count_query_results(pages_json, filter_type, group_field)
    return dynamic_count >= original_count * 0.9
```

## WU 说明

20 WU（可改造页面识别 5 WU + group_field 推断 5 WU + query 块生成 5 WU + 覆盖率验证 5 WU）。
