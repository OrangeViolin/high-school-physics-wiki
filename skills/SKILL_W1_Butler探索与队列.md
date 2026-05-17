---
name: skill-butler-1
description: 人工智能简史 Wiki Butler 的任务选取与探索策略。三食物源（broken links、语料频率、队列手动条目）、三队列系统、trail/explore 动态配比。每轮按本 skill 选出目标，交由 W2 执行。
---

# SKILL W1: 探索与队列管理

> Butler 每轮从队列或探索中选出一个目标。本 skill 规定"选什么、从哪找、如何排优先"——不规定怎么做（W2 负责）。

---

## 一、三大食物源

### 源 A · corpus/ 原文（语料驱动）

**工具**：`corpus_search.py`（搜索特定词）、`discover_wanted.py`（频率扫描）

```bash
# 搜索特定词条在语料中的出现
python3 wiki/scripts/butler/corpus_search.py "图灵" --max 15

# 发现高频未建页实体
python3 wiki/scripts/butler/discover_wanted.py --top 60
```

**探查信号**：
- 发现结果命中 ≥ 3 条但无 wiki 页 → 高优先 create
- 现有页面内容稀薄（< 15 行正文）+ corpus 有多个命中 → enrich

**消化**：`create-page` / `enrich-page`（见 W2 A 组）

### 源 B · Broken Wikilinks（链接驱动）

**工具**：`discover_wanted.py`

```bash
python3 wiki/scripts/butler/discover_wanted.py --top 60
```

**探查信号**：
- 引用次数 ≥ 3 → P1 create
- 引用次数 1–2 → P2 stub

**消化**：`create-page` / `stub`（见 W2 C 组）

### 源 C · queue.md 手动条目

queue.md 中可能存在人工加入的未完成任务。

**⚠️ 关键**：扫描 queue.md 时必须遍历整个文件——搜索所有 `- [ ] P1` 和 `- [ ] P2` 行，不论在哪个 section 下。

### 源 G · 用户行为反馈（前端 want 信号）

**机制**：用户在 wiki 前端访问空页面（尚未建立的词条）时，点击"想要此页面"按钮，触发 `POST /api/want`，将该词条**直接插入 queue.md 顶部（P1）**。

**优先级**：高于常规 discover_wanted.py 的 P1（用户明确意图），不受 trail/explore 比例影响。

**说明**：这是将人工浏览意图转化为 butler 任务优先级的闭环机制。若项目前端支持此功能，butler 应在每轮开始前先读取 queue.md 顶部，识别来自用户 want 的条目。

> 来源：shiji-kb 对话记录分析（2026-05）。ai-history 当前前端是否支持此功能需确认。

---

## 二、三队列系统与选取算法

### 队列优先级

```
H-P1（内务紧急） > P1（内容高优） > H-P2（内务常规，每 3 轮插 1 次）> P2（内容中优）> P3（发现型）
```

### 选取算法（每轮执行一次）

```
0. 快速扫描 queue.md 全文，找所有 "- [ ] P1" 行 → p1_pending
   快速扫描 queue.md 全文，找所有 "- [ ] P2" 行 → p2_pending

1. 若 housekeeping_queue.md 中有 "- [ ] H-P1" → 选最上一条
2. 否则若 p1_pending 不为空 → 选第一条 P1
3. 否则若 round % 3 == 0 且 H-P2 有未完成任务 → 选 H-P2 最上一条
4. 否则若 p2_pending 不为空 → 选第一条 P2
5. 否则若 len(p2_pending) < 5 → 主动补货：
   a. 运行 discover_wanted.py --top 60
   b. 去重后写入 queue.md 对应优先级
   c. 运行 HKP62 housekeeping-scan，写入 housekeeping_queue
   d. 若有新条目 → 回到步骤 0
   e. 若均无 → empty_fallback（W0 第六节）
```

---

## 三、corpus_search 验证规则

```bash
python3 wiki/scripts/butler/corpus_search.py "词条名" --max 10
```

| 命中数 | 决策 |
|--------|------|
| ≥ 3 条 | 高质量候选，做 A1 create-page（100WU） |
| 2 条   | 基础候选，做 C1 stub（40WU） |
| 1 条   | 仅做 C3 add-alias 或跳过 |
| 0 条   | 跳过（无语料依据） |

---

## 四、候选不足时的强制扩展规则

**禁止在候选数 < batch_n 时直接收手。** 必须按顺序尝试：

1. `discover_wanted.py --top 100` 扩大搜索
2. 对已有页面的 broken wikilinks 做 corpus_search
3. 降低命中门槛至 ≥ 1 条（接受 basic 级）
4. **通用概念过滤器**：对纳入的候选做语义判别——
   - 过于宽泛的通用术语（如"计算机"、"算法"、"数学"）→ 不建独立页，改为重定向或合并
   - 标准：该概念在《人工智能简史》叙事中有**超出通用定义的独特含义**才建页
5. 穷尽后仍不足 → 切换低 WU 动作补足 1000 WU

---

## 五、入队规则

| 优先级 | 条件 |
|--------|------|
| P1 | broken link 被引用 ≥ 3 次，或 corpus 命中 ≥ 5 次的核心人物/概念，或用户 want 信号（源 G）|
| P2 | broken link 被引用 1–2 次，或 corpus 命中 2–4 次的候选 |
| P3 | 全局扫描类探索任务，corpus 命中仅 1 次 |

去重：同一 target + 同一动作类型，只入一次。

### 5.1 入队前质量门（SCN6）

**任何来自自动化工具（discover_wanted.py、频率统计等）的候选，在写入 queue.md 之前，必须经过 SCN6 质量门过滤。** 过滤掉：

- 过短词（≤ 1 字）
- 通用词（"算法"、"模型"等在本书无独特含义）
- corpus 命中 0 次
- 数据源本身有明显错误

人工手动加入的条目（源 C/G）豁免 SCN6（已经过人工判断）。

---

## 六、Trail vs Explore 配比

| P2 队列规模 | trail:explore | 策略 |
|------------|--------------|------|
| > 20 条    | 3:1          | 消费队列为主 |
| 10–20 条   | 2:1          | 平衡（默认）|
| 5–10 条    | 1:1          | 加大探索 |
| < 5 条     | 0:1 + 主动补货 | 立即触发补货 |

**trail** = 从现有页面出发，处理 broken link / 丰富稀薄页  
**explore** = 运行 discover_wanted.py 找新词条

---

## 七、质量驱动策略

```bash
python3 -c "
import json
data = json.load(open('wiki/public/pages.json'))
pages = data.get('pages', {})
dist = {}
for v in pages.values():
    q = v.get('quality', 'stub')
    dist[q] = dist.get(q, 0) + 1
print(dist)
"
```

| featured+standard 占比 | 策略 | 每轮重心 |
|------------------------|------|---------|
| < 10% | 深度优先 | 60% enrich，40% create |
| 10%–30% | 均衡 | 各 50% |
| > 30% | 广度优先 | 20% enrich，80% create |

---

## 相关

- [W0 总则](SKILL_W0_Butler总则.md)
- [W2 原子行动](SKILL_W2_Butler原子行动.md)
- [W3 质量标准](SKILL_W3_Butler质量标准.md)
- [W10 内务整理](SKILL_W10_Butler内务整理.md)
