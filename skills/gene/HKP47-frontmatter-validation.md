---
id: HKP47-frontmatter-validation
group: HKP
wu: 15
diff_limit: 每轮≤200页扫描，修复≤30页
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body wiki批量新建词条后发现frontmatter字段缺失/类型错误（era字段值域外、born非整数等）；2026-04 schema校验实践
tags: [detect, audit, frontmatter, batch, edit]
born: 2026-05-12
---

# HKP47 frontmatter-validation — Frontmatter 字段校验

**定义**：对 wiki 全库页面的 frontmatter 字段进行结构性校验，检测缺失必填字段、类型错误、值域违规、格式不一致等问题，生成校验报告并分级修复。

## 为什么需要此动作

批量新建词条（PRE5、PRE3）后，frontmatter 可能存在：
- 必填字段缺失（无 `type`、无 `description`）
- 类型错误（`born: "1943"` 应为 `born: 1943`）
- 值域违规（`type: Person` 大写 vs 规范 `type: person`）
- 格式不一致（`tags` 有时是字符串，有时是列表）

这些问题导致：查询过滤失效、前端渲染异常、HKP 系列动作误判页面类型。

## 校验规则定义

```python
# schema 定义（可按项目扩展）
FIELD_SCHEMA = {
    'id':          {'required': True,  'type': str},
    'type':        {'required': True,  'type': str, 
                    'enum': ['person', 'concept', 'event', 'system', 'theory',
                             'chapter', 'organization', 'overview', 'list', 'era']},
    'label':       {'required': True,  'type': str},
    'description': {'required': False, 'type': str},
    'tags':        {'required': False, 'type': list},
    'born':        {'required': False, 'type': int},
    'died':        {'required': False, 'type': int},
    'era':         {'required': False, 'type': str},
    'affiliation': {'required': False, 'type': (str, list)},
    'aliases':     {'required': False, 'type': list},
}
```

## 校验脚本

```python
import json, pathlib
from typing import Any

def validate_frontmatter(pages_json: str = 'docs/wiki/pages.json') -> dict:
    pages = json.load(open(pages_json))['pages']
    report = {
        'missing_required': [],   # 必填字段缺失
        'type_errors': [],        # 类型错误
        'enum_violations': [],    # 值域违规
        'format_issues': [],      # 格式不一致（如tags是字符串）
    }
    
    for slug, info in pages.items():
        for field, rules in FIELD_SCHEMA.items():
            value = info.get(field)
            
            # 必填检查
            if rules['required'] and value is None:
                report['missing_required'].append({'slug': slug, 'field': field})
                continue
            
            if value is None:
                continue
            
            # 类型检查
            expected = rules['type']
            if not isinstance(value, expected):
                report['type_errors'].append({
                    'slug': slug, 'field': field,
                    'expected': str(expected), 'got': type(value).__name__,
                    'value': str(value)[:50]
                })
            
            # 值域检查
            if 'enum' in rules and value not in rules['enum']:
                report['enum_violations'].append({
                    'slug': slug, 'field': field,
                    'value': value, 'allowed': rules['enum']
                })
    
    return report
```

## 自动修复规则

| 问题 | 自动修复 | 需人工 |
|------|---------|--------|
| `born: "1943"` → `born: 1943` | ✅ 字符串→整数转换 | — |
| `type: Person` → `type: person` | ✅ 小写化 | — |
| `tags: "AI"` → `tags: ["AI"]` | ✅ 字符串→列表 | — |
| `type` 缺失 | ❌ | 人工指定 |
| `type: foo` 未知值 | ❌ | 人工指定 |

```python
def auto_fix(slug: str, field: str, value: Any, issue_type: str) -> Any:
    """返回修复后的值，或 None 表示无法自动修复"""
    if issue_type == 'type_error':
        if field in ('born', 'died') and isinstance(value, str):
            try:
                return int(value)
            except ValueError:
                return None
        if field == 'type' and isinstance(value, str):
            return value.lower()
        if field == 'tags' and isinstance(value, str):
            return [value]
    return None
```

## 执行步骤

1. 运行 `validate_frontmatter()` 生成报告
2. 自动修复可机械处理的问题
3. 输出人工决策清单（`missing_required` + `enum_violations`）
4. 修复通过 `edit_page.py` 写入（遵守页面写入铁律）
5. 重新运行 `build_registry.py` 验证

## WU 说明

15 WU（含规则定义 3 WU + 扫描报告 4 WU + 自动修复 4 WU + 人工决策清单 4 WU）。
