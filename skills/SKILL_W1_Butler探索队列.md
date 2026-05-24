---
name: skill-butler-1
description: Butler 任务选取与探索策略。多食物源（broken links、语料频率、队列手动条目、用户 want 信号）、单队列系统、trail/explore 动态配比。每轮按本 skill 选出目标，交由 W2 执行。
---

# SKILL W1: 探索与队列管理

> Butler 每轮从队列或探索中选出一个目标。本 skill 规定"选什么、从哪找、如何排优先"——不规定怎么做（W2 负责）。

---

## 一、三大食物源

### 源 A · corpus/ 原文（语料驱动）

**基因**：SCN28-wanted-discover（Phase 2 语料频率扫描）

针对特定词条的语料验证，使用：

```bash
python3 wiki/scripts/butler/corpus_search.py "词条名" --max 15
```

**探查信号**：
- corpus 命中 ≥ 5 次但无 wiki 页 → P1 create
- 现有页面内容稀薄（< 15 行正文）+ corpus 有多个命中 → enrich

**消化**：NEW1-create-page / RCH1-enrich-content

### 源 B · Broken Wikilinks（链接驱动）

**基因**：SCN28-wanted-discover（Phase 1 红链扫描）

SCN28 扫描全库所有 `[[wikilink]]`，统计指向不存在页面的引用次数。

**探查信号**：
- 引用次数 ≥ 3 → P1 create
- 引用次数 1–2 → P2 stub

**消化**：NEW1-create-page / LNK1-stub

### 源 C · queue.md 手动条目

queue.md 中可能存在人工加入的未完成任务。

**⚠️ 关键**：扫描 queue.md 时必须遍历整个文件——搜索所有 `- [ ] P1` 和 `- [ ] P2` 行，不论在哪个 section 下。

### 源 G · 用户行为反馈（前端 want 信号）

**机制**：用户在 wiki 前端访问空页面（尚未建立的词条）时，点击"想要此页面"按钮，触发 `POST /api/want`，将该词条**直接插入 queue.md 顶部（P1）**。

**优先级**：高于常规 SCN28-wanted-discover 的 P1（用户明确意图），不受 trail/explore 比例影响。

**说明**：这是将人工浏览意图转化为 butler 任务优先级的闭环机制。若项目前端支持此功能，butler 应在每轮开始前先读取 queue.md 顶部，识别来自用户 want 的条目。

> 各 wiki 实例前端是否支持此功能见各项目 LAW.md 或 local/config.md 说明。

---

## 二、队列系统与选取算法

### 队列优先级

```
P1（高优） > P2（中优）> P3（发现型）
```

### 选取算法（每轮执行一次）

```
0. 快速扫描 queue.md 全文，找所有 "- [ ] P1" 行 → p1_pending
   快速扫描 queue.md 全文，找所有 "- [ ] P2" 行 → p2_pending

1. 若 p1_pending 不为空 → 选第一条 P1
2. 否则若 p2_pending 不为空 → 选第一条 P2
3. 否则若 len(p2_pending) < 5 → 主动补货：
   a. 运行 SCN28-wanted-discover
   b. 去重后写入 queue.md 对应优先级
   c. 运行 HKP62-housekeeping-scan
   d. 若有新条目 → 回到步骤 0
   e. 若均无 → empty_fallback（W0 第七节）
```

---

## 三、corpus_search 验证规则

```bash
python3 wiki/scripts/butler/corpus_search.py "词条名" --max 10
```

| 命中数 | 决策 |
|--------|------|
| ≥ 3 条 | 高质量候选，做 NEW1-create-page |
| 2 条   | 基础候选，做 LNK1-stub |
| 1 条   | 仅做 LNK3-add-alias 或跳过 |
| 0 条   | 跳过（无语料依据） |

---

## 四、候选不足时的强制扩展规则

**禁止在候选数 < batch_n 时直接收手。** 必须按顺序尝试：

1. 运行 SCN28-wanted-discover（扩大至 --top 100）
2. 对已有页面的 broken wikilinks 做 corpus_search
3. 降低命中门槛至 ≥ 1 条（接受 basic 级）
4. **通用概念过滤器**：对纳入的候选做语义判别——
   - 过于宽泛的通用术语（如"计算机"、"算法"、"数学"）→ 不建独立页，改为重定向或合并
   - 标准：该概念在本 wiki 叙事中有**超出通用定义的独特含义**才建页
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

**任何来自自动化工具（SCN28-wanted-discover、频率统计等）的候选，在写入 queue.md 之前，必须经过 SCN6 质量门过滤。** 过滤掉：

- 过短词（≤ 1 字）
- 通用词（"算法"、"模型"等在本 wiki 叙事中无独特含义）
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
**explore** = 运行 SCN28-wanted-discover 找新词条

---

## 七、质量驱动策略

质量分布从 `docs/wiki/pages.json`（`page_utils.get_pages()` 同级）读取，或通过 HKP62-housekeeping-scan 输出的健康报告获取。

| featured+standard 占比 | 策略 | 每轮重心 |
|------------------------|------|---------|
| < 10% | 深度优先 | 60% enrich，40% create |
| 10%–30% | 均衡 | 各 50% |
| > 30% | 广度优先 | 20% enrich，80% create |

---

## 相关

- [W0 管家总则](SKILL_W0_Butler管家总则.md)
- [W2 基因](SKILL_W2_Butler基因.md)
- [W3 质量标准](SKILL_W3_Butler质量标准.md)
- [W10 内务整理](SKILL_W10_Butler内务整理.md)
