# RFC-memex-0019: GROW Phase 2 显式状态机（grow_state.json）

- **Status**: implemented
- **Date**: 2026-05-22
- **Issue**: https://github.com/baojie/memex/issues/125
- **Source wiki**: memex
- **Target**:
  - `$MEMEX_ROOT/GROW.spec.md`（新增 state 文件规范、pre-flight check 节、类型关闭步骤、2.1-Z-B 写入步骤）
  - `$MEMEX_ROOT/templates/grow_state.template.json`（新增初始化模板，实际由 2.1-A 填写）

---

## Problem

Phase 2 实际上是三层嵌套循环：

```
外层  do { Phase 2.N }            until 无新类型
中层    for each type { do }      until 候选耗尽（连续3轮 discover 新候选<3）
内层      do { 单轮 butler }      until EXIT-GATE 全通过
```

但三层循环的**控制状态**散落在多处，butler agent 每轮启动时必须扫描历史日志重建上下文：

| 状态 | 当前存储位置 | 问题 |
|------|------------|------|
| 当前 Phase（2.1/2.2/3）| `butler.json` 的 `grow_phase` | 粒度太粗，仅标识外层 |
| 当前正在扩张的类型 | 无显式存储，靠读 GROW.md 叙述 | 每轮要重新推断 |
| 连续 discover 新候选 < 3 的轮次数 | 无，靠人工读 `logs/gene-express/` | 最易出错点，中层循环退出靠它 |
| 距上次 EVV5 多少轮 | 无显式存储 | 10 轮一次的检查容易漏 |
| 待处理新类型清单 | 在 2.N-Z-B 总结分析中 | 跳过总结步骤即丢失，外层循环可被绕过 |

**直接后果**：
1. butler 每轮 O(n) 扫日志重建状态，随轮次增加成本线性增长
2. "连续 3 轮新候选 < 3"计数几乎不可靠，中层循环退出点模糊
3. EVV5 每 10 轮一次经常漏，已有 R32–R51 整段未执行的前车之鉴
4. Phase 2.N 外层循环的启动判断（有无新类型）可能因总结步骤不完整而被跳过

---

## Root cause

Phase 2 控制流的设计选择了"人工读日志推断"而非"机读状态文件"，在轮次少时可行，但随着 Phase 2 跨越数十轮，认知负担超过 butler 单轮上下文窗口的承载能力。

---

## Proposed change

### 改动 1：新增 `local/state/grow_state.json` 机读状态文件

在 wiki 的 `local/state/` 目录（新建）下维护状态文件，butler 每轮读写：

```json
{
  "schema_version": 1,
  "wiki": "{{wiki-name}}",
  "grow_phase": "2.1",
  "phase2_iteration": 1,
  "phase2_closed": false,

  "current_type": "concept",
  "type_queue": ["concept", "person", "company", "strategy"],
  "closed_types": [
    {
      "type": "fund_type",
      "closed_at_round": 28,
      "final_count": 12,
      "evv6_score": 82
    }
  ],

  "counters": {
    "current_round": 47,
    "type_round": 12,
    "rounds_since_last_evv5": 7,
    "rounds_since_last_discover": 4,
    "discover_streak_low": 1
  },

  "thresholds": {
    "evv5_interval": 10,
    "discover_queue_threshold": 10,
    "type_close_streak": 3,
    "type_close_new_candidate_min": 3
  },

  "pending_new_types": [],
  "last_updated_round": 47
}
```

**字段说明**：

| 字段 | 说明 |
|------|------|
| `grow_phase` / `phase2_iteration` | 外层循环位置（"2.1"/"2.2"/"3"） |
| `current_type` / `type_queue` / `closed_types` | 中层循环位置 |
| `counters.discover_streak_low` | 连续 discover 新候选 < 阈值的次数，中层退出的核心计数器 |
| `counters.rounds_since_last_evv5` | 距上次 EVV5 轮数，≥ `thresholds.evv5_interval` 时触发 |
| `thresholds` | 所有阈值集中管理，调整无需改 spec |
| `pending_new_types` | 2.N-Z-B 总结写入；非空 → 必须启动 Phase 2.N+1 |
| `last_updated_round` | 最后写入轮次，不记时间戳（butler 不是实时系统） |

**Reconciliation 规则**：`grow_state.json` 是缓存，`pages.json` 是 ground truth。
pre-flight check 发现两者不一致时，以 `pages.json` 为准，自动修正 state，在本轮日志写 `WARN: state reconciled`，不阻塞本轮执行。

---

### 改动 2：2.1-A 末尾——初始化 state 文件

mini-pilot 完成后，2.1-A 新增最后一步：

```markdown
- [ ] mini-pilot 完成后，初始化 state 文件：
  ```python
  import json, os
  os.makedirs('local/state', exist_ok=True)
  state = {
    "schema_version": 1,
    "wiki": "{{wiki-name}}",
    "grow_phase": "2.1",
    "phase2_iteration": 1,
    "phase2_closed": False,
    "current_type": "{{第一个扩张类型}}",
    "type_queue": ["{{type1}}", "{{type2}}", "{{type3}}"],  # 按 2.1-B 确认的顺序
    "closed_types": [],
    "counters": {
      "current_round": {{当前轮次}},
      "type_round": 0,
      "rounds_since_last_evv5": 0,
      "rounds_since_last_discover": 0,
      "discover_streak_low": 0
    },
    "thresholds": {
      "evv5_interval": 10,
      "discover_queue_threshold": 10,
      "type_close_streak": 3,
      "type_close_new_candidate_min": 3
    },
    "pending_new_types": [],
    "last_updated_round": {{当前轮次}}
  }
  json.dump(state, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  print('state 初始化完成')
  ```
  
- [ ] 验证文件合法：
  ```bash
  python3 -c "import json; s=json.load(open('local/state/grow_state.json')); print(s['grow_phase'], s['current_type'])"
  ```

- [ ] 提交（与 mini-pilot 同批或单独提交）：
  ```bash
  git add local/state/grow_state.json
  bash wiki/scripts/skill_commit.sh "config: 初始化 GROW state 文件（Phase 2.1 起点）"
  ```
```

---

### 改动 3：2.1-B 新增 pre-flight check 节（每轮第一步）

在 `### 2.1-B 类型扩张顺序` 末尾、`### 2.1-C` 之前插入：

```markdown
### 2.1-B-pre · 每轮 pre-flight check（强制，每轮第一步）

butler 启动每一轮前，必须先读 state，决定本轮任务类型，再执行任何操作。

**第一步：读 state**

```bash
python3 -c "
import json
s = json.load(open('local/state/grow_state.json'))
print(f'phase={s[\"grow_phase\"]}  type={s[\"current_type\"]}  type_round={s[\"counters\"][\"type_round\"]}')
print(f'evv5_due_in={s[\"thresholds\"][\"evv5_interval\"]-s[\"counters\"][\"rounds_since_last_evv5\"]} 轮')
print(f'discover_streak_low={s[\"counters\"][\"discover_streak_low\"]}')
print(f'pending_new_types={s[\"pending_new_types\"]}')
"
```

同时检查 state 与 pages.json 一致性（reconciliation）：
```python
import json
from collections import Counter
s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))
entries = {k:v for k,v in d['pages'].items() if v.get('type') not in ('chapter','overview','list')}
actual_count = Counter(v['type'] for v in entries.values()).get(s['current_type'], 0)
# 若与 closed_types 记录的 final_count 有偏差，以 pages.json 为准并输出 WARN
```

**第二步：决定本轮任务类型**（按优先级，第一个命中即决定）

| 优先级 | 条件 | 本轮任务 |
|--------|------|---------|
| 1 | `rounds_since_last_evv5 >= evv5_interval` | EVV5（对 current_type 反思）|
| 2 | `discover_streak_low >= type_close_streak` | 关闭 current_type + 本轮同时执行 discover（切换后立即补充新类型候选）|
| 3 | `queue_size < discover_queue_threshold` | SCN28 discover |
| 4 | `stub% >= 20%` | RCH2 enrich 批次（2–3 页），暂停新建 |
| 5 | `stub% in [15%, 20%)` | 标准轮（1 新建 + 1 enrich）|
| 6 | 默认 | NEW1 新建 |

> **优先级 2 说明**：关闭当前类型与 discover 合并在同一轮执行，避免新类型启动时队列为空。
> 关闭动作（写 closed_types、更新 current_type、重置计数器）先于 discover 执行。

**第三步：本轮日志 frontmatter 扩展**（在 2.1-D 格式基础上新增 3 个字段）

```yaml
---
round: 47
date: 2026-05-22
type_round: 12          # 新增：该类型内第几轮
phase: "2.1"            # 新增
current_type: concept   # 新增
discover_streak_low: 1  # 新增（仅 discover 轮次必填，其余轮可省略）
gene: NEW1
pages: [...]
result: accept
---
```

**第四步：EXIT-GATE 通过后更新 state**

```python
import json

s = json.load(open('local/state/grow_state.json'))
gene = "{{本轮 gene}}"
new_candidates = {{本轮 discover 发现的新候选数，非 discover 轮填 None}}

s['counters']['current_round'] += 1
s['counters']['type_round'] += 1

if gene == 'EVV5':
    s['counters']['rounds_since_last_evv5'] = 0
else:
    s['counters']['rounds_since_last_evv5'] += 1

if gene == 'SCN28':
    s['counters']['rounds_since_last_discover'] = 0
    if new_candidates is not None:
        if new_candidates < s['thresholds']['type_close_new_candidate_min']:
            s['counters']['discover_streak_low'] += 1
        else:
            s['counters']['discover_streak_low'] = 0

s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

**第五步：state 与页面文件同批 commit**

```bash
git add local/state/grow_state.json docs/wiki/pages.json logs/gene-express/{{本轮日志}}
bash wiki/scripts/skill_commit.sh "R{{N}}: {{gene}} {{type}} {{slug}}"
```

> state 更新必须与页面变更同批 commit，不拆分两步，避免 session 中断导致 state 滞后。
```

---

### 改动 4：2.1-E 末尾——类型关闭时显式更新 state

`### 2.1-E 类型完成后 Wikify` 末尾追加：

```markdown
- [ ] wikify 完成后，关闭该类型并更新 state：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  closed_type = s['current_type']
  # 从 pages.json 读取该类型实际页数
  import json as j2
  d = j2.load(open('docs/wiki/pages.json'))
  final_count = sum(1 for v in d['pages'].values() if v.get('type') == closed_type)

  s['closed_types'].append({
      'type': closed_type,
      'closed_at_round': s['counters']['current_round'],
      'final_count': final_count,
      'evv6_score': None   # Phase 2.N-Z-0 时填写
  })
  s['type_queue'] = [t for t in s['type_queue'] if t != closed_type]
  s['current_type'] = s['type_queue'][0] if s['type_queue'] else None
  s['counters']['type_round'] = 0
  s['counters']['discover_streak_low'] = 0
  json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  print(f'{closed_type} 已关闭，下一类型：{s[\"current_type\"]}，剩余队列：{s[\"type_queue\"]}')
  ```

- [ ] 若 `type_queue` 已空（`current_type == None`）→ 触发 Phase 2.N 全局退出检查（见 2.1-X），不再启动新的类型轮次
```

---

### 改动 5：2.1-Z-0 EVV6 完成后——写入 evv6_score

`#### 2.1-Z-0 EVV6 全库评审` 末尾追加：

```markdown
- [ ] 每种类型 EVV6 完成后，将均分回填至 state：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  evv6_results = {
      "{{type1}}": {{score1}},
      "{{type2}}": {{score2}},
  }
  for entry in s['closed_types']:
      if entry['type'] in evv6_results:
          entry['evv6_score'] = evv6_results[entry['type']]
  json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  ```
```

---

### 改动 6：2.1-Z-B "新类型发现"层末尾——写入 pending_new_types

`**4. 新类型发现**` 分析末尾追加：

```markdown
- [ ] 将本节发现的新类型写入 state（无新类型则写空数组）：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  s['pending_new_types'] = [
      # 示例：{'type': 'fund', 'candidate_count': 5, 'corpus_check': 'ok'}
      # 无新类型时留空数组 []
  ]
  json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  ```
```

---

### 改动 7：2.1-Z-D "下一阶段判断"后——更新 grow_phase

`## 下一阶段判断` 表格之后追加：

```markdown
- [ ] 按判断结论更新 state 的 `grow_phase`：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  if s['pending_new_types']:                        # 有新类型
      s['phase2_iteration'] += 1
      s['grow_phase'] = f"2.{s['phase2_iteration']}"
      s['type_queue'] = [t['type'] for t in s['pending_new_types']]
      s['current_type'] = s['type_queue'][0]
      s['pending_new_types'] = []
      s['counters']['type_round'] = 0
      s['counters']['discover_streak_low'] = 0
  else:                                             # 无新类型 → Phase 3
      s['grow_phase'] = "3"
      s['phase2_closed'] = True
  json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  ```
  同步更新 `local/config/butler.json` 的 `grow_phase` 字段。
```

---

### 改动 8：0-A 前置验证——新增 state 文件检查

`### 0-A 前置验证` 末尾追加一项：

```markdown
- [ ] （Phase 2 及以后）state 文件存在且 schema 合法：
  ```python
  import json
  try:
      s = json.load(open('local/state/grow_state.json'))
      assert s['schema_version'] == 1
      print(f'phase={s["grow_phase"]}  type={s["current_type"]}  round={s["counters"]["current_round"]}')
  except FileNotFoundError:
      print('state 文件不存在——Phase 2 开始前在 2.1-A 末尾初始化')
  ```
  若文件不存在但已处于 Phase 2 → 按改动 2 的初始化脚本补建，从当前 pages.json 重建 closed_types。
```

---

## 不改动的部分

- EXIT-GATE 五道门（G1–G5）的检查项和顺序
- 每轮日志格式（2.1-D）的主体结构——只在 frontmatter 加 4 个字段
- Phase 2.N-Z 总结报告的结构和验收标准
- BIRTH 阶段所有逻辑
- 所有阈值的具体数值（evv5_interval=10、type_close_streak=3、discover_queue_threshold=10、stub% 阈值 15%/20%）

---

## Alternatives

**方案 B（现状）**：继续依赖 butler 每轮扫描历史日志重建状态。
- 缺点：O(n) 成本，计数器易出错，已有数十轮未执行 EVV5 的先例

**方案 C**：SQLite（`local/state/grow.db`）。
- 优点：可 SQL 查询历史趋势
- 缺点：binary diff 无法 git review，过度工程，JSON 已足够

---

## 试点建议

在下一个进入 Phase 2 的 wiki（尚未启动 Phase 2）上先试点，跑 20–30 轮验证字段设计，
再回填已在 Phase 2 中的 wiki（如 investor，需从 pages.json 重建 closed_types）。
investor 可在 Phase 2.1-Z 执行时一并建立 state 文件，用历史轮次数据反向填充。

---

## Implementation

**Review**: faithful
**Date**: 2026-05-22
**Commits**:
- baojie/memex@f1ea843d8dd98cd726bfd6a83167958e1c85cc61: implement RFC-memex-0019: GROW Phase 2 显式状态机（grow_state.json）
