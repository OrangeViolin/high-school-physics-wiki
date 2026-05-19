---
id: NEW19-homonym-disambig
group: NEW
wu: 60
diff_limit: 每轮≤10组同名人物处理
sources: [shiji-kb]
scope: classical-chinese
applicable: true
origin: tongjian wiki 中同名跨朝代人物（如"王建"有战国齐王建和五代前蜀王建）的消歧义规程；通过后缀命名+行内消歧注双重机制区分；2026-05 实践
tags: []
born: 2026-05-17
---

# NEW19 homonym-disambig — 历史人物同名消歧义规程

**定义**：当 wiki 中存在同名但身份/朝代不同的历史人物时，按"命中数优先"原则决定主词条归属，通过 `词条名_(朝代/身份)` 后缀命名消歧义页，并在各词条正文末尾添加标准化行内消歧注，实现语义精确区分。

## 为什么需要此动作

历史跨度大的 wiki（通鉴覆盖前403年至公元959年，16个朝代）中，同名人物极为普遍：
- 人名：王建（战国/五代）、刘辟（东汉/北齐）、韩弘（隋/唐）、李渊（多人）
- 地名：长子（山西地名 vs 嫡长子）
- 概念：关内（地名 vs 官号"关内侯"前缀）

现有 HKP32-single-char-disambig 处理单字页面消歧义改名；本动作处理**同名多人**的创建决策和行内标注。

## 决策流程

```python
def disambig_strategy(name: str, candidates: list) -> dict:
    """
    candidates: [{'dynasty': '战国', 'count': 12}, {'dynasty': '五代', 'count': 3}]
    """
    if len(candidates) == 1:
        return {'action': 'direct_create', 'slug': name}
    
    # 按语料命中数排序
    sorted_candidates = sorted(candidates, key=lambda x: x['count'], reverse=True)
    primary = sorted_candidates[0]  # 命中最多的作为主词条
    
    if primary['count'] >= 3 * sorted_candidates[1]['count']:
        # 主要义项远多于次要义项：主词条不加后缀，次要义项加后缀
        return {
            'action': 'primary_no_suffix',
            'primary_slug': name,
            'secondary_slugs': [f"{name}_({c['dynasty']})" for c in sorted_candidates[1:]]
        }
    else:
        # 命中数相近：全部加后缀，主词条建为消歧义页
        return {
            'action': 'all_suffix',
            'disambig_slug': name,  # 建消歧义页
            'slugs': [f"{name}_({c['dynasty']})" for c in sorted_candidates]
        }
```

## 行内消歧注格式

```
（按：通鉴另有[朝代][身份简述][姓名]（PN引注），与本条[朝代][身份简述]非同一人。）
```

**示例（王建词条末尾）**：
```
（按：通鉴另有五代前蜀君主王建（265-047），与本条战国齐王王建（006-012）非同一人。）
```

## 与已有动作的关系

- **HKP32**：已有页面改名（单字概念 → 字_(类别)）
- **HKP46**：alias 字段去重（wikilink 解析冲突）
- **NEW19**：创建阶段的命名决策 + 行内消歧注（本动作）

三者处理歧义问题的不同阶段，协同使用。

## 同名地名的特殊处理

```
地名同名：
  长子（地名）vs 长子（亲属关系词）
  → 地名用 [[长子_(地名)]]，词义用 [[长子]] 即可（无需消歧义页）
  → 因为"长子"作亲属词时不会是 wikilink 目标

地名异名：
  "长安"在不同朝代也叫"大兴城""京兆"等
  → 在别名（aliases）字段记录异名，主 slug 用最通用的名称
```

## WU 说明

60 WU（含同名检测 15 WU + 命中数比较决策 10 WU + 消歧义页面创建 20 WU + 行内消歧注添加 15 WU）。每增加一组同名 +20 WU。
