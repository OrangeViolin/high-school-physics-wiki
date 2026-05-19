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
---

# SCN11 corpus-coverage-quantify — 语料覆盖率量化

**定义**：从源语料（书籍/文本）出发，统计**有多少比例的可识别实体/概念已有 wiki 页面**，发现系统性遗漏区域，量化 wiki 的知识覆盖深度，为优先级规划提供数据依据。

## 与其他发现动作的区别

| | SCN1-discover | SCN11-corpus-coverage-quantify |
|---|---|---|
| 发现轴 | 红链频率（已有链接但无页面）| **潜在实体**（语料中可提取的全量概念）|
| 盲区 | 未被任何页面链接的概念 | 低频但重要的"零入链"概念 |
| 适用 | 常规补缺 | 定期审计、战略规划 |
| 输出 | 队列条目 | 覆盖率报告 + 遗漏类目分析 |

**核心价值**：SCN1 只能发现"已被引用但无页面"的条目；SCN11 可以发现"从未被引用（连链接都没有）但语料中有大量描述"的遗漏。

## 覆盖率的两个维度

### 维度 A：实体覆盖率（有页面的实体占比）

```python
# 从语料/书籍中提取全量候选实体
all_candidates = extract_entities_from_corpus(corpus_text)
# 统计有 wiki 页面的比例
with_pages = [e for e in all_candidates if e in pages_json['pages']]
coverage = len(with_pages) / len(all_candidates)
print(f"实体覆盖率: {coverage:.1%} ({len(with_pages)}/{len(all_candidates)})")
```

### 维度 B：章节/段落覆盖率（有引注的内容占比）

```python
# 统计每章/每节有多少段落被 wiki 页面引用
for chapter in chapters:
    total_pns = count_paragraphs(chapter)
    cited_pns = count_cited_paragraphs(chapter, backlinks)
    print(f"章节 {chapter}: {cited_pns}/{total_pns} 段落被引用")
```

## 执行步骤

### 步骤一：提取全量候选实体

**方法 A：基于 AI 提取（精度高）**
```bash
# 对书籍章节逐章提取可识别实体
python3 wiki/scripts/extract_candidates.py --source corpus/chapters/ --output candidates.json
```

**方法 B：基于频率词表（快速）**
```bash
# 提取高频词（≥3次出现），过滤停用词
python3 -c "
import re, json
from collections import Counter
text = open('corpus/full_text.txt').read()
words = re.findall(r'[一-鿿]{2,6}', text)
freq = Counter(words)
candidates = [(w, c) for w, c in freq.most_common(2000) if c >= 3]
json.dump(candidates, open('candidates.json', 'w'), ensure_ascii=False)
"
```

**方法 C：基于 entity_index（已有标注时）**
```bash
python3 -c "
import json
idx = json.load(open('kg/entities/data/entity_index.json'))
all_entities = set()
for type_data in idx.values():
    all_entities.update(type_data.keys())
print(f'全量候选实体: {len(all_entities)}')
"
```

### 步骤二：计算覆盖缺口

```python
import json

pages = json.load(open('docs/wiki/pages.json'))['pages']
candidates = json.load(open('candidates.json'))

# 分类分析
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

# 输出遗漏报告
missing_high_freq.sort(key=lambda x: -x[1])
for entity, count in missing_high_freq[:50]:
    print(f"  {entity}: {count}次 → 无页面")
```

### 步骤三：按类别分析覆盖分布

```python
# 按页面类型分析覆盖率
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
# 将覆盖率报告中的高频遗漏实体入队
# （每次 SCN11 后，高频遗漏自动触发 SCN6 质量门过滤）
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
