---
id: LNK15-alias-namespace-dedup
group: LNK
wu: 25
diff_limit: 每轮≤100页审计，冲突修复每轮≤10条
sources: [shiji-kb]
scope: general
applicable: true
origin: three-body wiki中短别名（如"叶""汪"）被多个页面注册，导致 wikilink 解析歧义；2026-04 alias冲突检测实践
tags: [detect, audit, wikilink, edit]
born: 2026-05-12---

# LNK15 alias-namespace-dedup — 别名命名空间去重

**定义**：对 wiki 全局别名注册表（`pages.json` 中所有页面的 `aliases` 字段）进行唯一性审计，检测多页面共享同一别名导致的解析歧义，并通过延伸别名或添加消歧后缀来解决冲突。

## 为什么需要此动作

wiki 内部链接通过别名解析（`[[叶]]` → `[[叶文洁]]`）。当多个页面注册相同别名时：
- `build_registry.py` 可能报警或静默选择一个（依实现而定）
- 正文中的 wikilink 指向错误页面
- 2-char 超短别名（"叶""汪""罗"）歧义风险极高

## 冲突类型

```
类型A：完全相同别名
  "叶" → 叶文洁 (person) ✅
  "叶" → 叶哲泰 (person) ❌ 冲突

类型B：大小写/繁简变体
  "ETO" → 地球三体组织 ✅
  "eto" → 地球三体组织 ✅（同一页面，允许）

类型C：跨项目污染（多wiki合并时）
  "威尔逊" → 不同项目的同名人物（需加命名空间前缀）
```

## 审计脚本

```python
import json
from collections import defaultdict

def audit_alias_conflicts(pages_json: str = 'docs/wiki/pages.json'):
    pages = json.load(open(pages_json))['pages']
    
    alias_map = defaultdict(list)  # alias → [slug列表]
    
    for slug, info in pages.items():
        # id 本身也是别名
        alias_map[slug].append(slug)
        # label 也作为别名
        if label := info.get('label'):
            alias_map[label].append(slug)
        # aliases 字段
        for alias in info.get('aliases', []):
            alias_map[alias].append(slug)
    
    conflicts = {
        alias: slugs
        for alias, slugs in alias_map.items()
        if len(set(slugs)) > 1  # 去重后仍有多个页面
    }
    
    # 按风险等级分类
    high_risk = {a: s for a, s in conflicts.items() if len(a) <= 2}
    medium_risk = {a: s for a, s in conflicts.items() if 3 <= len(a) <= 4}
    low_risk = {a: s for a, s in conflicts.items() if len(a) > 4}
    
    return {'high': high_risk, 'medium': medium_risk, 'low': low_risk, 'all': conflicts}
```

## 冲突解决策略

```
策略1：延伸短别名（推荐）
  "叶" 冲突 → 叶文洁保留 "叶"（更核心人物）
              叶哲泰使用 "叶哲泰" 或 "叶（父）"

策略2：添加消歧后缀
  "威尔逊（三体）" vs "威尔逊（红楼）"（跨项目）

策略3：删除歧义别名（保守）
  两个页面都删掉该短别名，改用全名引用
```

## 高风险别名校验

```python
def validate_high_risk_alias(alias: str, corpus_dir: str = 'wiki/corpus'):
    """对2字符别名，搜索全语料确认歧义风险"""
    import subprocess
    result = subprocess.run(
        ['grep', '-r', f'[[{alias}]]', corpus_dir],
        capture_output=True, text=True
    )
    usages = result.stdout.strip().split('\n')
    return {
        'alias': alias,
        'usage_count': len([u for u in usages if u]),
        'usages': usages[:10]  # 前10个使用位置
    }
```

## 执行步骤

1. 运行 `audit_alias_conflicts()` 输出冲突清单
2. 高风险（≤2字符）冲突逐一人工确认
3. 对中高风险冲突运行 `validate_high_risk_alias()` 查看实际使用
4. 按"核心度"决定哪个页面保留短别名（出现频次高者优先）
5. 修改非核心页面的 `aliases` 字段（通过 `edit_page.py`）
6. 重新 `build_registry.py` 验证冲突清零

## WU 说明

25 WU（含全库别名审计 10 WU + 冲突分类 5 WU + 人工决策与修复 10 WU）。冲突条数 > 20 时每增加10条增加 5 WU。
