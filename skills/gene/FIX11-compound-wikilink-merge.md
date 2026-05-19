---
id: FIX11-compound-wikilink-merge
group: FIX
wu: 40
diff_limit: 每轮≤500处修复
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki H23修复[[地名]][[官名]]→[[地名官名]]（1341处），H24修复分裂复合词wikilink（2376处）；fix_compound_wikilinks.py；2026-05 实践
tags: [fix, wikilink, batch]
born: 2026-05-12
---

# FIX11 compound-wikilink-merge — 复合词 Wikilink 合并修复

**定义**：检测并合并被错误拆分为相邻独立 wikilink 的复合词，将 `[[地名]][[官名]]`、`[[词A]][[词B]]` 等连续 wikilink 组合还原为正确的单一实体 wikilink `[[地名官名]]`。

## 错误来源

Wikify 工具在处理复合词时可能将一个实体拆成多个相邻 wikilink：
- `[[洛]][[阳]]` → `[[洛阳]]`（地名拆分）
- `[[宰]][[相]]` → `[[宰相]]`（官名拆分）
- `[[节度]][[使]]` → `[[节度使]]`（官职拆分）
- `[[河东]][[节度使]]` → `[[河东节度使]]`（复合官名，如果该词条存在）

## 修复流程

```python
import re, pathlib

def find_compound_candidates(content: str, pages_set: set) -> list:
    """
    找出可能需要合并的相邻 wikilink 对
    返回 [(original, merged_slug, position), ...]
    """
    # 匹配相邻两个 wikilink（中间无空格/标点）
    PATTERN = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]*)?\]\]\[\[([^\]|]+)(?:\|[^\]]*)?\]\]')
    
    candidates = []
    for m in PATTERN.finditer(content):
        slug_a = m.group(1)
        slug_b = m.group(2)
        merged = slug_a + slug_b
        
        # 只有合并后的词条在 pages 中才合并
        if merged in pages_set:
            candidates.append({
                'original': m.group(0),
                'merged': f'[[{merged}]]',
                'pos': m.start(),
                'slug_a': slug_a,
                'slug_b': slug_b,
            })
    return candidates

def merge_compound_wikilinks(content: str, pages_set: set) -> tuple[str, int]:
    """返回修复后内容和修复次数"""
    count = 0
    # 需要反复迭代直到没有新的合并（处理嵌套情况）
    for _ in range(5):  # 最多5轮
        candidates = find_compound_candidates(content, pages_set)
        if not candidates:
            break
        # 从后往前替换（避免偏移量失效）
        for c in sorted(candidates, key=lambda x: x['pos'], reverse=True):
            content = content[:c['pos']] + c['merged'] + content[c['pos']+len(c['original']):]
            count += 1
    return content, count
```

## H23 专项：地名+官名模式

```python
# tongjian 特有：[[地名]][[官名]] 的错误率最高
# 因为 wikify 工具对地名和官名单独识别，但复合官职词条更常见

OFFICE_SUFFIXES = ['节度使', '刺史', '都督', '太守', '观察使', '防御使',
                   '经略使', '招讨使', '安抚使', '转运使', '留守']

def detect_place_office_pattern(content: str, pages_set: set) -> list:
    """专门检测 [[地名]][[官职后缀]] 模式"""
    results = []
    for suffix in OFFICE_SUFFIXES:
        pattern = re.compile(r'\[\[([^\]]+)\]\]\[\[' + re.escape(suffix) + r'\]\]')
        for m in pattern.finditer(content):
            merged = m.group(1) + suffix
            if merged in pages_set:
                results.append({'original': m.group(0), 'merged': f'[[{merged}]]'})
    return results
```

## H24 专项：通用复合词分裂

```python
# H24 处理更通用的复合词分裂
# 包括两字词、三字词被拆开的情况

def scan_all_compound_errors(pages_dir: str, pages_set: set) -> dict:
    report = {'total': 0, 'files': []}
    for f in pathlib.Path(pages_dir).rglob('*.md'):
        content = f.read_text()
        _, count = merge_compound_wikilinks(content, pages_set)
        if count > 0:
            report['total'] += count
            report['files'].append({'file': f.name, 'fixes': count})
    return report
```

## 与 LNK 系列的区别

- **LNK**：处理 wikilink 目标不存在/指向错误页的情况
- **FIX11**：处理 wikilink 本身被错误拆分的情况（目标页可能都存在，但拆分后的 wikilink 指向细粒度而非所需复合词）

## 执行顺序

1. 先执行 H23（地名+官名，高优先级，命中率高）
2. 再执行 H24（通用复合词，需要 pages_set 支持验证）
3. 最后人工审核边缘案例（合并后词条不存在的情况）

## WU 说明

40 WU（全库扫描 10 WU + H23批量修复 15 WU + H24通用修复 10 WU + 验证 5 WU）。
