---
id: SCN11-corpus-coverage-quantify
group: SCN
wu: 30
diff_limit: 输出报告≤1个
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb CHANGELOG 2026-04-17（标注覆盖率量化体系：字级统计+候选实体发现），2026-05
tags: [discover, scan, coverage]
born: 2026-05-12
---

# SCN11 corpus-coverage-quantify — 语料覆盖率量化

**定义**：从源语料出发，统计**有多少比例的可识别实体/概念已有 wiki 页面**，发现系统性遗漏区域，量化 wiki 的知识覆盖深度，为优先级规划提供数据依据。

## 与其他发现动作的区别

| | SCN1-discover | SCN11-corpus-coverage-quantify |
|---|---|---|
| 发现轴 | 红链频率（已有链接但无页面）| **潜在实体**（语料中可提取的全量概念）|
| 盲区 | 未被任何页面链接的概念 | 低频但重要的"零入链"概念 |
| 适用 | 常规补缺 | 定期审计、战略规划 |
| 输出 | 队列条目 | 覆盖率报告 + 遗漏类目分析 |

**核心价值**：SCN1 只能发现"已被引用但无页面"的条目；SCN11 可以发现"从未被引用（连链接都没有）但语料中有大量描述"的遗漏。

## 数据源

统一使用 `data/pn-source.json` 作为全量语料文本：

```python
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_data_dir

WIKI_ROOT = get_wiki_root()
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)
# 拼接为全量文本（供频率统计使用）
full_text = '\n'.join(pn_source.values())
```

## 覆盖率的两个维度

### 维度 A：实体覆盖率（有页面的实体占比）

```python
all_candidates = extract_entities_from_corpus(full_text)
with_pages = [e for e in all_candidates if e in pages_json['pages']]
coverage = len(with_pages) / len(all_candidates)
print(f"实体覆盖率: {coverage:.1%} ({len(with_pages)}/{len(all_candidates)})")
```

### 维度 B：段落覆盖率（有引注的 PN 占比）

```python
# 统计每章有多少 PN 被 wiki 页面引用
from collections import defaultdict
import re

# 从 wiki pages 中提取所有已引用的 PN
pages_dir = get_pages(WIKI_ROOT)
cited_pns: set[str] = set()
for md in pages_dir.rglob('*.md'):
    for m in re.finditer(r'（(\d{3,4}-\d{3,4})）', md.read_text(encoding='utf-8')):
        cited_pns.add(m.group(1))

# 按章统计
chapter_stats: dict[str, dict] = defaultdict(lambda: {'total': 0, 'cited': 0})
for pn in pn_source:
    ch = pn.split('-')[0]
    chapter_stats[ch]['total'] += 1
    if pn in cited_pns:
        chapter_stats[ch]['cited'] += 1

for ch in sorted(chapter_stats):
    s = chapter_stats[ch]
    print(f"章节 {ch}: {s['cited']}/{s['total']} 段落被引用 ({s['cited']/s['total']:.0%})")
```

## 执行步骤

### 步骤一：提取全量候选实体

**方法 A：基于 AI 提取（精度高）**
```bash
# extract_candidates.py 直接读 pn-source.json，无需指定语料目录
python3 wiki/scripts/extract_candidates.py --output candidates.json
```

**方法 B：基于频率词表（快速）**
```python
import re, json
from collections import Counter

# full_text 已由上方代码从 pn-source.json 拼接
words = re.findall(r'[一-鿿]{2,6}', full_text)
freq = Counter(words)
candidates = [(w, c) for w, c in freq.most_common(2000) if c >= 3]
json.dump(candidates, open('candidates.json', 'w'), ensure_ascii=False)
```

**方法 C：基于 entity_index（已有标注时）**
```python
import json
idx = json.load(open('kg/entities/data/entity_index.json'))
all_entities = set()
for type_data in idx.values():
    all_entities.update(type_data.keys())
print(f'全量候选实体: {len(all_entities)}')
```

### 步骤二：计算覆盖缺口

```python
import json

pages = json.load(open('docs/wiki/pages.json'))['pages']
candidates = json.load(open('candidates.json'))

covered = []
missing_high_freq = []  # 高频但无页面
missing_low_freq = []   # 低频无页面

for entity, count in candidates:
    if entity in pages or any(entity in aliases
                               for p in pages.values()
                               for aliases in [p.get('aliases', [])]):
        covered.append((entity, count))
    elif count >= 10:
        missing_high_freq.append((entity, count))
    else:
        missing_low_freq.append((entity, count))

print(f"已覆盖: {len(covered)} ({len(covered)/len(candidates):.1%})")
print(f"高频遗漏 (≥10次): {len(missing_high_freq)}")
print(f"低频遗漏 (<10次): {len(missing_low_freq)}")

missing_high_freq.sort(key=lambda x: -x[1])
for entity, count in missing_high_freq[:50]:
    print(f"  {entity}: {count}次 → 无页面")
```

### 步骤三：按类别分析覆盖分布

```python
type_coverage = {}
for entity, count in candidates:
    if entity in pages:
        t = pages[entity].get('type', 'unknown')
        type_coverage.setdefault(t, {'covered': 0, 'total': 0})
        type_coverage[t]['covered'] += 1
    type_coverage.setdefault('all', {'covered': 0, 'total': 0})
    type_coverage['all']['total'] += 1

# 示例输出：
# person:  72% (180/250)  ← 人物覆盖尚可
# concept: 45% (90/200)   ← 概念覆盖偏低
# event:   23% (23/100)   ← 事件严重不足
```

### 步骤四：生成覆盖率报告

```markdown
# Wiki 语料覆盖率报告 — YYYY-MM-DD

## 总体覆盖
- 全量候选实体: 1,234
- 有 wiki 页面: 678 (54.9%)
- 高频遗漏 (≥10次): 89 个
- 建议优先建页: [前20名列表]

## 按类别分布
| 类别 | 有页面 | 候选 | 覆盖率 |
|------|--------|------|--------|
| 人物 | 180 | 250 | 72% |
| 概念 | 90 | 200 | 45% |
| 事件 | 23 | 100 | 23% |

## 遗漏热点（高频无页面）
1. XXX (45次) → 建议 P1 建页
2. YYY (38次) → 建议 P1 建页
...
```

### 步骤五：入队高优先级遗漏

```bash
python3 wiki/scripts/butler/add_to_queue.py --source coverage_report.json --min-freq 10
```

## 与 HKP17-coverage-scan 的区别

| | HKP17-coverage-scan | SCN11-corpus-coverage-quantify |
|---|---|---|
| 扫描对象 | wiki 页面质量分布 | 语料 vs wiki 页面的覆盖缺口 |
| 输出 | 质量分布统计 | 覆盖率报告 + 遗漏列表 |
| 触发 | 定期内务（每37轮）| 战略规划、季度审计 |

## WU 说明

30 WU（含候选提取 10 WU + 缺口分析 10 WU + 报告生成 + 入队 10 WU）。首次执行约 50 WU（需调试提取脚本）。
