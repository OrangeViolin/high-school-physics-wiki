---
id: MEA4-knowledge-k-metric
group: MEA
wu: 5
diff_limit: 每次计算当前快照
sources: [ai-history, general]
applicable: true
origin: ai-history wiki K值（知识量）= 总词条数×平均质量得分×词条深度系数，用于跨版本比较wiki成熟度；2026-05 实践
scope: general
tags: [discover, scan, quality]
born: 2026-05-12---

# MEA4 knowledge-k-metric — Wiki 知识量 K 值快照计算

**定义**：计算 Wiki 当前时刻的知识量综合指标 K 值，基于词条数量、质量分布、内容深度的加权积，用于不同时期横向比较。

## K 值公式

```
K = N × Q̄ × D

其中：
N  = 有实质内容的词条总数（排除 stub 和 redirect）
Q̄  = 平均质量得分（基于 status 字段加权）
D  = 词条深度系数（基于内容长度分布）
```

## 计算实现

```python
def calculate_k_metric(pages_json: dict, pages_dir: str) -> dict:
    """
    计算 K 值及分项指标
    """
    STATUS_WEIGHTS = {
        'stub': 0.1,
        'basic': 0.3,
        'standard': 0.6,
        'good': 0.8,
        'featured': 1.0,
        None: 0.2,  # 未标注 status
    }
    
    counts = {'total': 0, 'effective': 0}
    quality_scores = []
    depth_scores = []
    
    for slug, info in pages_json.items():
        # 排除 redirect 和类型页
        if info.get('redirect') or info.get('type') in ('year', 'chapter'):
            continue
        
        counts['total'] += 1
        
        status = info.get('status')
        q_score = STATUS_WEIGHTS.get(status, 0.2)
        
        # 排除纯 stub
        if q_score <= 0.1:
            continue
        
        counts['effective'] += 1
        quality_scores.append(q_score)
        
        # 计算词条深度得分（基于正文字数）
        content_path = pathlib.Path(f'{pages_dir}/{slug}.md')
        if content_path.exists():
            content = content_path.read_text()
            word_count = len(content) - len(re.findall(r'---.*?---', content, re.DOTALL)[0]) if content.startswith('---') else len(content)
            # 深度得分：500字→0.3，1500字→0.6，3000字→1.0
            d_score = min(word_count / 3000, 1.0)
            depth_scores.append(d_score)
    
    N = counts['effective']
    Q_bar = sum(quality_scores) / len(quality_scores) if quality_scores else 0
    D = sum(depth_scores) / len(depth_scores) if depth_scores else 0
    K = N * Q_bar * D
    
    return {
        'K': round(K, 1),
        'N': N,
        'Q_bar': round(Q_bar, 3),
        'D': round(D, 3),
        'total_pages': counts['total'],
        'stub_count': counts['total'] - N,
        'status_distribution': Counter(
            pages_json[s].get('status', 'unset') 
            for s in pages_json 
            if not pages_json[s].get('redirect')
        )
    }
```

## K 值历史追踪

```python
def save_k_snapshot(k_data: dict, snapshots_file: str = 'docs/k-metric-history.json'):
    """追加 K 值快照到历史文件"""
    snapshots = []
    p = pathlib.Path(snapshots_file)
    if p.exists():
        snapshots = json.loads(p.read_text())
    
    snapshots.append({
        'date': datetime.date.today().isoformat(),
        **k_data
    })
    
    p.write_text(json.dumps(snapshots, ensure_ascii=False, indent=2))
```

## 典型 K 值参考

| 时间 | N | Q̄ | D | K |
|------|---|---|---|---|
| 2025-09 | 280 | 0.21 | 0.35 | 20.6 |
| 2026-03 | 520 | 0.34 | 0.48 | 84.9 |
| 2026-05 | 620 | 0.41 | 0.52 | 132.2 |

## WU 说明

5 WU（全库扫描 2 WU + K 值计算 2 WU + 快照保存 1 WU）。
