---
id: FIX13-office-table-duplicate-scan
group: FIX
wu: 35
diff_limit: 每轮≤50个官职页诊断
sources: [shiji-kb]
scope: classical-chinese
applicable: true
origin: tongjian wiki 诊断官职历任表中重复记录（同一人多次出现）和伪标题（误提取的非人名字符串）；含6种误提取模式识别；2026-05 实践
tags: [detect, fix, entity]
born: 2026-05-17
---

# FIX13 office-table-duplicate-scan — 官职历任表重复/伪标题诊断

**定义**：系统性扫描 `type=organization`（官职）页面的 `## 历任列表` 表格，识别重复记录（同一人名在同卷出现多次）和伪标题（正则误提取的非人名字符串），生成诊断报告并提供修复建议。

## 问题来源

NEW16（office-page-build）使用正则从语料中提取历任者，但以下情况会导致误提取：
1. **地名误入**：`赴洛阳` → 提取到"洛阳"
2. **动词短语**：`以功迁` → 提取到"功迁"
3. **官职词本身**：`充节度使` → 提取到"节度使"
4. **朝代/国名**：`以回纥` → 提取到"回纥"
5. **重复任职**：同一人在不同PN多次担任同一职，重复出现
6. **别名重复**：同一人的正名和别名同时被提取

## 六种误提取模式

```python
import re

# 误提取模式识别
BAD_PATTERNS = [
    # 模式1：以地理词开头（地名误入）
    ('geo_prefix', re.compile(r'^(东|西|南|北|中|上|下|内|外|河|江|山|海|京|洛|长|太|汉|淮|岭|塞)')),
    
    # 模式2：以动词开头（动词短语）
    ('verb_prefix', re.compile(r'^(以|由|充|迁|除|授|拜|加|改|赐|遥|兼|权|判|知|守|权知|暂)')),
    
    # 模式3：官职词本身（官名被提取为人名）
    ('office_term', re.compile(r'(节度|刺史|都督|太守|侍郎|尚书|中书|门下|同平章|参知|枢密|御史|谏议|翰林|学士|将军|司马|参军|判官|推官)$')),
    
    # 模式4：朝代/国名/民族名
    ('dynasty_term', re.compile(r'^(唐|宋|隋|周|秦|汉|吐蕃|回纥|契丹|党项|奚|室韦|渤海|南诏|吐谷浑)')),
    
    # 模式5：过短（单字，极少是人名）
    ('too_short', lambda name: len(name) <= 1),
    
    # 模式6：过长（超过5字，通常是句子片段）
    ('too_long', lambda name: len(name) > 5),
]

def classify_entry(name: str) -> str:
    """分类：valid / suspicious / likely_bad"""
    for pattern_id, check in BAD_PATTERNS:
        if callable(check):
            if check(name):
                return f'likely_bad:{pattern_id}'
        elif check.search(name):
            return f'suspicious:{pattern_id}'
    return 'valid'
```

## 重复检测

```python
def detect_duplicates_in_table(content: str) -> list:
    """检测历任表中的重复记录"""
    # 提取历任表行：| [[人名]] | 卷号 | ... |
    TABLE_ROW = re.compile(r'\|\s*\[\[([^\]]+)\]\]\s*\|.*?\|.*?\|')
    
    entries = []
    for m in TABLE_ROW.finditer(content):
        name = m.group(1)
        entries.append(name)
    
    # 找重复
    from collections import Counter
    counts = Counter(entries)
    duplicates = {name: count for name, count in counts.items() if count > 1}
    return duplicates

def scan_office_pages(pages_dir: str, pages_json: dict) -> dict:
    report = {
        'total_office_pages': 0,
        'pages_with_issues': [],
    }
    
    for slug, info in pages_json.items():
        if info.get('type') not in ['organization', '官职']:
            continue
        
        page_file = pathlib.Path(f'{pages_dir}/{slug}.md')
        if not page_file.exists():
            continue
        
        content = page_file.read_text()
        if '## 历任列表' not in content:
            continue
        
        report['total_office_pages'] += 1
        
        # 提取所有人名并分类
        TABLE_ROW = re.compile(r'\|\s*\[\[([^\]]+)\]\]\s*\|')
        names = [m.group(1) for m in TABLE_ROW.finditer(content)]
        
        bad_entries = [(n, classify_entry(n)) for n in names if 'bad' in classify_entry(n) or 'suspicious' in classify_entry(n)]
        duplicates = detect_duplicates_in_table(content)
        
        if bad_entries or duplicates:
            report['pages_with_issues'].append({
                'slug': slug,
                'bad_entries': bad_entries,
                'duplicates': duplicates,
                'total_entries': len(names),
            })
    
    return report
```

## 修复策略

```
发现 likely_bad → 直接从历任表删除（确认是误提取）
发现 suspicious → 人工确认后决定删除或保留
发现重复 → 合并同一人的多条记录为一条（保留最早PN，后续PN追加到同一行）
```

## WU 说明

35 WU（扫描所有官职页 10 WU + 分类诊断 10 WU + 生成报告 5 WU + 执行修复 10 WU）。
