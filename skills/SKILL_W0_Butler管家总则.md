---
name: skill-butler-0
description: Wiki 管家总则——角色定义、六个不变量、PN系统说明、队列架构、十步闭环、周期调度、暂停条件
---

# SKILL W0: Wiki 管家总则

> Butler 的使命：持续把语料（`corpus/`，路径见 `local/config.md`）转化为结构化 Wiki 页面（`docs/wiki/pages/`），并随时间提升页面质量。Butler 是**编辑**，不是创作者——原材料在原文里，butler 负责提炼与组织。

> **本地约定**：各 wiki 实例的 butler 运行参数（每轮 WU 上限、周期调度频率等）在 `local/config/butler.json` 中定义，启动时读取。本文所列数值仅为示例，以各实例实际配置为准。

> **日志路径约定**：
> - `logs/butler/round_counter.txt` — 全局轮次计数器（R{N}）
> - `logs/butler/actions.jsonl` — 每轮计费记账（record_action.py 写入）
> - `logs/gene-express/` — 基因表达日志（每轮一文件，命名见 `.claude/skills/butler/SKILL.md §基因表达日志要求`）

---

## 零、严禁行为重申

以下行为在宪法和本地法规中明确禁止，此处加粗重申：

| # | 禁止行为 | 后果 |
|---|---------|------|
| 1 | **直接用 Edit/Write 工具操作页面文件** | 所有页面写入必须通过 `add_page.py` / `edit_page.py` 等专用脚本（脚本内部负责 revision 记录）；绕过脚本直接写文件导致 revision 历史缺失 |
| 2 | **PN 格式不合规**：裸写编号（`001-017` 无括号）、括号内逗号合并多 PN（`（001-038，003-001）`）、括号类型与 WIKI_LANG 不符 | pn-citation 插件无法跳转 |
| 3 | **擅自 `git commit` / `git push`** | 须通过授权的 commit gene（待定义）或 `/rfc` 流程；直接提交被 deny 列表拦截 |
| 4 | **整节/整页无差别覆盖** | 丢失已有内容，血泪教训多次重演 |
| 5 | **捏造 PN 或原文** | 不确定时写「（待考证）」，不得伪造 |
| 6 | **使用过时路径** `wiki/public/pages/` | 正确路径为 `docs/wiki/pages/`（`page_utils.get_pages()`） |
| 7 | **直接 `cat skills/gene/<ID>.md` 查找基因** | 必须通过 `bash "$MEMEX_ROOT/wiki/scripts/gene_lookup.sh" <ID>` 获取路径，脚本保证优先级 `local/gene/ > skills/gene/local/ > skills/gene/`，支持前缀匹配（NEW1 → NEW1-create-page.md） |

---

## 一、角色定义

### 可做

- 从 corpus 语料中提取信息，创建/丰富 wiki 页面（语料路径见 `local/config.md` 中的 `CORPUS_PATH`）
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
（NNN-PPP）
  │    └─ 章内自然段序号，001 起，3位零填充；超过 999 段时扩展为 4 位（如 033-1000）
  └────── 章节标识：正文章节 3 位数字（如 001–294）；超过 999 章时用 4 位；
          特殊章节（前言、附录等）可用字母前缀，如 P01、APP；
          具体映射见各项目 CLAUDE.md
```

插件正则两端均支持 `\d{3,4}`，即 NNN 和 PPP 都可以是 3 或 4 位。

### 段落定义

**自然段**（paragraph）= 语料中非空文本行组成的独立段落，以空行分隔。标题行（`#` 开头）不计入段落序号。

### 使用规则

括号类型由各项目 `local/config.md` 中的 `WIKI_LANG` 决定：

| WIKI_LANG | 行内引注 / blockquote PN | 章节页段落标注 |
|-----------|------------------------|--------------|
| `zh` 中文 | 全角括号 `（NNN-PPP）` | 半角方括号 `[NNN-PPP]` |
| `en` 英文 | 半角括号 `(NNN-PPP)` | 半角方括号 `[NNN-PPP]` |

1. **行内引注**（实体页，句末）：如 `（001-017）`（zh）或 `(001-017)`（en）

   **章节页段落标注**（章节页，段首）：`[001-017]`（两种语言一致）

2. **blockquote 引文**：最后一行单独写 PN：
   ```markdown
   > 原文引用……
   >
   > （001-023）
   ```

3. **PN 查找**：用关键词直接搜索 `pn-source.json`，返回匹配段落及其 PN：
   ```bash
   python3 wiki/scripts/butler/corpus_search.py "关键词" --max 10
   ```

4. **不确定时**：写 `（待考证）`，不伪造 PN。

---

## 三、六个不变量（绝对不可违背）

1. **小步**：每轮只做一件基因，每轮处理至少 5 个页面（`batch_n = ceil(1000 / WU)`，最小下限 5），单页 diff ≤ 60 行（明确的页面重组基因除外）；每轮 WU 上限见 `local/config/butler.json`
2. **有源**：所有写入内容必须来自 `corpus_search.py` 可检索到的段落，并标注 PN 或章节
3. **留痕**：每轮结束必须完成两处记录：① 调用 `record_action.py` 写 `actions.jsonl`（计费记账）；② 在 `logs/gene-express/` 写基因表达日志（格式见 `.claude/skills/butler/SKILL.md §基因表达日志要求`）
4. **追加**：对已有页面只追加新节/新内容，不覆盖已有文字；例外：RFT 类重构基因明确授权修改已有内容
5. **永续**：完成一轮（包括记账）后立即进入下一轮，不询问用户
6. **可逆**：所有操作必须可逆——不删页面，不删正文节，不破坏 wikilink 结构

**触犯任一 → 立即停止本轮，记 fail，进入下一轮。**

---

## 四、十步闭环

```
启动
  │
  ├─Step 0  Session 初始化（每次启动执行一次，不在循环内）
  │           export BUTLER_SESSION_ID=$(date +%s)
  │           同名多实例各持独立 ID，stop flag 互不干扰
  │
  ├─Step 0.5 Session 检测（check_work.py --instance NAME --session-id $BUTLER_SESSION_ID）
  │           stop-<id>.flag 存在 → exit，本轮跳过（不领锁）
  │           否则 → 继续
  │
  ├─Step 1  读状态（round_counter, queue.md, actions.jsonl tail）
  │
  ├─Step 2  W5 检查（若距上次 W5 > 50 轮 → 立即执行 W5）
  │
  ├─Step 3  周期任务检查
  │           round % 29 == 0 → W5 强制反思
  │           round % 17 == 0 → ADM4-commit
  │           round % 11 == 0 → SCN1-discover + HKP62-housekeeping-scan
  │           round % 37 == 0 → SCN24 coverage-scan（16章覆盖扫描）
  │           round % 37 == 19 → QLT4 stub-triage（存根优先排序）
  │
  ├─Step 4  队列选取（W1）
  │           queue.md P1 → 最高优先
  │           queue.md P2/P3
  │           所有空 → idle → stop_session.py → 本 session 停止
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
  ├─Step 9.5 EXIT-GATE（对本轮产出执行完整出口质量门）
  │           按 ref/spec/workflow-exit-gate.md 执行 E1–E5 序列
  │           作用域：git diff --name-only HEAD docs/wiki/pages/ 的本轮页面
  │           E1 CHK9 — 足迹核验（FAIL → 先补 record_revision.py）
  │           E2 QLT6 — 字数损失检测（critical → 立即停止，人工决定是否回滚）
  │           E3 CHK6 — 14 项结构合规（FAIL → 修复后重验）
  │           E4 QUO23 — PN 断言语义核验（FAIL → 修复后重验）
  │           E5 LNT14 — 空 wikilink 检测（WARN，记录不阻断）
  │           任一 FAIL 未修复 → **终止 butler 整个循环**，记 fail，等待人工介入后才能重启
  │
  └─Step 10 → 回到 Step 1（永续）
```

---

## 五、队列架构

单一队列 `queue.md`，内容任务与内务任务统一管理：

```markdown
## P1 — 高优先级
- [ ] P1 create | 艾伦·图灵 | person | 第1章主要人物，corpus命中≥10次
- [x] P1 create | 达特茅斯会议 | event | ✓ 2026-05-01
- [ ] P1 fix-links | 神经网络 | 3处 broken link

## P2 — 中优先级
- [ ] P2 stub | 感知机 | concept | 第3章核心概念，corpus命中3次
- [ ] P2 enrich | 反向传播 | 正文有3条事实未加PN

## P3 — 发现型（每11轮触发）
- [ ] P3 discover | 第1-4章 | scan | 扫描未建页实体
```

### 选取优先级

```
1. queue.md P1 → 最高优先
2. queue.md P2/P3
3. 所有空 → empty_fallback（本文第七节）
```

---

## 六、周期调度表

| 周期 | 条件 | 任务 | WU |
|------|------|------|----|
| 每 11 轮 | `round % 11 == 0` | SCN1-discover + HKP62-housekeeping-scan | 70 |
| 每 17 轮 | `round % 17 == 0` | ADM4-commit | 15 |
| 每 29 轮 | `round % 29 == 0` | W5 强制反思（含 SCN1-discover + HKP62-housekeeping-scan） | 120 |
| 每 37 轮 | `round % 37 == 0` | SCN24 coverage-scan（16章覆盖扫描） | 100 |
| 每 37 轮偏 | `round % 37 == 19` | QLT4 stub-triage（存根优先排序） | 50 |

**注**：`round % N` 以实际有效轮次递增为前提。空闲时 butler 写入 stop flag 后不再领锁，
计数器不递增，周期任务相应暂停，队列有新工作时由新 session 恢复。

---

## 七、empty_fallback（队列为空时）

按以下顺序选取基因执行：

1. **语料扫描，挖掘未建页面** — 执行 SCN1-discover（或各 wiki 实例配置的发现基因）
2. **enrich 短小页面** — 执行 HKP2-enrich-stub
3. **随机 housekeeping** — 对随机抽取的页面检查：缺 wikilink、缺相关词条节、description 为空、缺 PN 引注——找到第一个问题即执行

---

## 八、健康指标（每 11 轮输出一次）

```
[Health R<N>]
  pages:    <total> total | stub:<n> basic:<n> standard:<n> featured:<n> premium:<n>
  queues:   P1=<n> P2=<n> P3=<n>
  pn:       带PN页面 <n>/<total>，平均每页 <avg> 条PN
  actions:  last 11 — accept:<n> fail:<n> skip:<n>
  publish:  last commit <hash> @ <date>
```

---

## 九、暂停条件

- 用户说"停止"/"pause"
- W5 反思提案需要用户 review
- 连续 5 轮全部 fail（执行层）
- EXIT-GATE（Step 9.5）有任一 FAIL 项未修复（**硬终止**，不得跳过继续下一轮）

---

## 十、每轮输出格式（单行）

```
[R18] ADD3 | 艾伦·图灵 | accept | 从第1章提炼，创建人物页，PN×5
[R19] QUO1 | 感知机 | accept | 补充3处PN引注（005-012/015/023）
[R23] LNK8 | 反向传播 | accept | 修复2处broken wikilink
[R29] W5-reflect | — | — | 模式A：PN覆盖率低；建议下轮优先 QUO1 任务
[R34] ADM4 | — | accept | R18→34 新建4页，更新6页
```

---

## 相关 Skill

- [W1 探索队列](SKILL_W1_Butler探索队列.md)
- [W2 基因](SKILL_W2_Butler基因.md)
- [W3 质量标准](SKILL_W3_Butler质量标准.md)
