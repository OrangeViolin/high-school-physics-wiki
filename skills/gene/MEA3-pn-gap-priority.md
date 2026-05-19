---
id: MEA3-pn-gap-priority
group: MEA
wu: 20
diff_limit: 每次输出一份 pn_gap_priority.csv
sources: [three-body]
scope: general
applicable: true
status: draft
priority: R-P2
origin: three-body wiki/scripts/analyze_gaps.py — 未引用 PN 智能分配；2026-05 提炼
tags: [discover, pn, coverage]
born: 2026-05-17
---

# MEA3 pn-gap-priority — PN 缺口优先级分析

**定义**：以 [[MEA2-pn-coverage-mapping]] 生成的 `pn_uncovered.csv` 为输入，对每个未被任何页面引用的原文段落，用关键词匹配将其分配到最可能属于的已有页面，按匹配分排序输出 `pn_gap_priority.csv`。为 butler 提供"哪个页面还缺哪些引文"的定向指导，避免盲目扫描。

与 MEA2 的分工：MEA2 建立原始 PN→页面映射，判断哪些 PN 已覆盖；MEA3 对未覆盖部分进一步分析，判断每个缺口**应该**归属哪个已有页面（或需新建页面）。

## 前置条件

- `docs/wiki/data/pn_uncovered.csv` 已存在（运行 [[MEA2-pn-coverage-mapping]] 后生成）
- `docs/wiki/pages.json` 注册表已构建

## 脚本

```bash
# 三体 wiki 使用专属脚本
python3 wiki/scripts/analyze_gaps.py
```

通用实现参见下方"算法核心"节，可在任意 wiki 中移植。

## 算法核心

```python
def extract_keywords(text: str, max_words: int = 20) -> Counter:
    """简单中文分词：提取有意义的关键词（≥2字，去停用词）"""
    text = re.sub(r'[^一-鿿\w]', ' ', text)
    stopwords = set('的了是在有和不也这就那一个我对与中被可要把为出而')
    words = [w for w in text.split() if len(w) >= 2 and w not in stopwords]
    return Counter(words)

def build_page_fingerprints(page_info: dict) -> dict:
    """
    为每个非章节页构建关键词指纹。
    指纹 = label + description + tags + aliases 的词频向量。
    """
    fps = {}
    for pid, info in page_info.items():
        if info['type'] in ('chapter', 'redirect', 'deleted'):
            continue
        pool = (info['label'] + ' ' + info['description'] + ' '
                + ' '.join(info['tags']) + ' ' + ' '.join(info['aliases']))
        fps[pid] = extract_keywords(pool)
    return fps

def best_page_for_text(text: str, page_fps: dict,
                        threshold: float = 0.05) -> tuple[str | None, float]:
    """
    对一段原文，用关键词重叠得分找到最匹配的页面。
    得分 = Σ(text_freq[w] × page_freq[w]) / Σ text_freq
    低于 threshold 时返回 (None, 0)，表示建议新建页面。
    """
    text_kw = extract_keywords(text)
    best_pid, best_score = None, 0
    for pid, fp_kw in page_fps.items():
        overlap = set(text_kw) & set(fp_kw)
        if not overlap:
            continue
        score = sum(text_kw[w] * fp_kw[w] for w in overlap) / max(sum(text_kw.values()), 1)
        if score > best_score:
            best_score, best_pid = score, pid
    return (best_pid, best_score) if best_score > threshold else (None, 0)
```

## 输出

| 文件 | 内容 |
|------|------|
| `docs/wiki/data/pn_gap_priority.csv` | 每行一个未引用 PN，按 match_score 降序排列 |

CSV 列：`pn, book, chapter_page, text_preview, best_page, match_score, suggestion`

`suggestion` 取值：
- `add_to_existing` — 高置信度，应将该段落引用补充到 `best_page`
- `consider_new_page` — 低置信度或无匹配，建议创建新页面

## 置信度分层

| 区间 | 建议动作 |
|------|----------|
| score > 0.10 | 高置信 → 直接入 butler enrich 队列，指定目标页面 |
| 0.05–0.10 | 中置信 → 人工确认后入队 |
| < 0.05 | 低置信 → 标记 `consider_new_page`，走 SCN1-discover 流程 |

## 与 butler 的衔接

运行后，butler 可从 `pn_gap_priority.csv` 读取高置信缺口，直接生成 enrich 任务：

```bash
# 查看高置信缺口（score > 0.10）并统计
python3 -c "
import csv
rows = list(csv.DictReader(open('docs/wiki/data/pn_gap_priority.csv', encoding='utf-8-sig')))
high = [r for r in rows if float(r['match_score']) > 0.1]
print(f'高置信缺口: {len(high)} 个')
# 按 best_page 聚合
from collections import Counter
page_gaps = Counter(r['best_page'] for r in high)
for page, cnt in page_gaps.most_common(10):
    print(f'  {page}: 缺失 {cnt} 个 PN')
"
```

## 完成条件

- [ ] `docs/wiki/data/pn_gap_priority.csv` 已生成
- [ ] 高置信缺口（score > 0.10）已打印统计摘要
- [ ] 高置信缺口已批量入 butler 内容队列（可选）

## WU 说明

20 WU（页面指纹构建 5 WU + 关键词匹配 10 WU + CSV 写出 3 WU + 摘要统计 2 WU）。
