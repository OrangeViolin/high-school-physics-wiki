---
name: skill-butler-5
description: 每29轮强制反思——模式分析、skill文件自改、改进提案
---

# SKILL W5: 反思与自改

> Butler 不是静态的执行机器——每 29 轮或连续 3 次 fail 后，butler 必须审视自己的工作模式，发现系统性问题，并将改进直接写入对应 skill 文件。这是 butler 自我进化的核心机制。

---

## 一、反思触发条件

| 条件 | 触发方式 |
|------|----------|
| `round % 29 == 0` | 周期触发（强制） |
| 连续 3 次 fail（`result: fail`） | 即时触发（插队执行） |
| 用户指令 `W5` 或 `/reflect` | 手动触发 |

触发后，本轮不执行内容/内务任务，专注反思。反思轮不计入 fail 统计。

---

## 二、反思输入：读取近期 actions

```bash
# 读取最近 29 条行动记录
tail -29 wiki/scripts/butler/actions.jsonl | python3 -c "
import json, sys
records = [json.loads(l) for l in sys.stdin if l.strip()]
fails   = [r for r in records if r.get('result') == 'fail']
accepts = [r for r in records if r.get('result') == 'accept']
skips   = [r for r in records if r.get('result') == 'skip']
print(f'最近{len(records)}轮：accept={len(accepts)} fail={len(fails)} skip={len(skips)}')
from collections import Counter
print('fail原因分布：', Counter(r.get('reason','?')[:40] for r in fails).most_common(5))
print('行动类型分布：', Counter(r.get('action','?') for r in records).most_common(5))
"
```

---

## 三、反思三问

### F1：最近 29 轮中 fail 最多的是什么？

分析 `actions.jsonl` 中近 29 条 `result: fail` 记录的 `reason` 字段，归纳模式：

- **PN 错误**：`ln2pn.py` 未被使用，或使用了错误语料文件
- **来源不足**：`corpus_search` 命中 < 2 条，但仍强行写入
- **格式违规**：Append-Only 被破坏，或 frontmatter 字段缺失
- **锁冲突**：同一目标被重复认领

→ 找出频次最高的 fail 模式，进入 F2。

### F2：哪个 skill 定义不清导致了这些 fail？

将 fail 模式映射到 skill 文件：

| fail 模式 | 对应 skill |
|-----------|-----------|
| PN 错误 / 来源不足 | W0（PN系统说明）、W2（原子行动） |
| 格式违规 | W4（评估与检验拒绝标准） |
| 队列任务描述歧义 | W1（队列格式说明） |
| 升档误判 | W4（质量升档检查） |
| 图式不符 | W9（页面图式反思） |

→ 定位需要修改的 skill 文件，进入 F3。

### F3：哪类任务效率最低？

计算近 29 轮各行动类型的 accept 率：

```python
from collections import defaultdict
stats = defaultdict(lambda: {'accept': 0, 'fail': 0, 'skip': 0})
for r in records:
    action = r.get('action', 'unknown')
    result = r.get('result', 'unknown')
    if result in stats[action]:
        stats[action][result] += 1

for action, s in sorted(stats.items(), key=lambda x: x[1]['fail'], reverse=True):
    total = s['accept'] + s['fail'] + s['skip']
    rate = s['accept'] / total * 100 if total else 0
    print(f'{action:<20s} accept率={rate:.0f}% ({s["accept"]}/{total})')
```

→ accept 率 < 50% 的任务类型需要在对应 skill 中补充操作细节或前置检查。

---

## 四、模式识别框架（A-D）

每次 W5 反思须逐项检查以下四类模式，填入反思报告：

### 模式 A：失败聚集

分析近期 `actions.jsonl` 中 `result: fail` 的记录，归纳哪类操作反复失败：
- 哪个 action 类型 fail 次数最多？
- fail 的 `reason` 字段集中在哪几个关键词？
- 是否有"假阳性"（被错误标记为 fail 的操作）？

→ 记录格式：`模式A：<action类型> fail <N>次，原因：<原因描述>`

### 模式 B：成功模式可规则化

当某种操作连续多轮全部 accept，说明该操作流程已趋于稳定：
- 是否有某类行动近期 100% accept？
- 该模式能否写成更精确的前置条件，直接固化进 W2 原子行动？

→ 记录格式：`模式B：<action类型> 稳定执行，建议固化规则`

### 模式 C：阈值失调

检查执行参数是否需要调整：
- 质量升档（stub→basic→standard→featured→premium）的判断标准是否过松/过严？
- 断链修复、内容扩写等行动的执行频率是否合适？
- 是否有任务因阈值设置反复进出队列（队列震荡）？

→ 记录格式：`模式C：<参数名> 当前值=<X>，建议调整至 <Y>，理由：<原因>`

### 模式 D：规模失调

监控关键指标是否超出预期：

| 指标 | 当前值 | 上次值 | 变化 | 是否需要关注 |
|------|--------|--------|------|-------------|
| 总页面数 | ? | ? | ? | |
| person 页数 | ? | ? | ? | |
| history/ 文件数 | ? | ? | ? | |
| pages.json 大小（KB）| ? | ? | ? | |

→ 任一指标增长异常（单周期 >10%）时，记录原因并评估是否需要架构调整。

---

## 五、自改流程

### Step 1：提出具体修改

输出格式：

```
[W5-R<N>] 反思报告

## 近29轮统计
- accept: X / fail: Y / skip: Z
- 主要 fail 原因: <原因1>（N次）、<原因2>（M次）

## 问题诊断
- 模式A: <描述>，根因 → <skill文件> 第X节定义不清
- 模式B: <描述>，根因 → <skill文件> 第Y节缺失前置检查

## 改进提案
1. [修改 SKILL_W4] 在"拒绝标准"第2条后增加：执行 ln2pn.py 的具体命令示例
2. [修改 SKILL_W1] 队列格式增加 corpus_hits 字段（corpus_search 命中数）
3. [新增 SKILL_W9] 发现同类型页面已 ≥5 个，首次触发图式分析

## 决策
- 提案1: 执行
- 提案2: 执行
- 提案3: 执行（新建文件）
```

### Step 2：写入对应 skill 文件

- 只做 **追加或精确替换**（Append-Only 原则同样适用于 skill 文件）
- 每次修改在修改处加注释：`<!-- W5-R{N} 2026-MM-DD -->`
- 不删除现有规则，只增加约束或示例

### Step 3：写入 actions.jsonl

```json
{
  "round": 87,
  "action": "w5-reflect",
  "target": "SKILL_W4",
  "result": "accept",
  "changes": ["在拒绝标准第2条增加ln2pn示例"],
  "fail_pattern": "PN错误（7次/29轮）",
  "timestamp": "2026-05-08T15:00:00"
}
```

---

## 六、输出格式（单行摘要，用于十步闭环日志）

```
[R29] W5-reflect | — | — | 模式A：PN覆盖率低（7/29次fail）；已修改 W4 第二节增加 ln2pn 使用示例
[R58] W5-reflect | — | — | 连续3次fail（来源不足）；已修改 W1 队列格式增加 corpus_hits 字段
```

---

## 七、边界条件

- **反思本身不计 fail**：即使反思后未能定位到 skill 改进点，仍记 `result: accept`，reason 填"无可改进"。
- **不改 W0 的六个不变量**：这六条是绝对约束，W5 不得修改或弱化。
- **改动必须最小化**：一次 W5 最多修改 2 个 skill 文件，每处改动 ≤ 30 行。

---

## 相关 Skill

- [W0 总则](SKILL_W0_Butler总则.md)
- [W4 评估与检验](SKILL_W4_Butler评估与检验.md)
- [W9 页面图式反思](SKILL_W9_Butler页面图式反思.md)
