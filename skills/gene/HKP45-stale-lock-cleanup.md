---
id: HKP45-stale-lock-cleanup
group: HKP
wu: 20
diff_limit: 基础设施层，不直接修改页面内容
sources: [shiji-kb]
scope: general
applicable: false
origin: three-body 多实例Butler运行中出现孤立轮号（实例崩溃后锁文件残留），导致页面被永久"占用"，需定期清理；2026-04 实践
tags: []
born: 2026-05-17
---

# HKP45 stale-lock-cleanup — 孤立锁清理与补录

**定义**：定期扫描多实例 Butler 锁目录，识别并清理超时（默认 10 分钟）的孤立轮次锁文件，防止因实例崩溃导致页面被永久锁定，并补录孤立轮号的元数据。

## 为什么需要此动作

多实例 Butler 场景中，实例可能因以下原因中途终止：
- Claude API 超时或断连
- 系统 OOM 杀死进程
- 用户手动中断

此时轮次锁文件 `round_N.lock` 残留，导致：
- 该轮次声明的页面永久无法被其他实例写入
- `round_counter.txt` 出现跳跃（轮号N被"占用"但无实际action）
- Butler 日志出现 `conflict: page_X` 而 page_X 实际未被处理

## 孤立锁判断标准

```python
LOCK_TIMEOUT_SECONDS = 600  # 10分钟

def is_stale_lock(lock_file: pathlib.Path) -> bool:
    """判断锁文件是否过期（应由HKP45清理）"""
    try:
        data = json.loads(lock_file.read_text())
        return time.time() - data['ts'] > LOCK_TIMEOUT_SECONDS
    except (json.JSONDecodeError, KeyError):
        return True  # 损坏的锁文件也视为孤立锁
```

## 清理流程

```python
import fcntl, json, time, pathlib, logging

def cleanup_stale_locks(locks_dir: str = 'wiki/logs/butler'):
    """
    清理孤立锁，返回清理报告。
    应在每个Butler实例启动时调用一次，并每 5 分钟周期调用。
    """
    locks_dir = pathlib.Path(locks_dir)
    report = {'cleaned': [], 'orphan_rounds': [], 'errors': []}
    
    for lock_file in locks_dir.glob('round_*.lock'):
        round_num = int(lock_file.stem.split('_')[1])
        
        if is_stale_lock(lock_file):
            try:
                data = json.loads(lock_file.read_text())
                # 记录孤立轮号元数据（用于补录）
                orphan_meta = {
                    'round': round_num,
                    'instance': data.get('instance', 'unknown'),
                    'pages': data.get('pages', []),
                    'ts': data.get('ts'),
                    'cleanup_ts': time.time(),
                    'status': 'stale_cleaned'
                }
                # 写入孤立轮号日志
                orphan_log = locks_dir / 'orphan_rounds.jsonl'
                with open(orphan_log, 'a') as f:
                    f.write(json.dumps(orphan_meta, ensure_ascii=False) + '\n')
                
                lock_file.unlink()
                report['cleaned'].append(round_num)
                report['orphan_rounds'].append(orphan_meta)
                logging.info(f'[HKP45] 清理孤立锁 round_{round_num}，原实例: {data.get("instance")}')
                
            except Exception as e:
                report['errors'].append({'round': round_num, 'error': str(e)})
    
    return report
```

## 轮号跳跃补录

```python
def backfill_orphan_rounds(orphan_log: str = 'wiki/logs/butler/orphan_rounds.jsonl'):
    """
    读取孤立轮号日志，在 butler daily log 中补录跳跃轮次记录。
    避免审计时对跳跃轮号产生误报。
    """
    orphan_log = pathlib.Path(orphan_log)
    if not orphan_log.exists():
        return
    
    with open(orphan_log) as f:
        for line in f:
            meta = json.loads(line)
            if meta.get('backfilled'):
                continue
            # 在 butler log 中补入一条 status=orphan 记录
            daily_log = pathlib.Path(f'wiki/logs/butler/butler_{today()}.jsonl')
            entry = {
                'round': meta['round'],
                'instance': meta['instance'],
                'pages': meta['pages'],
                'status': 'orphan',
                'cleanup_ts': meta['cleanup_ts'],
                'note': 'stale lock auto-cleaned by HKP45'
            }
            with open(daily_log, 'a') as f2:
                f2.write(json.dumps(entry, ensure_ascii=False) + '\n')
            meta['backfilled'] = True
```

## 调用时机

| 时机 | 说明 |
|------|------|
| Butler 实例启动时 | 清理上次运行的残留锁 |
| 每 5 分钟周期调用 | 清理本次运行中崩溃的其他实例锁 |
| 手动调用 | 紧急解锁特定页面时 |

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 误删正常锁 | 超时阈值设置过短，正常运行的实例被清理 | 默认 600s，可按需调整 |
| 竞争清理 | 两个实例同时清理同一孤立锁 | unlink 是原子操作，不会损坏数据 |
| 孤立页面未处理 | 清理锁后，孤立轮次中的页面可能永远未处理 | 通过 orphan_rounds.jsonl 补录，HKP49 可检测 |

## WU 说明

20 WU（含孤立锁检测 5 WU + 清理与补录 10 WU + 轮号跳跃记录 5 WU）。
