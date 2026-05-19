---
id: HKP39-butler-task-diversity
group: HKP
wu: 15
diff_limit: butler配置≤30行
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb 对话记录全量分析，2026-05（butler任务类型连续占满执行槽的多样性修复经验）
tags: []
born: 2026-05-12
---

# H39 butler-task-diversity — Butler 任务类型多样性修复

**定义**：修复 butler 的任务选取算法，添加**任务类型冷却机制**，防止同一类型任务连续占满执行槽，确保每轮 butler 执行多种不同类型的基因。

## 问题现象

Butler 不加限制地按优先级选任务时，容易出现：
- 连续 5 轮全部执行 `NEW1-create-page`（因为 P1 任务扎堆）
- 连续多轮全部执行 `HKP2-enrich-stub`
- 长期不执行低优先级任务（QUO/HKP-format 等）

这导致 wiki 在某段时间只有一种类型的改进，读者体验不均衡。

## 触发条件

- 观察到连续 3+ 轮执行了同一类型任务
- 用户反馈"wiki 最近只有新词条，没有深化/引文改进"
- W5 反思总结发现任务分布极度不均

## 执行步骤

### 步骤一：分析当前任务分布

```bash
# 统计最近 N 轮的任务类型分布
git log --oneline -20 | grep "butler:" | awk -F'[: ]' '{print $2}' | sort | uniq -c | sort -rn
```

### 步骤二：在 queue.md 中添加类型注记

在 queue.md 中按任务类型分区，每次 butler 选任务时从多个分区各取 1-2 个：

```markdown
## P1 紧急任务
- [ ] create | 词条A | ...
- [ ] fix | BUG修复 | ...

## P2 内容深化（本轮限选≤2个）
- [ ] enrich | 词条B | ...
- [ ] enrich | 词条C | ...

## P2 引文标注（本轮限选≤2个）
- [ ] quote | 词条D | ...

## P3 内务维护（本轮限选≤1个）
- [ ] hkp | 格式修复 | ...
```

### 步骤三：修改 butler 选任务逻辑（如有自动化）

在 W1 任务选取技能中添加冷却规则：

```python
# 伪代码：选任务时的类型冷却
MAX_SAME_TYPE_PER_ROUND = 2
recent_types = get_last_N_tasks(n=5)
type_count = Counter(recent_types)

for task in priority_queue:
    if type_count.get(task.type, 0) >= MAX_SAME_TYPE_PER_ROUND:
        continue  # 跳过同类型任务
    yield task
    type_count[task.type] += 1
```

### 步骤四：更新 W1 技能说明

在 `SKILL_W1_Butler探索与队列.md` 中明确：
- 每轮最多连续执行同类型任务 N 次（N=2 推荐）
- 每轮至少包含 1 个"内务/质检"类任务

## 注意事项

- **不是强制轮换**：冷却机制只是上限，不是硬性轮换——P0 紧急任务不受限制
- **冷却窗口可调整**：初期设最近 3-5 轮，视实际情况调整
- **结合 HKP33 队列清理**：定期检查队列各类型分布是否合理（queue.md 不应长期只有一种类型）

## WU 说明

15 WU（含分析当前分布 5 WU + 修改选任务逻辑 5 WU + 更新文档 5 WU）。
