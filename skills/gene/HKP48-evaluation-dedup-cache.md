---
id: HKP48-evaluation-dedup-cache
group: HKP
wu: 30
diff_limit: 基础设施层，不直接修改页面内容
sources: [shiji-kb]
scope: general
applicable: false
origin: three-body 多实例Butler中评估同一页面时产生重复 API 调用（5个实例各自对同一页面调用评估），通过共享缓存避免浪费；2026-04 实践
tags: []
born: 2026-05-12
---

# HKP48 evaluation-dedup-cache — 评估结果去重缓存

**定义**：在多实例 Butler 环境中，为页面质量评估（W5反思、PRE3扫描等）建立跨实例共享缓存，避免多个实例对同一页面版本重复调用 LLM 评估，降低 API 成本并保证评估一致性。

## 为什么需要此动作

多实例场景下，5个 Butler 实例可能独立决定对同一热门页面（如"刘慈欣""地球三体组织"）执行评估。每次评估消耗：
- 1次 LLM API 调用（约 2000 token）
- 5-10 秒延迟
- 一个轮次（导致轮号递增）

如果5个实例全部评估同一页面，则有 4 次完全浪费。

## 缓存设计

```python
# 缓存键：slug + 内容哈希（版本指纹）
# 缓存值：评估结果 JSON
# 存储：共享文件（评估 JSONL）+ 内存（实例本地）

import hashlib, json, pathlib, time

EVAL_CACHE_FILE = pathlib.Path('wiki/logs/butler/eval_cache.jsonl')
EVAL_CACHE_TTL  = 86400  # 24小时内同版本页面评估结果复用

def make_cache_key(slug: str, content: str) -> str:
    """页面内容哈希作为版本指纹"""
    return f"{slug}:{hashlib.sha256(content.encode()).hexdigest()[:12]}"

def get_cached_eval(slug: str, content: str) -> dict | None:
    """查询评估缓存"""
    key = make_cache_key(slug, content)
    if not EVAL_CACHE_FILE.exists():
        return None
    
    with open(EVAL_CACHE_FILE) as f:
        for line in f:
            entry = json.loads(line)
            if entry['key'] == key:
                # 检查 TTL
                if time.time() - entry['ts'] < EVAL_CACHE_TTL:
                    return entry['result']
    return None

def put_cached_eval(slug: str, content: str, result: dict):
    """写入评估缓存"""
    key = make_cache_key(slug, content)
    entry = {
        'key': key,
        'slug': slug,
        'ts': time.time(),
        'result': result
    }
    with open(EVAL_CACHE_FILE, 'a') as f:
        f.write(json.dumps(entry, ensure_ascii=False) + '\n')
```

## 与页面级锁的协同

```
评估流程（集成 HKP44 页面锁）：

1. 实例A 准备评估页面 P
2. assert_page_free(P) → True（页面未被处理）
3. get_cached_eval(P) → 有缓存！
   → 直接使用缓存结果，跳过 LLM 调用
   → 不声明页面锁（无需写入）
   → 不消耗轮号
4. 实例B 同时到达步骤3 → 同样命中缓存

对比无缓存时：
实例A 声明锁 → LLM评估 → 写结果
实例B 冲突跳过 → 换下一页（5个实例串行化）
```

## 缓存失效触发条件

| 条件 | 处理 |
|------|------|
| 页面内容哈希变化 | 缓存 miss，重新评估 |
| 超过 24 小时 TTL | 缓存 miss，重新评估 |
| 手动清除 `eval_cache.jsonl` | 全量重新评估 |
| 评估模型版本变更 | 建议清空缓存（加版本字段区分）|

## 缓存维护

```python
def prune_eval_cache(max_age: int = 86400 * 7):
    """清理超过7天的缓存条目"""
    if not EVAL_CACHE_FILE.exists():
        return
    
    fresh_entries = []
    with open(EVAL_CACHE_FILE) as f:
        for line in f:
            entry = json.loads(line)
            if time.time() - entry['ts'] < max_age:
                fresh_entries.append(line)
    
    with open(EVAL_CACHE_FILE, 'w') as f:
        f.writelines(fresh_entries)
```

## 已知陷阱

| 陷阱 | 说明 | 解决 |
|------|------|------|
| 缓存文件并发写入 | 多实例同时 append 可能交叉 | 使用 fcntl.LOCK_EX 保护写入 |
| 内容相同但语义不同 | 哈希碰撞（极罕见）| SHA256 碰撞概率可忽略 |
| TTL 过长导致评估结果过时 | 24h 内修复的页面用旧评估 | 修改后手动删除对应缓存条目 |

## WU 说明

30 WU（含缓存设计 10 WU + 实现读写接口 10 WU + 与锁机制集成 5 WU + 维护脚本 5 WU）。
