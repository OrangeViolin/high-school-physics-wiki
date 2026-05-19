---
id: SCN13-theme-batch-discover
group: SCN
wu: 100
diff_limit: 每轮≤1个主题域（8-10个候选）
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 以主题域（动植物/天文历法/经济/成语/器物）为单位穷举式扫描语料，批量发现并建立词条；系统性覆盖 discover 频率扫描无法触及的"领域完整性"；2026-05 实践
tags: [discover, scan, batch]
born: 2026-05-17
---

# SCN13 theme-batch-discover — 主题域穷举式批量发现

**定义**：以语义主题域（动植物/天文/器物/经济/法律/礼制/成语等）为单位，根据预定义的领域候选词汇列表，逐个验证 corpus 命中情况，将尚未建页的候选词汇按命中数排序后批量入队，实现领域维度的系统性覆盖。

## 与 SCN10 的区别

- **SCN10**（category-exhaustive-discover）：以 wiki 内部分类体系为驱动，发现现有分类下的缺口
- **SCN13**（theme-batch-discover）：以**外部领域知识**为驱动（手工准备领域候选词汇表），发现语料中存在但尚无词条的领域实体

SCN10 是 wiki 内部视角，SCN13 是领域专家视角。

## 主题域分组（tongjian 案例）

```python
THEMES = {
    '动植物': {
        '大型哺乳': ['虎', '豹', '狼', '熊', '鹿', '麋', '犀', '貘', '象'],
        '家畜': ['马', '牛', '羊', '猪', '鸡', '狗'],
        '鸟类': ['鸦', '雁', '燕', '鹊', '凤', '鹤', '鹰', '隼'],
        '鱼类': ['鲤', '鲫', '鳜', '鳢', '鲸'],
        '五谷': ['稻', '黍', '稷', '麦', '菽'],
        '树木': ['桐', '柏', '松', '梓', '槐', '榆', '桑'],
    },
    '天文历法': {
        '星象': ['荧惑', '太白', '岁星', '填星', '辰星', '彗星'],
        '历法': ['置闰', '节气', '朔望', '晦朔', '交食'],
        '星占': ['日食', '月食', '天狗', '客星'],
    },
    '经济': {
        '财政': ['常平仓', '义仓', '漕运', '和籴', '算缗', '告缗'],
        '货币': ['铜钱', '绢帛', '盐铁', '钱荒'],
        '土地': ['均田', '租庸调', '两税法', '屯田'],
    },
    # ... 更多主题域
}
```

## 执行流程

```python
def theme_batch_discover(theme: str, subtheme: str) -> list:
    """
    对一个子主题域穷举式发现
    """
    candidates = THEMES[theme][subtheme]
    pages = load_pages_json()
    results = []
    
    for word in candidates:
        # 跳过已有词条
        if word in pages:
            continue
        
        # 验证语料命中
        hits = corpus_search(word, max=5)
        if len(hits) >= 2:  # 至少2次命中才入队
            results.append({
                'word': word,
                'theme': f'{theme}/{subtheme}',
                'hits': len(hits),
                'best_pn': hits[0]['pn'],
                'preview': hits[0]['text'][:100]
            })
    
    # 按命中数排序
    return sorted(results, key=lambda x: x['hits'], reverse=True)
```

## 领域候选词汇表维护

```
候选词汇表来源：
1. 领域专家知识（手工准备，一次性成本）
2. 外部词典（动植物学名/官职辞书/礼制辞典）
3. 已有词条的"相关词条"节中未建页的链接
4. corpus_search 的"相关词"推荐

维护规则：
- 每个主题域一个 CSV 文件（themes/动植物.csv）
- 已建页的词汇标记 status=done，不重复检索
- 新增候选词汇追加到 CSV 末尾
```

## 与 SCN12 的协同

```
SCN12（按卷扫描）发现的候选 → 按领域归入 SCN13 的候选表
SCN13（按主题发现）的结果 → 按卷号标注 PN，写入 queue.md

两者互补：
  - SCN12 系统性，但依赖卷内结构
  - SCN13 完整性，但依赖预定义词汇表
```

## WU 说明

100 WU（含候选词汇准备 30 WU + corpus 验证 30 WU + 排序入队 20 WU + 首批建页 20 WU）。每额外一个子主题域 +30 WU。
