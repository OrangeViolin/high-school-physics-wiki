---
id: FLD7-domain-field-backfill
group: FLD
wu: 30
diff_limit: 每轮≤100页回填
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 批量为词条回填 cat/event_type/dynasty 等领域语义字段；解决早期词条缺失分类字段导致过滤/统计失效的问题；2026-05 实践
tags: [fix, frontmatter, content, edit]
born: 2026-05-12---

# FLD7 domain-field-backfill — 领域语义字段批量回填

**定义**：通过规则推断或 LLM 分类，批量为缺失 `cat`（人物分类）、`event_type`（事件类型）、`dynasty`（朝代）等领域语义字段的词条回填正确值，确保分类过滤和统计查询的完整性。

## 支持的字段

### cat 字段（人物分类，type=person）

```python
CAT_VALUES = [
    '帝王', '宗室', '将相', '将领', '谋臣', '谏臣',
    '权臣', '忠臣', '外戚宦官', '学者文士', '刺客游侠', '外交'
]

def infer_cat(slug: str, content: str, description: str) -> str | None:
    """基于关键词推断 cat 值"""
    CAT_RULES = [
        ('帝王', ['皇帝', '天子', '即位', '驾崩', '年号', '庙号', '谥号']),
        ('谏臣', ['谏', '直言', '上书', '极谏', '封驳']),
        ('将领', ['将军', '节度使', '都督', '行军', '征讨', '平叛']),
        ('权臣', ['专权', '把持朝政', '排斥异己', '独揽']),
        ('外戚宦官', ['宦官', '内侍', '外戚', '太后', '后党']),
        ('学者文士', ['著书', '修史', '经学', '文章', '诗文']),
    ]
    
    text = content + ' ' + description
    scores = {}
    for cat, keywords in CAT_RULES:
        score = sum(1 for kw in keywords if kw in text)
        if score > 0:
            scores[cat] = score
    
    if not scores:
        return None
    return max(scores, key=scores.get)
```

### event_type 字段（事件分类，type=event）

```python
EVENT_TYPE_VALUES = [
    '战争', '战役', '政变', '改革', '外交', '叛乱', '继位', '礼制', '灾害'
]

def infer_event_type(content: str, tags: list) -> str | None:
    EVENT_RULES = {
        '战争': ['战争', '征伐', '用兵', '出师'],
        '战役': ['战役', '之战', '决战', '攻城'],
        '政变': ['政变', '宫变', '弑君', '夺位', '逼宫'],
        '改革': ['变法', '改革', '新政', '革新', '更制'],
        '叛乱': ['叛乱', '起义', '造反', '叛变', '反叛'],
        '继位': ['继位', '即位', '传位', '禅让', '登基'],
        '外交': ['和亲', '结盟', '朝贡', '册封', '遣使'],
        '灾害': ['旱灾', '水灾', '蝗灾', '地震', '饥荒'],
    }
    
    text = ' '.join(tags) + ' ' + content[:500]
    for event_type, keywords in EVENT_RULES.items():
        if any(kw in text for kw in keywords):
            return event_type
    return None
```

### dynasty 字段（朝代，通用）

```python
DYNASTY_PATTERNS = [
    ('先秦', ['周', '春秋', '战国', '秦以前']),
    ('秦', ['秦始皇', '秦二世', '秦朝']),
    ('西汉', ['汉高祖', '汉武帝', '西汉', '前汉']),
    ('东汉', ['东汉', '光武帝', '后汉']),
    ('魏晋', ['曹魏', '西晋', '东晋', '三国']),
    ('南北朝', ['南朝', '北朝', '宋齐梁陈', '北魏']),
    ('隋', ['隋文帝', '隋炀帝', '隋朝']),
    ('唐', ['唐太宗', '唐玄宗', '大唐', '开元', '贞观']),
    ('五代', ['五代', '后梁', '后唐', '后晋', '后汉', '后周']),
    ('宋', ['宋太祖', '宋朝', '北宋', '南宋']),
]

def infer_dynasty(content: str, tags: list, pns: list) -> str | None:
    """通过内容关键词和PN卷号推断朝代"""
    text = ' '.join(tags) + ' ' + content[:300]
    for dynasty, keywords in DYNASTY_PATTERNS:
        if any(kw in text for kw in keywords):
            return dynasty
    return None
```

## 批量执行

```python
def backfill_domain_fields(pages_dir: str, pages_json: dict,
                           dry_run: bool = False) -> dict:
    report = {'person': 0, 'event': 0, 'dynasty': 0, 'skipped': 0}
    
    for slug, info in pages_json.items():
        page_type = info.get('type', '')
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not content_path.exists():
            continue
        content = content_path.read_text()
        
        updates = {}
        
        if page_type == 'person' and not info.get('cat'):
            inferred = infer_cat(slug, content, info.get('description', ''))
            if inferred:
                updates['cat'] = inferred
                report['person'] += 1
        
        if page_type == 'event' and not info.get('event_type'):
            inferred = infer_event_type(content, info.get('tags', []))
            if inferred:
                updates['event_type'] = inferred
                report['event'] += 1
        
        if not info.get('dynasty'):
            pns = re.findall(r'（(\d{3})-\d{3}）', content)
            inferred = infer_dynasty(content, info.get('tags', []), pns)
            if inferred:
                updates['dynasty'] = inferred
                report['dynasty'] += 1
        
        if updates and not dry_run:
            inject_frontmatter_fields(slug, updates)  # 通过 edit_page.py
    
    return report
```

## WU 说明

30 WU（字段缺失扫描 5 WU + 推断分类 15 WU + 批量写入 10 WU）。每轮上限100页，超出则分批执行。
