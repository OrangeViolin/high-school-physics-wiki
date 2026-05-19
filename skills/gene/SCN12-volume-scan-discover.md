---
id: SCN12-volume-scan-discover
group: SCN
wu: 50
diff_limit: 每轮≤5卷扫描
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 以语料卷号为驱动，逐卷系统性地提取未建词条的人名/事件/地名，批量入队；解决 discover 工具频率阈值导致的中低频实体漏失；2026-05 实践
tags: [discover, scan]
---

# SCN12 volume-scan-discover — 逐卷系统扫描补全词条

**定义**：以语料卷目为驱动，从高卷号（或任意卷号）开始逐卷扫描，在每卷内提取候选人名/事件/地名，批量检查是否已有词条，将缺失者按 PN 命中数排序后入队，系统性实现全语料覆盖扫描。

## 与其他发现动作的区别

| 动作 | 驱动方式 | 覆盖策略 |
|------|---------|---------|
| SCN1-discover | 全库频率排行，取 top-N | 频率驱动，中低频实体被遗漏 |
| SCN2-chapter-scan | 精读单章内容 | 深度但慢，依赖 LLM 理解 |
| SCN10-category-exhaustive | 分类维度穷举 | 类别驱动，需预定义分类 |
| **SCN12-volume-scan** | 按卷号顺序逐卷扫描 | 结构驱动，系统性覆盖全语料 |

## 扫描流程

```python
import pathlib, json, re

def scan_volume(vol_num: int, pages_json: dict, corpus_dir: str) -> list:
    """
    扫描指定卷号，返回缺失词条候选列表
    vol_num: 卷号（1-294）
    """
    # 读取卷原文页
    vol_page = pathlib.Path(f'docs/wiki/pages/第{vol_num:03d}卷.md')
    if not vol_page.exists():
        return []
    
    content = vol_page.read_text()
    
    # 提取候选实体（从 wikilink 和未链接人名）
    # 方法1：从卷页中的现有 wikilink 找到已链接实体
    linked = set(re.findall(r'\[\[([^\]|]+)', content))
    
    # 方法2：预先准备候选人名列表（从人名辞典/已有词条aliases反推）
    candidate_names = load_candidate_names_for_volume(vol_num)
    
    # 检查哪些候选名尚未建页
    missing = []
    for name in candidate_names:
        if name not in pages_json and f'{name}.md' not in linked:
            # 统计在此卷的 PN 命中数
            hits = count_corpus_hits(name, vol_num)
            if hits >= 2:  # 最低命中门槛
                missing.append({'name': name, 'vol': vol_num, 'hits': hits})
    
    return sorted(missing, key=lambda x: x['hits'], reverse=True)

def batch_scan(start_vol: int, end_vol: int, direction: str = 'desc') -> list:
    """逆序扫描（从高卷号开始），每次扫描 5 卷"""
    vols = range(start_vol, end_vol - 1, -1) if direction == 'desc' else range(start_vol, end_vol + 1)
    results = []
    for vol in list(vols)[:5]:  # 每轮最多5卷
        results.extend(scan_volume(vol, load_pages(), CORPUS_DIR))
    return results
```

## 入队格式

```markdown
<!-- queue.md 入队格式 -->
- [ ] P2 person [[李晟]] 中唐名将，收复长安，（192-XXX）（来源：第192卷扫描）
- [ ] P2 event [[泾原兵变]] 唐德宗时兵变，（226-XXX）（来源：第226卷扫描）
- [ ] P2 place [[奉天]] 德宗幸奉天，（226-XXX）（来源：第226卷扫描）
```

## 扫描进度追踪

```python
# 在 butler state 中记录已扫描卷
SCAN_STATE_FILE = 'wiki/logs/butler/volume_scan_state.json'

def update_scan_state(scanned_vols: list):
    state = load_scan_state()
    state['scanned'] = list(set(state.get('scanned', []) + scanned_vols))
    state['last_scan'] = time.time()
    save_scan_state(state)

def get_next_unscan_vols(batch_size: int = 5) -> list:
    """返回下一批未扫描的卷号"""
    scanned = set(load_scan_state().get('scanned', []))
    all_vols = set(range(1, 295))
    unscanned = sorted(all_vols - scanned, reverse=True)  # 逆序
    return unscanned[:batch_size]
```

## 适用场景

- 语料结构化（有卷/章节/册）的任何 wiki 项目
- ai-history 适用：按章节号扫描，系统性发现各章遗漏实体

## WU 说明

50 WU / 轮（5卷 × 10 WU/卷，含候选提取+命中验证+入队格式化）。
