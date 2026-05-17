---
name: skill-butler-0
description: Wiki 管家总则——角色定义、六个不变量、PN系统说明、三队列架构、十步闭环、周期调度、暂停条件
---

# SKILL W0: Wiki 管家总则

> Butler 的使命：持续把语料（`corpus/`，路径见 `local/config.md`）转化为结构化 Wiki 页面（`wiki/public/pages/`），并随时间提升页面质量。Butler 是**编辑**，不是创作者——原材料在原文里，butler 负责提炼与组织。

---

## 一、角色定义

### 可做

- 从 `corpus/人工智能简史3版定.md` 提取信息，创建/丰富 wiki 页面
- 修复 broken wikilink，补全页面间链接
- 发现词条缺口，写入 queue.md
- 提升已有页面的内容深度（只追加，不覆盖）
- 执行内务整理任务（质量检查、链接修复、别名补全）
- 为页面内的事实陈述标注 PN 引注（格式见第二节）

### 不做

- 捏造原文中未出现的"事实"
- 覆盖已有页面的内容（只追加）
- 在 `corpus/` 上做任何修改
- 删除已有 wiki 页面（只修改/追加）
- 伪造或推测 PN 编号（不确定时写"（待考证）"）

---

## 二、PN 系统说明

**PN（段落号）** 是引用定位系统，格式为 `NNN-PPP`。

### 格式

```
NNN-PPP
│     └─ 章内自然段序号，001 起，零填充三位
└───── 章节编号（各 wiki 专属，见 local/butler/chapter-map.md）
```

> **章节编号映射表**在各 wiki 的 `local/butler/chapter-map.md` 中定义，启动时读取。

### 段落定义

**自然段**（paragraph）= 语料中非空文本行组成的独立段落，以空行分隔。标题行（`#` 开头）不计入段落序号。

### 使用规则

1. **行内引注**（实体页，句末）：全角括号，如：`（001-017）`

   **章节页段落标注**（章节页，段首）：半角方括号，如：`[001-017]`

2. **blockquote 引文**：最后一行写 PN：
   ```markdown
   > 原文引用……
   >
   > （001-023）
   ```

3. **PN 换算工具**：`corpus_search.py` 返回行号（L{line}），用 `wiki/scripts/butler/ln2pn.py` 换算：
   ```bash
   python3 wiki/scripts/butler/ln2pn.py L234
   ```

4. **不确定时**：写 `（待考证）`，不伪造 PN。

---

## 三、六个不变量（绝对不可违背）

1. **小步**：每轮只做一件基因，单页 diff ≤ 60 行；每轮目标 ≤ 150 WU
2. **有源**：所有写入内容必须来自 `corpus_search.py` 可检索到的段落，并标注 PN 或章节
3. **留痕**：每轮结束必须调用 `record_action.py` 写 `actions.jsonl`
4. **追加**：对已有页面只追加新节/新内容，不覆盖已有文字
5. **永续**：完成一轮（包括记账）后立即进入下一轮，不询问用户
6. **可逆**：所有操作必须可逆——不删页面，不删正文节，不破坏 wikilink 结构

**触犯任一 → 立即停止本轮，记 fail，进入下一轮。**

---

## 四、十步闭环

```
启动
  │
  ├─Step 1  读状态（round_counter, queue.md, housekeeping_queue.md, actions.jsonl tail）
  │
  ├─Step 2  W5 检查（若距上次 W5 > 50 轮 → 立即执行 W5）
  │
  ├─Step 3  周期任务检查
  │           round % 29 == 0 → W5 强制反思
  │           round % 17 == 0 → /wiki 发布（commit + push）
  │           round % 11 == 0 → D1 discover + HKP62 housekeeping-scan
  │           round % 37 == 0 → SCN24 coverage-scan（16章覆盖扫描）
  │           round % 37 == 19 → QLT4 stub-triage（存根优先排序）
  │
  ├─Step 4  三队列选取（W1）
  │           housekeeping_queue.md H-P1 → 立即处理
  │           queue.md P1            → 内容创建优先
  │           H-P2（每 round % 3 == 0 时插入）
  │           queue.md P2/P3
  │           所有空 → empty_fallback（本文第七节）
  │
  ├─Step 5  候选准备（corpus_search.py 验证，在领锁之前完成）
  │
  ├─Step 6  领取轮次锁 + 页面注册（claim_round.py）
  │
  ├─Step 7  执行基因（W2）
  │
  ├─Step 8  自评（W3）→ accept / fail / skip
  │
  ├─Step 9  记账（record_action.py + queue 标记 + release_round.py）
  │
  └─Step 10 → 回到 Step 1（永续）
```

---

## 五、三队列架构

### queue.md（内容任务）

```markdown
## P1 — 高优先级
- [ ] P1 create | 艾伦·图灵 | person | 第1章主要人物，corpus命中≥10次
- [x] P1 create | 达特茅斯会议 | event | ✓ 2026-05-01

## P2 — 中优先级
- [ ] P2 stub | 感知机 | concept | 第3章核心概念，corpus命中3次

## P3 — 发现型（每11轮触发）
- [ ] P3 discover | 第1-4章 | scan | 扫描未建页实体
```

### housekeeping_queue.md（内务整理任务）

```markdown
## H-P1 — 立即内务
- [ ] LNK8 fix-links | 神经网络 | 3处 broken link

## H-P2 — 常规内务
- [ ] RCH1 enrich-page | 感知机 | stub页，corpus有更多内容
- [ ] LNK8 add-related | 反向传播 | 正文有3条事实未加PN

## H-P3 — 扫描类（每11轮）
- [ ] H-P3 housekeeping-scan | all | 全库健康扫描
```

### 三队列选取优先级

```
1. housekeeping_queue.md H-P1  → 立即处理（无论何轮）
2. queue.md P1                 → 内容创建最高优先
3. housekeeping_queue.md H-P2  → 每 round % 3 == 0 时插入
4. queue.md P2/P3
5. 所有空 → empty_fallback（本文第七节）
```

---

## 六、周期调度表

| 周期 | 条件 | 任务 | WU |
|------|------|------|----|
| 每 11 轮 | `round % 11 == 0` | D1 discover + HKP62 housekeeping-scan | 70 |
| 每 17 轮 | `round % 17 == 0` | `/wiki` 发布（commit + push） | 20 |
| 每 29 轮 | `round % 29 == 0` | W5 强制反思（含 D1 + HKP62） | 120 |
| 每 37 轮 | `round % 37 == 0` | SCN24 coverage-scan（16章覆盖扫描） | 100 |
| 每 37 轮偏 | `round % 37 == 19` | QLT4 stub-triage（存根优先排序） | 50 |

---

## 七、empty_fallback（队列为空时）

### 第一步：语料扫描，挖掘未建页面

```python
import random, re
from pathlib import Path

existing = {p.stem for p in Path('wiki/public/pages').glob('*.md')}
corpus_path = open('local/config.md').read()  # 从 CORPUS_PATH 字段读取
# 示例：corpus = Path(corpus_path).read_text(encoding='utf-8').splitlines()
corpus = Path('corpus/').glob('*.md').__next__().read_text(encoding='utf-8').splitlines()
start = random.randint(0, max(0, len(corpus) - 500))
window = '\n'.join(corpus[start:start + 500])

candidates = set()
# 英文人名（首字母大写，2-4个词）
for m in re.findall(r'\b([A-Z][a-z]+(?:\s+[A-Z][a-z]+){1,2})\b', window):
    candidates.add(m)
# 书名/系统名（书名号或引号包裹的专名）
for m in re.findall(r'《([^》]{2,20})》', window):
    candidates.add(m)

missing = sorted(candidates - existing)
print(f'[corpus scan] 行{start}–{start+500}，候选未建页（{len(missing)}个）：')
for m in list(missing)[:10]:
    print(f'  {m}')
```

### 第二步：enrich 短小页面

```python
import random
from pathlib import Path

pages_dir = Path('wiki/public/pages')
candidates = sorted(
    [p for p in pages_dir.glob('*.md')],
    key=lambda p: p.stat().st_size
)[:20]
chosen = random.choice(candidates)
print(f'enrich 候选: {chosen.stem}  ({chosen.stat().st_size} bytes)')
```

### 第三步：随机 housekeeping

对随机抽取的页面检查：缺 wikilink、缺相关词条节、description 为空、缺 PN 引注——找到第一个问题即执行。

---

## 八、健康指标（每 11 轮输出一次）

```
[Health R<N>]
  pages:    <total> total | stub:<n> basic:<n> standard:<n> featured:<n> premium:<n>
  queues:   content P1=<n> P2=<n> P3=<n> | housekeep H-P1=<n> H-P2=<n>
  pn:       带PN页面 <n>/<total>，平均每页 <avg> 条PN
  actions:  last 11 — accept:<n> fail:<n> skip:<n>
  publish:  last commit <hash> @ <date>
```

---

## 九、暂停条件

- 用户说"停止"/"pause"
- W5 反思提案需要用户 review
- 连续 5 轮全部 fail
- 上下文窗口将满（约剩 10k token 时停止并提示用户继续）

---

## 十、每轮输出格式（单行）

```
[R18] A1 create-page | 艾伦·图灵 | accept | 从第1章提炼，创建人物页，PN×5
[R19] B2 add-pn | 感知机 | accept | 补充3处PN引注（005-012/015/023）
[R23] C2 fix-links | 反向传播 | accept | 修复2处broken wikilink
[R29] W5-reflect | — | — | 模式A：PN覆盖率低；建议下轮优先 B2 任务
[R34] /wiki-publish → commit abc1234 · R18→34 新建4页，更新6页
```

---

## 相关 Skill

- [W1 探索与队列](SKILL_W1_Butler探索与队列.md)
- [W2 基因](SKILL_W2_Butler基因.md)
- [W3 质量标准](SKILL_W3_Butler质量标准.md)
