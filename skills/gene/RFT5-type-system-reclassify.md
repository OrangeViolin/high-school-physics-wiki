---
id: RFT5-type-system-reclassify
group: RFT
wu: 50
diff_limit: 每轮≤5个新类型定义，≤50页迁移
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki reclassify_concepts.py将concept类型词条重分类为theory/system/method等细分类型；解决早期建库时类型体系不完整导致的粗分类问题；2026-05 实践
tags: [evolve, fix, entity, batch, edit]
born: 2026-05-12---

# RFT5 type-system-reclassify — 类型体系扩展与批量迁移

**定义**：在 wiki 类型体系扩展（新增 `theory`、`system`、`method` 等细分类型）后，将历史词条从旧类型（如 `concept`）批量迁移到正确的新类型，并同步更新 frontmatter。

## 问题背景

Wiki 建立初期通常只有少数基础类型（`person/concept/event`）。随着词条数量增长，`concept` 下包含了各类异质词条：
- 纯理论框架 → 应迁移到 `theory`
- 具体系统/程序 → 应迁移到 `system`
- 方法论/技术路线 → 应迁移到 `method`
- 历史运动/思潮 → 应迁移到 `movement`

不迁移会导致 `::: query type=theory` 等过滤无法正确命中旧词条。

## 分类推断规则

```python
RECLASSIFY_RULES = {
    'theory': {
        'keywords': ['理论', '假说', '定理', '定律', '学说', '原理', '框架'],
        'name_patterns': [r'.+理论$', r'.+假说$', r'.+定理$', r'.+学$'],
        'description_patterns': [r'一种.+理论', r'提出了.+假说'],
    },
    'system': {
        'keywords': ['系统', '程序', '软件', '平台', '架构', '网络'],
        'name_patterns': [r'.+系统$', r'.+程序$', r'[A-Z]{2,}$'],
        'description_patterns': [r'一个.+系统', r'计算机程序'],
    },
    'method': {
        'keywords': ['方法', '算法', '技术', '方案', '途径', '策略'],
        'name_patterns': [r'.+算法$', r'.+方法$', r'.+技术$'],
        'description_patterns': [r'一种方法', r'一种算法'],
    },
    'movement': {
        'keywords': ['运动', '思潮', '主义', '流派', '学派', '学校'],
        'name_patterns': [r'.+主义$', r'.+运动$', r'.+学派$'],
        'description_patterns': [r'一种思想运动', r'历史上的.+运动'],
    },
}

def infer_new_type(slug: str, info: dict, content: str) -> str | None:
    """推断应当迁移到的新类型"""
    if info.get('type') != 'concept':
        return None  # 只处理 concept 类型
    
    description = info.get('description', '')
    text = slug + ' ' + description + ' ' + content[:200]
    
    scores = {}
    for new_type, rules in RECLASSIFY_RULES.items():
        score = 0
        # 关键词匹配
        score += sum(2 for kw in rules['keywords'] if kw in text)
        # 名称模式匹配
        score += sum(3 for p in rules['name_patterns'] if re.search(p, slug))
        # 描述模式匹配
        score += sum(2 for p in rules['description_patterns'] if re.search(p, description))
        if score > 0:
            scores[new_type] = score
    
    if not scores:
        return None
    
    best_type = max(scores, key=scores.get)
    best_score = scores[best_type]
    
    # 置信度阈值：得分 >= 3 才自动迁移
    if best_score >= 3:
        return best_type
    return None  # 低置信度，需人工确认
```

## 批量迁移执行

```python
def reclassify_batch(pages_dir: str, pages_json: dict,
                     dry_run: bool = True) -> dict:
    report = {
        'total_concepts': 0,
        'to_migrate': [],
        'ambiguous': [],  # 需人工确认
        'no_change': 0,
    }
    
    for slug, info in pages_json.items():
        if info.get('type') != 'concept':
            continue
        
        report['total_concepts'] += 1
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not content_path.exists():
            continue
        content = content_path.read_text()
        
        new_type = infer_new_type(slug, info, content)
        
        if new_type:
            report['to_migrate'].append({
                'slug': slug,
                'old_type': 'concept',
                'new_type': new_type,
                'description': info.get('description', '')[:50],
            })
            if not dry_run:
                update_frontmatter_field(slug, 'type', new_type)  # 通过 edit_page.py
        else:
            report['no_change'] += 1
    
    return report
```

## 迁移后验证

```python
def validate_migration(pages_dir: str, pages_json: dict, migrated_slugs: list):
    """验证迁移后的词条是否仍能被 ::: query 正确命中"""
    for slug in migrated_slugs:
        info = pages_json.get(slug, {})
        new_type = info.get('type')
        # 验证对应类型的 query 能命中此词条
        query_result = run_query(f'type={new_type}', pages_json)
        assert slug in query_result, f'{slug} 迁移后未被 type={new_type} 查询命中'
```

## 典型迁移示例

以学术/科技百科为例（各项目按自身分类体系调整）：

```
concept → theory: 完备性概念, 复杂度概念, 等价类概念
concept → system:  解释器, 通用求解器, 专家系统
concept → method:  学习算法, 搜索算法, 优化方法
concept → movement: 学术思潮, 理论流派, 技术热潮
```

## WU 说明

50 WU（类型定义 10 WU + 全库分类推断 20 WU + 迁移执行 10 WU + 验证 10 WU）。
