---
name: skill-butler-4
description: 评估与检验——accept/fail/skip决策规则、W3自评流程、质量升档判断
---

# SKILL W4: 评估与检验

> Butler 完成每轮行动后，必须自评（W3 三问）并作出 accept / fail / skip 决定，然后才能进入记账和下一轮。本 skill 定义自评流程、决策树和质量升档判断规则。

---

## 零、前置门槛（写入前必须通过）

### 步骤 0 · 溯源验证

**每次写入内容前，先问：这段内容从哪里来？**

Butler 只允许以下来源的内容进入 wiki：

| 内容类型 | 必须来自 | 验证方法 |
|---|---|---|
| 直接引文（引号内文字）| 语料库原文（路径见 `local/config.md` 中的 `CORPUS_PATH`）| `corpus_search.py "关键字"` 能命中 |
| 人物/事件事实 | 语料库原文中的对应段落 | 有对应 PN 章节编号 |
| 分析性结论 | 原文事实的归纳 | 必须有原文依据，不可凭空推测 |

**不允许**的内容来源：
- ❌ 训练数据中的背景知识（即使"大概率正确"）
- ❌ 外部网络来源（除非特别标注且与语料一致）
- ❌ 无法在语料中找到对应出处的任何断言

验证操作：
```bash
# 验证引文是否存在于原文
python3 wiki/scripts/butler/corpus_search.py "关键字" --max 5
```

**验证失败 → 删除该内容，不写入，记 actions.jsonl `citation_fail`**。

---

### 步骤 0.5 · 字数损失审查（每次编辑后强制执行）

**在步骤一之前**，对所有 edit 类动作必须运行：

```bash
python3 wiki/scripts/butler/check_size_loss.py <slug>
```

| 退出码 | 含义 | 处置 |
|---|---|---|
| `0` (safe) | 字数正常或增加 | 继续步骤一 |
| `1` (warning) | 字数轻度缩减 10%–20% | 继续步骤一，在 actions.jsonl 记 `size_warning: true` |
| `2` (critical) | 关键节丢失 / 字数缩减 ≥ 20% | **立即 rollback**，reasons 写入 failures.jsonl |

---

## 一、W3 自评三问

每轮行动完成后，在写入 `actions.jsonl` 之前，必须回答以下三个问题：

### Q1：内容准确？

依次执行：
- **QUO23**（行内 PN 断言核验）：写入的每条事实是否有 PN 支撑，或明确标注"（待考证）"？
- **QUO24**（PN 引文准确性审计）：PN 编号是否经 `corpus_search.py` 实际验证、指向正确段落，而非推测？

**判断标准**：QUO23 + QUO24 均通过；没有在原文中出现的"事实"写入页面。

### Q2：来源可验证？

- 每条引注格式是否符合 `（NNN-PPP）` 规范（全角括号）？
- blockquote 引文末尾是否附有 PN？
- 是否可以用 `corpus_search.py` 复现找到该段落？

**判断标准**：第三方（含未来的 butler 实例）能通过 PN 在语料中定位到对应段落。

### Q3：格式规范？

- Frontmatter 是否包含必填字段（`id`, `type`, `label`, `description`）？
- 正文结构是否符合该类型的推荐图式（见 W9 推荐图式）？
- 有无破坏 wikilink 结构（`[[词条]]` 格式完整，无遗漏右括号）？
- 有无违反 Append-Only 原则（已有内容未被删除）？

**判断标准**：通过 `compute_quality.py` 计算的质量等级不低于上轮记录值。

---

## 二、accept / fail / skip 决策树

```
W3 三问全部通过？
  ├─ 是 ──→ accept
  │          ↓
  │        质量升档检查（见第三节）
  │
  └─ 否 ──→ 哪个问题失败？
              │
              ├─ Q1 内容不准确（含捏造或无法定位的事实）
              │   → fail（立即停止，不写入，记录失败原因）
              │
              ├─ Q2 来源无法验证（PN 错误、无法复现）
              │   → fail（同上）
              │
              └─ Q3 格式问题
                    │
                    ├─ 轻微（如缺少可选字段、链接格式可修复）
                    │   → accept-with-note（接受，但在 actions.jsonl 记录待改项）
                    │
                    └─ 严重（删除了已有内容、frontmatter 残缺、破坏了页面结构）
                        → fail
```

### skip 的适用场景

- 目标页面在本轮执行过程中已被其他任务更新（锁冲突）
- corpus_search 未能找到足够证据（搜索命中 < 2 条相关段落）
- 任务描述歧义，无法确定行动目标

**skip 不记为失败**，但需在 `actions.jsonl` 记录跳过原因，并将任务重新放回队列尾部。

---

## 三、质量升档检查

执行 accept 之后，运行以下检查，判断页面是否已满足更高质量档的条件：

```python
from wiki.scripts.butler.compute_quality import compute_metrics, grade

metrics = compute_metrics(text)
new_grade = grade(metrics)
old_grade = frontmatter.get('quality', 'stub')
quality_cap = frontmatter.get('quality_cap')  # 见 W3 零节

GRADE_ORDER = ['stub', 'basic', 'standard', 'featured', 'premium']

# 若设有 quality_cap，升档不超过上限
if quality_cap and GRADE_ORDER.index(new_grade) > GRADE_ORDER.index(quality_cap):
    new_grade = quality_cap
    print(f'[封顶] quality_cap={quality_cap}，维持上限不再升档')

if GRADE_ORDER.index(new_grade) > GRADE_ORDER.index(old_grade):
    print(f'[升档] {old_grade} → {new_grade}，更新 quality 字段')
    # 写回 frontmatter quality 字段
```

### 升档标准（质量等级定义）

| 等级 | 条件 |
|------|------|
| `stub` | prose_chars < 100 或 h2_count == 0 |
| `basic` | prose_chars < 300 或 pn_count < 2 |
| `standard` | prose_chars ≥ 300 且 h2_count ≥ 2 且 pn_count ≥ 2 且 wikilink_count ≥ 3 |
| `featured` | prose_chars ≥ 600 且 h2_count ≥ 3 且 pn_count ≥ 5 且 blockquote_count ≥ 1 |
| `premium` | prose_chars ≥ 1200 且 h2_count ≥ 5 且 pn_count ≥ 10 且 blockquote_count ≥ 3 |

工具：`wiki/scripts/butler/compute_quality.py`

---

## 四、拒绝标准（直接 fail 不可协商）

以下任一情况直接记 **fail**，不写入页面：

1. **捏造内容**：写入了语料中未出现的具体人物、时间、地点、事件。
2. **PN 错误**：PN 编号未经 `corpus_search.py` 验证，或指向错误段落。
3. **破坏现有内容**：Append-Only 原则被违反——删除或覆盖了已有正文节或段落。
4. **Frontmatter 残缺**：`id`、`type`、`label` 三个必填字段有缺失。
5. **wikilink 结构损坏**：出现未闭合的 `[[`，或将现有 `[[词条]]` 改写为纯文本。

**失败记录格式**（写入 `actions.jsonl`）：

```json
{
  "round": 42,
  "action": "NEW1-create-page",
  "target": "感知机",
  "result": "fail",
  "reason": "PN 005-023 无法在语料中复现",
  "timestamp": "2026-05-08T14:30:00"
}
```

---

## 五、accept 记录格式

```json
{
  "round": 43,
  "action": "RCH1-enrich-content",
  "target": "感知机",
  "result": "accept",
  "pn_added": ["005-012", "005-023"],
  "quality_before": "stub",
  "quality_after": "basic",
  "lines_added": 18,
  "timestamp": "2026-05-08T14:35:00"
}
```

---

## 相关 Skill

- [W0 管家总则](SKILL_W0_Butler管家总则.md)
- [W1 探索队列](SKILL_W1_Butler探索队列.md)
- [W5 反思自改](SKILL_W5_Butler反思自改.md)
- [W9 图式反思](SKILL_W9_Butler图式反思.md)
