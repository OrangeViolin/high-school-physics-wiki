---
id: AFF2-reference-affiliation-infer
group: AFF
wu: 80
diff_limit: 每轮≤50篇推断
sources: [shiji-kb]
scope: academic-text
applicable: true
origin: ai-history wiki 为521篇参考文献推断affiliation字段；五层优先级推断策略含时间线感知；affiliation_infer.py；affiliation_log.md；2026-05 实践
tags: []
born: 2026-05-12
---

# AFF2 reference-affiliation-infer — 参考文献 affiliation 五层推断

**定义**：通过五层优先级推断策略为 `type=reference` 词条的 `affiliation` 字段赋值，核心特点是**时间线感知**（跨机构学者按发表年份匹配正确机构）。推断过程记录到 `affiliation_log.md`。

## 五层推断策略

```python
def infer_affiliation(slug: str, info: dict, 
                       person_pages: dict, bib_data: dict) -> tuple[str | list, str]:
    """
    返回 (affiliation_value, source)
    source: 'person_map' | 'timeline' | 'bibtex_meta' | 'description' | 'web_search' | 'skip'
    """
    year = info.get('year')
    authors = extract_authors_from_bib(bib_data)
    
    # === 第一层：BibTeX school/institution 字段 ===
    bib_school = bib_data.get('school') or bib_data.get('institution')
    if bib_school:
        return bib_school, 'bibtex_school'
    
    # === 第二层：出版商→机构映射 ===
    publisher = bib_data.get('publisher', '')
    PUBLISHER_MAP = {
        'MIT Press': '麻省理工学院',
        'Cambridge University Press': '剑桥大学',
        'Oxford University Press': '牛津大学',
        'Stanford University Press': '斯坦福大学',
        'Princeton University Press': '普林斯顿大学',
    }
    for pub_key, org in PUBLISHER_MAP.items():
        if pub_key in publisher:
            return org, 'publisher_map'
    
    # === 第三层：人物页面直接映射 ===
    if authors:
        first_author = authors[0]
        if first_author in person_pages:
            person_aff = person_pages[first_author].get('affiliation')
            if person_aff:
                return person_aff, 'person_map'
    
    # === 第四层：时间线感知（跨机构学者）===
    TIMELINE_RULES = {
        '辛顿': [
            (None, 2013, '多伦多大学'),
            (2013, None, '谷歌'),
        ],
        'Geoffrey Hinton': [
            (None, 2013, '多伦多大学'),
            (2013, None, '谷歌'),
        ],
        '吴恩达': [
            (None, 2014, '斯坦福大学'),
            (2014, 2017, '百度'),
            (2017, None, '独立'),
        ],
        # 更多跨机构学者规则...
    }
    if authors and year:
        for author in authors[:2]:
            if author in TIMELINE_RULES:
                rules = TIMELINE_RULES[author]
                for start, end, org in rules:
                    start_ok = start is None or year >= start
                    end_ok = end is None or year < end
                    if start_ok and end_ok:
                        return org, f'timeline({author})'
    
    # === 第五层：描述文本提取 ===
    description = info.get('description', '')
    for org_name in known_orgs:
        if org_name in description:
            return org_name, 'description_text'
    
    return None, 'needs_manual'

def should_skip(info: dict) -> bool:
    """期刊本身、科普读物、影视作品不标注 affiliation"""
    SKIP_TYPES = ['期刊', '杂志', '报纸', '纪录片', '电影', '播客']
    description = info.get('description', '')
    return any(t in description for t in SKIP_TYPES)
```

## 批量执行脚本

```bash
# affiliation_infer.py 支持三种模式

# 报告模式（dry run）
python3 wiki/scripts/affiliation_infer.py --report

# 应用模式（实际写入）
python3 wiki/scripts/affiliation_infer.py --apply --batch 50

# 批量限制模式（每次处理N篇）
python3 wiki/scripts/affiliation_infer.py --apply --limit 50 --start 0
```

## 推断日志格式（affiliation_log.md）

```markdown
## 批次4（2026-05-12）

| slug | affiliation | 推断来源 | 置信度 |
|------|-------------|---------|--------|
| attention-is-all-you-need | [谷歌] | person_map(Vaswani) | 高 |
| imagenet-classification-dcnn | [多伦多大学] | timeline(Hinton,2012) | 高 |
| perceptrons | [麻省理工学院] | person_map(Minsky) | 高 |

### 跳过项
- 《自然》杂志：期刊本身，不标注
- 《奇点临近》：科普读物，无机构归属
```

## 不适用范围

```
❌ 期刊条目本身（Science/Nature等）
❌ 科普读物（《奇点临近》《GEB》等）
❌ 影视/播客（纪录片、TED演讲等）
❌ 编辑文集（affiliation 应标注各章作者，超出范围）
```

## WU 说明

80 WU（首次批量326篇：BibTeX解析 20 WU + 人物映射 20 WU + 时间线规则 20 WU + 写入+记录 20 WU）。增量 5 WU/篇。
