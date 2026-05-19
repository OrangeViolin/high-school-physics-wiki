---
id: HKP44-multi-instance-lock
group: HKP
wu: 50
diff_limit: 基础设施层，不直接修改页面内容
sources: [shiji-kb]
scope: general
applicable: false
origin: three-body 多实例Butler设计（监听员/破壁人/执剑人/广播员/幸存者五实例并发），fcntl轮号锁+页面级冲突检测，2026-04 实践
tags: []
born: 2026-05-17
---

# HKP44 multi-instance-lock — 多实例页面级锁管理

**定义**：在多个 Butler 实例并发运行时，通过"轮次级全局锁 + 页面级冲突检测"的二维锁机制，保证每个页面在任意时刻只被一个实例写入，同时允许不同页面被不同实例并发处理。

## 为什么需要此动作

单实例 wiki 假设不成立时（如5个并发 butler），常见的问题：
- **全局互斥锁**：串行化所有操作，并发优势全失
- **无锁方案**：两个实例同时写同一页面，内容互相覆盖
- **轮号跳跃**：多实例竞争递增时出现孤立轮号（490被占用但无action）

## 二维锁机制

```
维度1：轮次锁（全局原子计数器）
  - 文件：round_counter.txt（fcntl.LOCK_EX 排他锁）
  - 每个实例独占一个轮号（原子递增）
  - 锁文件：round_<N>.lock（包含实例名 + 时间戳）

维度2：页面锁（轮次内的资源声明）
  - 在 claim_round.py 中声明本轮将修改的页面列表
  - assert_page_free(slug, my_round) 检查目标页面未被其他轮次占用
  - 冲突时立即跳过（不等待），从候选池取下一个页面
```

## 核心脚本

### claim_round.py

```python
import fcntl, json, time, pathlib

def claim_round(instance_name: str, pages: list[str]) -> int:
    """原子性地申请轮号并声明将修改的页面"""
    counter_file = pathlib.Path('wiki/logs/butler/round_counter.txt')
    
    with open(counter_file, 'r+') as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        current = int(f.read().strip() or '0')
        new_round = current + 1
        f.seek(0); f.write(str(new_round)); f.truncate()
        fcntl.flock(f, fcntl.LOCK_UN)
    
    # 创建轮次锁文件
    lock_path = pathlib.Path(f'wiki/logs/butler/round_{new_round}.lock')
    lock_path.write_text(json.dumps({
        'instance': instance_name,
        'pages': pages,
        'ts': time.time()
    }))
    return new_round

def assert_page_free(slug: str, my_round: int) -> bool:
    """检查目标页面未被其他活跃轮次占用"""
    locks_dir = pathlib.Path('wiki/logs/butler')
    for lock_file in locks_dir.glob('round_*.lock'):
        other_round = int(lock_file.stem.split('_')[1])
        if other_round == my_round:
            continue
        data = json.loads(lock_file.read_text())
        if slug in data.get('pages', []):
            return False  # 页面被其他实例占用
    return True
```

### release_round.py

```python
def release_round(round_num: int):
    """轮次完成后释放锁"""
    lock_path = pathlib.Path(f'wiki/logs/butler/round_{round_num}.lock')
    if lock_path.exists():
        lock_path.unlink()
```

## 冲突处理流程

```
候选页面列表: [A, B, C, D, E]
    ↓
assert_page_free(A) → True  → 处理A ✅
assert_page_free(B) → False → 跳过B，从缓冲池补C' ⚠️
assert_page_free(C) → True  → 处理C ✅
...
记录: {"conflict": "B", "fallback": "C'"}
```

## 超时保护

```python
LOCK_TIMEOUT_SECONDS = 600  # 10分钟

def is_stale_lock(lock_file: pathlib.Path) -> bool:
    data = json.loads(lock_file.read_text())
    return time.time() - data['ts'] > LOCK_TIMEOUT_SECONDS
```

超时锁由 HKP45 负责清理。

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 轮号跳跃 | R490被占用但未完成，导致489→491 | HKP45清理孤立轮号 |
| 周期任务不持锁 | publish/W5反思不写页面，可跳过锁流程 | 用 --skip-lock-check |
| 死锁 | 两个实例各持对方需要的页面锁 | 超时自动释放，非阻塞claim |

## WU 说明

50 WU（含设计锁方案 20 WU + 实现 claim/release/assert 脚本 20 WU + 测试并发场景 10 WU）。
