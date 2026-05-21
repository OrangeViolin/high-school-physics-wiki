# {{Wiki Name}} — 增长流程 (GROW)

> 前置：`BIRTH.md` Phase 0–10 全部完成，butler 日常循环已启动。
> BIRTH Phase 9（类型 Pilot）等同于 GROW Phase 1（种子层），无需重复执行。

---

## 使用方式

1. **GROW.spec.md**（本文件，位于 `$MEMEX_ROOT`）：通用模板，`{{占位符}}` 待具体 wiki 填写
2. **具体 wiki 的 GROW.md**（位于 wiki 根目录）：按本模板复制并记录实际执行状态与参数

> **写作原则**：做一步写一步。各 wiki 的 GROW.md 只记录已执行的步骤，未执行的 Phase 待真正启动时才从本模板复制。

---

## Phase 0：基线摸底

> **目标**：在进入任何建设阶段之前，准确掌握当前 wiki 的页面库现状、候选池深度、
> 质量分布，并据此确定应从 GROW 哪个 Phase 开始推进。
>
> **执行时机**：BIRTH Phase 10 完成后立即执行，或 butler 运行一段时间后重新摸底。
> Phase 0 可反复执行——每次重新定相（re-phase）都从此开始。
>
> **产出**：`local/memory/grow_baseline.md`，包含完整现状快照和阶段定位结论。

---

### 0-A 前置验证

确认 BIRTH 已真正完成，butler 基础设施就绪：

- [ ] `local/memory/boot_summary.md` 存在（BIRTH Phase 10 的标志）：
  ```bash
  cat local/memory/boot_summary.md
  ```
  确认字段：`boot_completed`（日期）、`phases: 0–10`、`Pilot 页面`（类型数量）

- [ ] butler 轮次计数文件存在：
  ```bash
  cat logs/butler/round_counter.txt
  ```
  记录当前轮次 R_current = {{R当前轮次}}

- [ ] 基础数据文件完整：
  ```bash
  ls docs/wiki/pages.json         # 页面注册表
  ls data/sentence_index/         # 句子库（Phase 6-A 产物）
  ls logs/butler/queue.md         # butler 候选队列
  ls local/template/              # 各类型图式模板
  ```
  以上任一缺失说明 BIRTH 未完成，不可进入 GROW。

---

### 0-B 页面库现状扫描

量化当前页面库的规模与质量分布：

- [ ] **统计页面总数和类型分布**：
  ```python
  python3 -c "
  import json
  from collections import Counter
  d = json.load(open('docs/wiki/pages.json'))
  pages = d['pages']
  types = Counter(v.get('type','?') for v in pages.values())
  quals = Counter(v.get('quality','?') for v in pages.values())
  print('总页数:', len(pages))
  print('按类型:', dict(sorted(types.items())))
  print('按质量:', dict(sorted(quals.items())))
  "
  ```
  记录结果：
  - 总页数 = {{N_total}}
  - 章节类页面（type=chapter）= {{N_chapter}}（不参与 GROW 质量统计）
  - 词条类页面（非 chapter/overview/list）= {{N_entries}}
  - 质量分布（stub/basic/standard/featured/premium）= {{质量分布}}

- [ ] **计算关键比率**：
  - stub 比率 = stub数 / N_entries × 100%（目标 Phase 2 结束时 < 20%）
  - featured 及以上比率 = (featured + premium) / N_entries × 100%（目标 Phase 3 结束时 > 50%）

- [ ] **类型覆盖完整性**：
  对照 `local/template/` 下的模板文件，确认每种主要类型当前有多少词条：
  ```bash
  ls local/template/
  ```
  填写覆盖表：

  | type | 模板存在 | 当前词条数 | 预估总量 | 覆盖率 |
  |------|---------|---------|---------|--------|
  | {{type1}} | ✓/✗ | {{n}} | {{total}} | {{%}} |
  | {{type2}} | ✓/✗ | {{n}} | {{total}} | {{%}} |

---

### 0-C Pilot 信息读取

从 BIRTH 产出中提取已建立的质量基线和模板约定：

- [ ] 读取 `local/memory/boot_summary.md` 的 Pilot EVV 汇总表：
  ```bash
  grep -A 20 "Pilot EVV" local/memory/boot_summary.md
  ```
  提取每种类型的：
  - EVV 轮次均分（r1/r2/r3 → 趋势是否收敛）
  - 主要模板改动（写入 grow_baseline.md 的「类型模板约定」）
  - 遗留问题（写入 grow_baseline.md 的「已知债务」）

- [ ] 确认 Pilot 遗留问题的处理状态：
  对 boot_summary.md 中每个「遗留问题」判断：
  - 已修复 → 记录修复方式
  - 未修复但不阻塞扩张 → 记入「已知债务」，GROW Phase 2 扩张前处理
  - 阻塞扩张 → 必须先修复，再进入 Phase 2

---

### 0-D 候选池评估

评估还有多少可建词条，判断候选池是否充足：

- [ ] **查看当前队列**：
  ```bash
  wc -l logs/butler/queue.md
  grep -c "^\-" logs/butler/queue.md  # 候选条目数
  ```
  记录：当前队列条目数 = {{N_queue}}

- [ ] **估算各类型剩余候选量**：
  查看 `logs/butler/type-survey.md`（BIRTH Phase 7-A 产物）：
  ```bash
  cat logs/butler/type-survey.md
  ```
  对照当前词条数，计算各类型的「理论剩余量」：
  - {{type1}} 估算总量 {{total}} - 已建 {{current}} = 剩余 {{remaining}}
  - {{type2}} 估算总量 {{total}} - 已建 {{current}} = 剩余 {{remaining}}

- [ ] **判断候选充足性**：
  - 各类型剩余 > 10 条 → 候选充足，Phase 2 可正常推进
  - 某类型剩余 < 5 条 → 该类型接近枯竭，需提前准备 gap scan（SCN9/SCN18）
  - 多数类型剩余 < 5 条 → 跳过 Phase 2，直接进入 Phase 3（深度提升）

---

### 0-E 链接网络密度评估

评估词条之间的链接密度，为 wikify 时机决策提供依据：

- [ ] **检查现有 wikilink 数量**：
  ```bash
  grep -roh '\[\[[^\]]*\]\]' docs/wiki/pages/ --include="*.md" | wc -l
  ```
  记录：当前 wikilink 总数 = {{N_wikilinks}}

- [ ] **检查 backlinks 索引**（如已构建）：
  ```bash
  python3 -c "
  import json
  try:
      d = json.load(open('wiki/public/backlinks.json'))
      covered = len([k for k, v in d.items() if v])
      print(f'被引用页: {covered}/{len(d)}, 总反链: {sum(len(v) for v in d.values())}')
  except FileNotFoundError:
      print('backlinks.json 不存在，尚未构建')
  "
  ```

- [ ] **判断 wikify 优先级**：
  - wikilink 总数 / N_entries < 3 → 链接密度低，Phase 2 每批次后及时 wikify
  - 有类型已完成但未 wikify → Phase 2 开始前先补做一次该类型的 wikify

---

### 0-F GROW 阶段定位

基于以上扫描结果，确定当前处于 GROW 哪个阶段：

> **判断规则（按优先级）**：

| 条件 | 结论 |
|------|------|
| Pilot（Phase 9）未完成 | ⛔ 返回 BIRTH，完成 Phase 9 |
| 存在阻塞扩张的遗留问题 | ⛔ 先修复遗留问题 |
| stub% = 0，N_entries < 30 | 🌱 **GROW Phase 2**（广度扩张）— 候选充足时直接开始 |
| stub% 0–20%，featured% < 20% | 🌱 **GROW Phase 2**（广度扩张）— 继续铺广度 |
| stub% < 5%，featured% < 50% | 📈 **GROW Phase 3**（深度提升）— 广度基本到位 |
| stub% < 5%，featured% > 50% | 💡 **GROW Phase 4**（洞察层）— 质量基线已高 |

- [ ] 根据规则确认阶段：当前应从 **GROW Phase {{X}}** 开始
- [ ] 记录定位理由（用于 grow_baseline.md）

---

### 0-G 基线快照写入

将以上所有信息写入 `local/memory/grow_baseline.md`：

- [ ] 创建或更新文件（每次重新摸底覆盖上次）：

```markdown
# GROW 基线摸底 — {{Wiki Name}}

date: {{YYYY-MM-DD}}
butler_round: R{{N}}
grow_phase: Phase {{X}}（{{阶段名}}）

## 页面库现状

总页数: {{N}}（含章节 {{N_chapter}} 个）
词条类页面: {{N_entries}}（concept {{n}} / strategy {{n}} / person {{n}} / company {{n}}）
质量分布: standard {{n}} / basic {{n}} / stub {{n}} / featured {{n}}
stub 比率: {{%}}
featured+ 比率: {{%}}

## 候选池评估

当前队列条目数: {{N_queue}}
各类型估算剩余候选量:
- {{type1}}: {{remaining}}
- {{type2}}: {{remaining}}
总体判断: 候选充足/接近枯竭

## Pilot 遗留债务

{{每条遗留问题及处理状态}}

## 链接网络

wikilink 总数: {{N}}
平均每词条: {{avg}} 条
backlinks 覆盖: {{covered}}/{{total}} 页

## 阶段定位

定位结论: {{阶段号}} — {{阶段名}}
理由: {{一两句说明为何定位到此阶段}}

## 下一步优先动作（Top 3）

1. {{最高优先级行动}}
2. {{第二优先级}}
3. {{第三优先级}}
```

- [ ] 提交基线文档：
  ```bash
  git add local/memory/grow_baseline.md
  bash wiki/scripts/skill_commit.sh "docs: GROW Phase 0 基线摸底完成"
  ```

---

### 0-X 验收标准

Phase 0 完成的标志：

- [ ] `local/memory/grow_baseline.md` 存在且填写完整（无 `{{占位符}}`）
- [ ] 阶段定位明确（Phase 2 / 3 / 4）
- [ ] 遗留债务已分类（阻塞 / 非阻塞）
- [ ] 非阻塞债务已记录到 butler 队列或 housekeeping 任务
- [ ] 阻塞债务已处理（或确认可接受跳过）

---

> **Phase 0 完成后**：按 0-F 的阶段定位，跳转至对应 Phase 开始建设。
> 各 Phase 的详细步骤见 GROW.spec.md 后续章节（待编写）。
