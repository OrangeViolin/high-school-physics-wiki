---
id: FLD6-character-relation-standardize
group: FLD
wu: 30
diff_limit: 每轮≤50页
sources: [three-body]
scope: literary-fiction
applicable: true
origin: honglou enrich-person.md 中 father/mother/spouse/servants 等关系字段的标准化实践；字段缺失导致图谱查询失效
tags: []
born: 2026-05-12---

# FLD6 character-relation-standardize — 人物关系字段标准化

**定义**：对 `type: person` 页面的亲属/社会关系 frontmatter 字段（father/mother/spouse/employer/servants 等）进行系统性审计与补全，确保字段一致性，为人物关系图谱查询提供可靠基础。

## 为什么需要此动作

**问题**：person 页面的关系字段往往不一致：
- 有的用 `father: 贾政`，有的用 `father: [[贾政]]`，有的完全省略
- `spouse` 有时是字符串，有时是列表
- `employer` 字段只在部分丫鬟/幕僚页面出现

**后果**：
- 无法用 `frontmatter.father == '贾政'` 统一查询贾政的所有子女
- 关系图谱（如家谱树）渲染出现缺口
- HKP5（补相关词条节）的内容与 frontmatter 数据不一致

## 关系字段体系

```yaml
# 标准关系字段定义
father: [[父亲名]]          # 生父（wikilink格式）
mother: [[母亲名]]          # 生母
spouse: [[配偶名]]          # 主要配偶（若多个用列表）
# spouse: [[[配偶1]], [[配偶2]]]
children: [[[子1]], [[子2]]] # 子女列表
employer: [[主人/上级]]     # 雇主/主子（丫鬟、幕僚用）
servants: [[[仆1]], [[仆2]]] # 直属仆从（主子用）
siblings: [[[兄弟姐妹]]]    # 兄弟姐妹
```

## 字段使用场景规则

| 角色类型 | 必填字段 | 选填字段 |
|---------|---------|---------|
| 主子/贵族 | father, mother | spouse, children, servants |
| 丫鬟/仆从 | employer | father, mother |
| 官员 | father | spouse, children |
| 边缘人物 | — | 有才填 |

## 执行步骤

### 步骤一：审计现状

```python
import json, pathlib

pages = json.load(open('docs/wiki/pages.json'))['pages']
relation_fields = ['father', 'mother', 'spouse', 'employer', 'servants', 'children']

person_pages = {k: v for k, v in pages.items() if v.get('type') == 'person'}
missing = {}

for slug, info in person_pages.items():
    missing_fields = [f for f in relation_fields if f not in info]
    if missing_fields:
        missing[slug] = missing_fields

print(f'关系字段缺失统计：')
for field in relation_fields:
    count = sum(1 for v in missing.values() if field in v)
    print(f'  {field}: {count}/{len(person_pages)} 页缺失')
```

### 步骤二：格式统一

```python
# 将所有关系字段统一为 wikilink 格式
def standardize_relation_field(value):
    if isinstance(value, str):
        if value.startswith('[[') and value.endswith(']]'):
            return value  # 已经是wikilink
        return f'[[{value}]]'
    elif isinstance(value, list):
        return [standardize_relation_field(v) for v in value]
    return value
```

### 步骤三：内容补全（两个数据来源）

**来源A**：从页面正文中提取
```python
# 正文中"父亲XXX"/"母亲XXX"等表达可自动提取
import re
father_pattern = re.compile(r'父亲[是为]?[[【]?([^\]】，。\n]+)')
```

**来源B**：从相关页面的关系节中提取
```python
# 从父亲页面的 children 字段反向获取
# 从主子页面的 servants 字段反向获取
```

### 步骤四：验证关系对称性

```python
# 父子关系应该对称：A.father == B 则 B.children 应含 A
for slug, info in person_pages.items():
    if 'father' in info:
        father_slug = extract_slug(info['father'])
        if father_slug and father_slug in pages:
            father_info = pages[father_slug]
            if slug not in str(father_info.get('children', [])):
                print(f'⚠️ 不对称：{slug}.father={father_slug}，但 {father_slug}.children 未含 {slug}')
```

## 格式标准

```yaml
# ✅ 正确
father: "[[贾政]]"
spouse: "[[王熙凤]]"
servants: ["[[平儿]]", "[[丰儿]]"]

# ❌ 错误（不统一）
father: 贾政          # 缺 wikilink
spouse: [[王熙凤]    # 括号不匹配
servants: 平儿        # 未用列表，未用 wikilink
```

## WU 说明

30 WU（含审计 8 WU + 格式统一 7 WU + 内容补全 10 WU + 对称性验证 5 WU）。每 50 页增加 10 WU。
