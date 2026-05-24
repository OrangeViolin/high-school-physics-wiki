# GROW Phase 2 状态机设计规范

> **定位**：本文件是 `GROW.spec.md §Phase 2` 状态机的权威设计文档。
> Phase 2 的 `grow_state.json` 结构、枚举值、计数器语义、决策算法、状态转移规则均以本文为准。
> `GROW.spec.md` 引用本文，两者冲突时以本文为准。

---

## 1. 数据结构

### 1.1 grow_state.json 完整 schema

```json
{
  "schema_version": 1,
  "wiki": "<wiki-name>",

  "grow_phase": "<string>",
  "phase2_iteration": "<integer>",
  "phase2_closed": "<boolean>",

  "current_type": "<string | null>",
  "type_queue": ["<string>"],
  "closed_types": [
    {
      "type": "<string>",
      "closed_at_round": "<integer>",
      "final_count": "<integer>",
      "evv6_score": "<number | null>"
    }
  ],

  "counters": {
    "current_round": "<integer>",
    "type_round": "<integer>",
    "rounds_since_last_evv5": "<integer>",
    "rounds_since_last_discover": "<integer>",
    "discover_streak_low": "<integer>"
  },

  "thresholds": {
    "evv5_interval": "<integer>",
    "discover_queue_threshold": "<integer>",
    "discover_periodic_interval": "<integer>",
    "type_close_streak": "<integer>",
    "type_close_new_candidate_min": "<integer>"
  },

  "pending_new_types": [
    {
      "type": "<string>",
      "candidate_count": "<integer>",
      "corpus_check": "<string>"
    }
  ],
  "last_updated_round": "<integer>"
}
```

### 1.2 字段语义

| 字段 | 类型 | 语义 |
|------|------|------|
| `grow_phase` | string | 当前外层阶段，取值 `"2.1"` / `"2.2"` / … / `"3"` |
| `phase2_iteration` | int | Phase 2 子阶段序号（2.1 → 1，2.2 → 2，…） |
| `phase2_closed` | bool | Phase 2 全部关闭时置 `true`，用于进入 Phase 3 |
| `current_type` | string \| **null** | 正在扩张的类型；仅在 2.N-Z 处理期间为 `null` |
| `type_queue` | string[] | 待扩张类型列表（不含 `current_type`，不含 `closed_types`） |
| `closed_types` | object[] | 已关闭类型记录，含关闭轮次、最终页数、EVV6 均分 |
| `pending_new_types` | object[] | 2.N-Z-B 发现的新类型，非空时必须启动 Phase 2.N+1 |
| `counters.current_round` | int | 全局轮次，每轮 +1，永不重置 |
| `counters.type_round` | int | 当前类型内轮次，类型切换时重置为 0 |
| `counters.rounds_since_last_evv5` | int | 距上次 EVV5 的轮数，EVV5 执行后重置；**类型切换时也重置** |
| `counters.rounds_since_last_discover` | int | 距上次 SCN28 的轮数，SCN28 执行后重置 |
| `counters.discover_streak_low` | int | 连续 discover 低产轮次数（low = 新候选 < `type_close_new_candidate_min`）；类型切换时重置 |
| `thresholds.evv5_interval` | int | EVV5 触发间隔（默认 10） |
| `thresholds.discover_queue_threshold` | int | 队列低水位，低于此值触发 discover（默认 10） |
| `thresholds.discover_periodic_interval` | int | 定期 discover 间隔轮次（默认 10） |
| `thresholds.type_close_streak` | int | 触发类型关闭的连续低产轮次数（默认 3） |
| `thresholds.type_close_new_candidate_min` | int | discover 低产阈值（默认 3） |
| `last_updated_round` | int | 最后一次写入 state 的轮次（用于检测 state 是否与日志同步） |

### 1.3 butler.json 与 grow_state.json 的关系

两个文件使用**不同粒度**的 phase 表示，不互相赋值：

| 文件 | 字段 | 类型 | 含义 |
|------|------|------|------|
| `butler.json` | `grow_phase` | int | 大版本号：`2` = Phase 2.x，`3` = Phase 3 |
| `grow_state.json` | `grow_phase` | string | 完整子阶段：`"2.1"` / `"2.2"` / `"3"` |

同步规则：
- Phase 2.N → Phase 2.N+1：`butler.json.grow_phase` 保持 `2`，`grow_state.grow_phase` 更新为 `"2.N+1"`
- Phase 2 → Phase 3：`butler.json.grow_phase` 更新为 `3`，`grow_state.grow_phase` 更新为 `"3"`

---

## 2. Gene 枚举

每轮日志的 `gene` 字段必须是以下枚举值之一（大小写精确匹配）：

| gene 值 | 含义 | 触发场景 |
|---------|------|---------|
| `NEW1` | 新建词条 | 默认建页轮 |
| `RCH2` | 质量提升（enrich） | stub% 过高 |
| `SCN28` | 候选发现（discover） | 队列低水位 / 定期触发 |
| `EVV5` | schema 反思 | 定时触发 |
| `EVV5+SCN28` | EVV5 与 discover 合并 | 两者同轮执行时 |
| `CLOSE+SCN28` | 关闭当前类型 + discover | `discover_streak_low` 达阈值 |
| `BLK3` | wikilink 注入（`BLK3-wikilink-pass`） | 类型关闭后立即执行 |
| `EVV6` | 阶段关闭质量评审 | Phase 2.N-Z-0 |

> **gene 匹配规则**：state 更新代码中所有 gene 条件判断使用 `gene in ('EVV5', 'EVV5+SCN28')` 形式
>（即子串包含检测），不使用 `==` 精确匹配，以支持复合 gene。

---

## 3. 决策算法（pre-flight 第二步）

butler 每轮启动时按以下优先级表决定本轮任务，**第一个条件命中即执行，不继续检查后续条件**。

```
IF current_type IS NULL:
    → 进入 Phase 2.N-Z 处理流程，停止决策

IF rounds_since_last_evv5 >= evv5_interval:
    IF rounds_since_last_discover >= discover_periodic_interval:
        → gene = EVV5+SCN28      # 两者同时到期，合并执行
    ELSE:
        → gene = EVV5

ELIF discover_streak_low >= type_close_streak:
    → gene = CLOSE+SCN28         # 关闭当前类型 + discover

ELIF queue_size < discover_queue_threshold
     OR rounds_since_last_discover >= discover_periodic_interval:
    → gene = SCN28               # 队列低水位 或 定期刷新

ELIF queue(current_type) == 0:
    → gene = SCN28               # 当前类型候选耗尽，强制 discover（解决"僵尸轮"问题）

ELIF stub% >= 20%:
    → gene = RCH2                # 强制 enrich，暂停新建

ELIF stub% in [15%, 20%):
    → gene = NEW1+RCH2           # 标准轮（1 新建 + 1 enrich）

ELSE:
    → gene = NEW1                # 默认建页
```

**说明**：
- `queue_size`：`logs/butler/queue.md` 中有效候选行数（去除已处理条目）
- `queue(current_type)`：`logs/butler/queue.md` 中类型为 `current_type` 的有效候选行数
- `stub%`：`pages.json` 中 `quality == 'stub'` 词条数 / 词条类页面总数
- EVV5 检查的优先级高于 CLOSE，确保长期不做 EVV5 不会被 CLOSE 抢占

---

## 4. 计数器更新规则

**适用时机**：EXIT-GATE 全部通过后，写日志前，更新 state。

```python
import json

s = json.load(open('local/state/grow_state.json'))
gene = "{{本轮 gene}}"           # 必须是枚举值之一
new_candidates = None            # SCN28 / CLOSE+SCN28 / EVV5+SCN28 轮填实际数值，其余填 None

# --- 全局计数 ---
s['counters']['current_round'] += 1
s['counters']['type_round'] += 1
s['last_updated_round'] = s['counters']['current_round']

# --- EVV5 计数 ---
if 'EVV5' in gene:
    s['counters']['rounds_since_last_evv5'] = 0
else:
    s['counters']['rounds_since_last_evv5'] += 1

# --- discover 计数 ---
if 'SCN28' in gene or 'CLOSE' in gene:
    s['counters']['rounds_since_last_discover'] = 0
    if new_candidates is not None:
        if new_candidates < s['thresholds']['type_close_new_candidate_min']:
            s['counters']['discover_streak_low'] += 1
        else:
            s['counters']['discover_streak_low'] = 0

json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

> `'SCN28' in gene` 能同时命中 `SCN28`、`EVV5+SCN28`、`CLOSE+SCN28`，
> 无需为每种复合 gene 写单独分支。

---

## 5. 状态转移

### 5.1 类型切换（ACTIVE → CLOSED）

**触发条件**：`gene == CLOSE+SCN28`（决策表优先级 2 命中）

**执行顺序**（原子性：切换动作与 discover 必须在同一轮完成）：

```python
import json
s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))

closed_type = s['current_type']
final_count = sum(1 for v in d['pages'].values() if v.get('type') == closed_type)

# 1. 记录关闭信息
s['closed_types'].append({
    'type': closed_type,
    'closed_at_round': s['counters']['current_round'],
    'final_count': final_count,
    'evv6_score': None      # Phase 2.N-Z-0 EVV6 后回填
})

# 2. 从 type_queue 移除并切换
s['type_queue'] = [t for t in s['type_queue'] if t != closed_type]
s['current_type'] = s['type_queue'][0] if s['type_queue'] else None

# 3. 重置类型级计数器
s['counters']['type_round'] = 0
s['counters']['discover_streak_low'] = 0
s['counters']['rounds_since_last_evv5'] = 0    # 新类型从零开始计 EVV5 间隔

json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

**切换后立即执行 discover**（本轮 gene = `CLOSE+SCN28`），为新类型补充候选队列。

### 5.2 Phase 2.N → 2.N+1 / Phase 3（外层阶段切换）

**触发时机**：Phase 2.N-Z-B 总结完成，写入 `pending_new_types` 后。

```python
import json
s = json.load(open('local/state/grow_state.json'))

if s['pending_new_types']:
    # 有新类型 → 启动 Phase 2.N+1
    s['phase2_iteration'] += 1
    s['grow_phase'] = f"2.{s['phase2_iteration']}"
    s['type_queue'] = [t['type'] for t in s['pending_new_types']]
    s['current_type'] = s['type_queue'][0]
    s['pending_new_types'] = []
    s['counters']['type_round'] = 0
    s['counters']['discover_streak_low'] = 0
    s['counters']['rounds_since_last_evv5'] = 0
    # butler.json.grow_phase 保持 2，无需修改
else:
    # 无新类型 → 进入 Phase 3
    s['grow_phase'] = "3"
    s['phase2_closed'] = True
    s['current_type'] = None
    # butler.json.grow_phase 更新为 3（单独执行）

json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

---

## 6. 不变式（Invariants）

每次 pre-flight 读取 state 后必须断言以下不变式；任一失败输出 `ERROR`，阻塞本轮：

| # | 不变式 | 检查方式 |
|---|--------|---------|
| I1 | `type_queue ∩ closed_types` = ∅ | set intersection |
| I2 | `current_type` 不在 `closed_types` 中 | membership check |
| I3 | 所有 counter 值 ≥ 0 | min check |
| I4 | `grow_phase` 符合格式 `"2.N"` 或 `"3"` | regex |
| I5 | `phase2_closed == True` 当且仅当 `grow_phase == "3"` | equality |

---

## 7. Reconciliation 规则

**触发时机**：每轮 pre-flight 第一步读取 state 之后。

**Ground truth**：`pages.json`（state 是缓存，pages.json 是来源）。

```python
import json
from collections import Counter

s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list', 'skill')}

actual_types = set(v['type'] for v in entries.values())
known_types = (
    set(s['type_queue'])
    | {s['current_type']} if s['current_type'] else set()
    | {e['type'] for e in s['closed_types']}
)

# 双向检查
untracked = actual_types - known_types
missing   = known_types - actual_types

if untracked:
    print(f"WARN: pages.json 中存在 state 未跟踪的类型: {untracked}")
    # 处置：将 untracked 类型加入 type_queue 末尾（如合理）或记录待人工确认
if missing:
    print(f"WARN: state 中存在 pages.json 无对应页面的类型: {missing}")
    # 处置：若 missing 类型在 closed_types 中且 final_count > 0 则忽略（已归档）

# 验证 current_type 页数
if s['current_type']:
    actual_count = Counter(v['type'] for v in entries.values()).get(s['current_type'], 0)
    for entry in s['closed_types']:
        if entry['type'] == s['current_type']:
            if entry['final_count'] != actual_count:
                print(f"WARN: state reconciled — {s['current_type']} "
                      f"final_count {entry['final_count']} → {actual_count}")
                entry['final_count'] = actual_count
```

---

## 8. Pre-flight 完整流程（规范版）

```
[Round N 开始]
    ↓
Step 1: 读取 grow_state.json
    ↓
Step 2: 不变式断言（I1–I5）
    如果任一 ERROR → 阻塞，人工修复
    ↓
Step 3: Reconciliation（pages.json vs state）
    WARN 自动修正可修正项，不可修正项记录 WARN 后继续
    ↓
Step 4: current_type IS NULL?
    YES → 进入 Phase 2.N-Z 处理，本轮不走决策表
    ↓ NO
Step 5: 按决策算法（§3）确定本轮 gene
    ↓
Step 6: 执行本轮任务
    ↓
Step 7: EXIT-GATE（G1 → G2 → G3 → G4 → G5）
    G1 FAIL → 回滚，本轮终止，不更新 state
    其余 FAIL → 修复后继续
    ↓
Step 8: 更新计数器（§4 规则）
    ↓
Step 9: 写日志（frontmatter gene 必须是枚举值）
    ↓
Step 10: git commit（state + pages.json + 日志同批）
    ↓
[Round N 结束]
```

---

## 9. 设计决策记录

| 决策 | 理由 |
|------|------|
| `rounds_since_last_evv5` 在类型切换时重置 | 新类型刚启动页面少，EVV5 过早触发意义不大；从零计更合理 |
| 合并 gene 用 `in` 子串匹配而非 `==` | 支持 `EVV5+SCN28` / `CLOSE+SCN28` 等复合 gene，扩展不需改逻辑 |
| `butler.json.grow_phase` 保持整数，`grow_state` 用字符串 | 两者粒度不同，分开维护，避免类型转换错误 |
| `discover_streak_low` 在类型切换时重置 | streak 是针对当前类型候选枯竭的信号，切换后对新类型无意义 |
| 定期 discover 间隔（`discover_periodic_interval`）写入 thresholds | 阈值集中管理，调整无需改代码 |
| `current_type = null` 只在 2.N-Z 期间允许 | 作为进入总结流程的唯一信号，pre-flight null-guard 确保不走决策表 |
