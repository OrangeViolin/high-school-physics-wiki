---
id: QLT7-list-page-gap
group: QLT
wu: 20
diff_limit: 每轮≤5个列表页审计
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body 发现 type=list 页面中收录成员与实际已存在词条不同步（词条新建后未更新列表页）；2026-04 实践
tags: [detect, audit, quality]
born: 2026-05-12---

# QLT7 list-page-gap — 列表页成员缺口检测

**定义**：对 `type: list` 页面进行成员缺口审计，检测已有独立词条但未被列表页收录的遗漏项，以及列表页中指向不存在词条的悬空链接，并补全或修复。

## 为什么需要此动作

wiki 有两类覆盖机制：
1. **tags 聚合**：通过 frontmatter `tags` 字段动态查询
2. **type=list 页面**：手工维护的静态成员列表

`type: list` 页面往往在项目早期手工创建，随后词条大量新建，但列表页未同步更新，导致：
- 列表页显示 20 个成员，实际已有 35 个词条
- 新建词条找不到入口（未被任何列表页收录）
- 悬空链接（列表页中引用了尚未创建的词条）

## 检测脚本

```python
import json, re, pathlib

import sys
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file

pages_root = pathlib.Path('docs/wiki/pages')

def audit_list_pages(pages_json: str = 'docs/wiki/pages.json') -> dict:
    pages = json.load(open(pages_json))['pages']
    
    # 找出所有 type=list 页面
    list_pages = {slug: info for slug, info in pages.items() 
                  if info.get('type') == 'list'}
    
    report = {}
    
    for list_slug, list_info in list_pages.items():
        # 从列表页正文提取 wikilink（[[XXX]]）
        content_path = find_page_file(list_slug, pages_root)
        if content_path is None:
            continue
        
        content = content_path.read_text()
        linked_slugs = set(re.findall(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', content))
        
        # 分析：列表页用了哪些 tags/criteria 来界定"应收录谁"
        # （从 frontmatter 的 description 或约定字段推断）
        criteria_tag = list_info.get('list_tag') or list_info.get('tags', [None])[0]
        
        if criteria_tag:
            # 找出所有带该 tag 的页面
            should_be_members = {
                slug for slug, info in pages.items()
                if criteria_tag in info.get('tags', [])
            }
            missing = should_be_members - linked_slugs
            dangling = linked_slugs - set(pages.keys())
            
            report[list_slug] = {
                'criteria_tag': criteria_tag,
                'currently_linked': len(linked_slugs),
                'should_be': len(should_be_members),
                'missing': sorted(missing),
                'dangling': sorted(dangling)
            }
    
    return report
```

## 输出示例

```
列表页缺口报告：
  金陵十二钗列表（honglou）:
    criteria_tag: 金陵十二钗
    当前收录: 12 项
    应收录: 12 项
    缺口: 0 ✅

  三体人物列表:
    criteria_tag: 人物
    当前收录: 45 项
    应收录: 67 项
    缺口: 22 项 ⚠️
    dangling: ["史强的儿子", "章北海的父亲"]  # 悬空链接
```

## 修复优先级

```
P0 悬空链接：链接指向不存在的词条 → 删除或替换
P1 高覆盖缺口：已有词条但未收录（≥5项）→ 补充收录
P2 低覆盖缺口：已有词条但未收录（1-4项）→ 可推迟
```

## 与 tags 查询的关系

```
type=list 页面 vs ::: query 块：

  ::: query 块：动态，每次渲染时重新查询，自动收录新词条
  type=list 页面：静态，手工维护，需定期 QLT7 审计

建议：当列表页成员 > 20 时，将静态列表迁移为 ::: query 动态查询块
```

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| criteria_tag 未标注 | 部分列表页没有明确的判断 tag | 人工阅读列表页描述推断 |
| 列表页包含非同类成员 | 如"主要人物列表"混合多种类型 | 分子列表审计 |
| 同一词条多个别名链接 | `[[叶文洁]]` 和 `[[叶]]` 各计一次 | 去重处理 |

## WU 说明

20 WU（含列表页扫描 5 WU + 成员缺口检测 8 WU + 悬空链接检测 4 WU + 修复报告 3 WU）。
