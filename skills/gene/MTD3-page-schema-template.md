---
id: MTD3-page-schema-template
group: MTD
wu: 45
diff_limit: 每次反思≤3个新图式模板
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki W9反思轮发现页面质量问题的系统性根因是图式模板缺失；建立细分类型图式积累机制，将高质量词条解构为可复用模板；2026-05 实践
tags: []
born: 2026-05-17
---

# MTD3 page-schema-template — 页面细分类型图式反思与模板积累

**定义**：在 W9 反思轮中，系统性审视当前词条质量问题，识别哪些问题源于"缺少可参考的图式模板"，将高质量词条解构为该细分类型的规范模板，并写入 `local/template/` 目录供后续新建词条参考。

## 与 MTD1/MTD2 的关系

| | MTD1（butler-weekly-reflect） | MTD2（multi-instance-sync） | MTD3（page-schema-template） |
|--|------------------------------|---------------------------|------------------------------|
| 触发 | W5 每轮反思 | 多实例日常同步 | W9 深度反思（每9轮一次） |
| 产出 | 经验摘要+新基因提议 | 状态同步 | 图式模板文件 |
| 范围 | 工作流问题 | 实例协调 | 词条结构标准化 |

## 图式模板的结构

```markdown
<!-- local/template/person-military-commander.md -->
---
template_id: person-military-commander
type: person
cat: 将领
description: 军事将领类人物词条的标准图式
created: 2026-05
based_on: [李晟, 郭子仪, 韦皋]  # 高质量案例来源
---

# {人名}

{一句话描述：生卒年（如有）、活跃朝代、核心成就}

## 生平

### 早年经历

[出身背景，首次入仕/从军经历]（PN引注）

### 主要战役

[按时间顺序列举重要军事行动]（PN引注×3以上）

### 晚年与身后

[晚年遭遇，死亡方式，身后评价]（PN引注）

## 军事贡献

[以要点形式总结军事成就，可含配图]

## 学界评价

> [引用史书原文评价或现代学者评价]（PN或外部引注）

## 相关词条

- [[所属阵营/国家]]
- [[参与的重要战役]]
- [[同时代的搭档/对手]]
```

## 图式发现流程

```python
def discover_schema_gaps(pages_json: dict, pages_dir: str) -> list:
    """
    识别哪些细分类型缺少模板
    返回：[(type, subtype, count, example_slug), ...]
    """
    # 按 type+cat/event_type 分组统计
    type_groups = defaultdict(list)
    for slug, info in pages_json.items():
        page_type = info.get('type', 'unknown')
        cat = info.get('cat') or info.get('event_type') or ''
        key = f'{page_type}/{cat}' if cat else page_type
        type_groups[key].append(slug)
    
    gaps = []
    for key, slugs in type_groups.items():
        # 超过5个词条但没有模板文件的组
        template_path = pathlib.Path(f'local/template/{key.replace("/", "-")}.md')
        if len(slugs) >= 5 and not template_path.exists():
            # 找最高质量的词条作为模板来源
            best_slug = find_best_quality_slug(slugs, pages_dir)
            gaps.append({
                'key': key,
                'count': len(slugs),
                'best_example': best_slug,
                'template_path': str(template_path),
            })
    
    return sorted(gaps, key=lambda x: x['count'], reverse=True)

def extract_schema_from_page(slug: str, pages_dir: str) -> dict:
    """
    将高质量词条解构为图式
    提取：节标题序列、frontmatter字段集、引注密度、blockquote数量
    """
    content = pathlib.Path(f'{pages_dir}/{slug}.md').read_text()
    
    # 提取节结构
    h2_sections = re.findall(r'^## (.+)$', content, re.MULTILINE)
    h3_sections = re.findall(r'^### (.+)$', content, re.MULTILINE)
    
    # 统计关键指标
    pn_count = len(re.findall(r'（\d{3}-\d{3}）', content))
    bq_count = len(re.findall(r'^> ', content, re.MULTILINE))
    
    return {
        'slug': slug,
        'h2_sections': h2_sections,
        'h3_sections': h3_sections,
        'pn_count': pn_count,
        'bq_count': bq_count,
        'has_image': bool(re.search(r'!\[|::: image', content)),
    }
```

## 模板维护规则

```
1. 每个模板基于 ≥3 个高质量词条归纳（不基于单个案例）
2. 模板中 {} 占位符表示需填写的内容
3. 模板中 [] 方括号表示可选节或示例说明
4. 每次新建词条时主动查找对应模板
5. 模板本身是活文档：每 W9 更新一次
```

## WU 说明

45 WU（图式缺口识别 10 WU + 高质量案例解构 15 WU + 模板撰写 15 WU + 目录更新 5 WU）。
