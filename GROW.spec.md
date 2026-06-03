# {{Wiki Name}} — 增长流程 (GROW)

> 前置：`BIRTH.md` Phase 0–10 全部完成，butler 日常循环已启动。
> BIRTH Phase 9（类型 Pilot）等同于 GROW Phase 1（种子层），无需重复执行。
>
> **参考文献**：`$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md`
> 本文档的分阶段策略、螺旋生长模型、Gene 库阶段映射和每轮质量门均源于此文件。
> 执行前建议先读该文件，理解各决策背后的跨 wiki 数据依据。

---

## 使用方式

1. **GROW.spec.md**（本文件，位于 `$MEMEX_ROOT`）：通用模板，`{{占位符}}` 待具体 wiki 填写
2. **具体 wiki 的 GROW.md**（位于 wiki 根目录）：按本模板复制并记录实际执行状态与参数

> **写作原则**：做一步写一步。各 wiki 的 GROW.md 只记录已执行的步骤，未执行的 Phase 待真正启动时才从本模板复制。

---

## grow_state.json — Phase 2 显式状态机

> Phase 2 是三层嵌套循环（外层 Phase 2.N、中层类型轮次、内层单轮 butler），控制状态以机读 JSON 文件存储，避免 butler 每轮扫描历史日志重建上下文。
>
> **权威设计文档**：`$MEMEX_ROOT/ref/spec/grow-state-machine.md`
> 本节为摘要，字段语义、决策算法、状态转移规则、Reconciliation、不变式断言均以该文件为准。

**文件路径**：`<wiki根目录>/local/state/grow_state.json`

**初始化模板**（见 `$MEMEX_ROOT/templates/grow_state.template.json`）：

```json
{
  "schema_version": 1,
  "wiki": "{{wiki-name}}",
  "grow_phase": "2.1",
  "phase2_iteration": 1,
  "phase2_closed": false,

  "current_type": "{{第一个扩张类型}}",
  "type_queue": ["{{type2}}", "{{type3}}"],
  "closed_types": [],

  "counters": {
    "current_round": 0,
    "type_round": 0,
    "rounds_since_last_evv5": 0,
    "rounds_since_last_discover": 0,
    "discover_streak_low": 0
  },

  "thresholds": {
    "evv5_interval": 10,
    "discover_queue_threshold": 10,
    "discover_periodic_interval": 10,
    "type_close_streak": 3,
    "type_close_new_candidate_min": 3
  },

  "pending_new_types": [],
  "last_updated_round": 0
}
```

**字段速查**（完整语义见 `grow-state-machine.md §1.2`）：

| 字段 | 说明 |
|------|------|
| `grow_phase` | 字符串，当前子阶段（`"2.1"` / `"2.2"` / `"3"` / `"5"` / `"6-0"` … `"6-Z"` / `"mature"`）；Phase 5 起但状态与 `butler.json.grow_phase` 同步：在 Phase 5/6/10 的 state 写入中更新 `butler.json.grow_phase`，在 Phase 7/8/9 中但状态保持 `"mature"` |
| `current_type` | 正在扩张的类型；仅 2.N-Z 处理期间为 `null` |
| `counters.discover_streak_low` | 连续 discover 低产轮次数，达 `type_close_streak` 时触发类型关闭 |
| `counters.rounds_since_last_evv5` | 距上次 EVV5 轮数；**类型切换时重置为 0** |
| `thresholds.discover_periodic_interval` | 定期 discover 间隔（默认 10），与队列低水位触发互为补充 |
| `pending_new_types` | 2.N-Z-B 总结写入；非空 → 必须启动 Phase 2.N+1 |
| `last_updated_round` | 最后写入轮次，用于检测 state 是否与日志同步 |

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
  - featured 及以上比率 = (featured + premium) / N_entries × 100%（不做硬性目标，取搜索热度前 5% 设为 featured）

- [ ] **确认质量分布上限（硬性约束，任何升档操作前必须检查）**：

  | 质量档 | 占词条总数上限 | 说明 |
  |--------|----------------|------|
  | premium | **5%** | 搜索热度前 5%，旗舰展示 |
  | featured | **5%** | 搜索热度 5–10% |
  | featured+premium 合计 | **10%** | — |
  | standard | 30–60% | 主体内容 |
  | basic | < 30% | — |
  | stub | < 20% | — |

  超出上限时，升档操作应被基因层 pre-flight 拒绝，不进入编辑流程。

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

- [ ] **确认 type 标签映射完整**：
  对照 `docs/wiki/local/config/types.js` 中的 `TYPE_LABELS`，确认 `docs/wiki/pages.json` 中出现的每个 type 均有对应语言标签（按 `WIKI_LANG` 决定语言）。缺失的立即补录，否则页面底部类型标签将显示为空白。
  ```bash
  # 列出 pages.json 中所有出现的 type
  python3 -c "
  import json
  d = json.load(open('docs/wiki/pages.json'))
  types = sorted(set(v.get('type','?') for v in d['pages'].values()))
  print(types)
  "
  # 对比 local/config/types.js 中已注册的 TYPE_LABELS key
  grep -oP "(?<=  )\w+(?=:)" docs/wiki/local/config/types.js
  ```
  不在 `TYPE_LABELS` 中的 type → 立即在 `docs/wiki/local/config/types.js` 补录：
  ```js
  // WIKI_LANG = zh
  typeName: '中文标签',
  // WIKI_LANG = en
  typeName: 'English Label',
  ```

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

评估还有多少可通过 NEW1 建词条，判断候选池是否充足：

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
      d = json.load(open('docs/wiki/backlinks.json'))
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
| Pilot（Phase 9）未完成，且 BIRTH Phase 9 从未执行 | 🌱 **GROW Phase 1**（种子层）— 执行 1-E 完整建设 |
| Pilot（Phase 9）未完成，BIRTH Phase 9 正在进行中 | ⛔ 返回 BIRTH，完成 Phase 9 后重新做 Phase 0 |
| Pilot（Phase 9）已完成，存在阻塞扩张的遗留问题 | ⛔ 先修复遗留问题，修复完成后重新做 Phase 0 |
| Pilot 已完成，stub% = 0，N_entries < 80 | 🌱 **GROW Phase 2**（广度扩张）— 候选充足时直接开始 |
| Pilot 已完成，stub% 0–20% | 🌱 **GROW Phase 2**（广度扩张）— 继续铺广度 |
| Pilot 已完成，stub% < 5% | 📈 **GROW Phase 3**（深度提升）— 广度基本到位 |
| Pilot 已完成，stub% < 5% 且词条数 > 300 | 💡 **GROW Phase 4**（洞察层）— 基线已高 |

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
词条类页面: {{N_entries}}（{{type1}} {{n}} / {{type2}} {{n}} / {{type3}} {{n}} / …）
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

---

## Phase 1：种子层（Seed，R1–R50）

> **对应关系**：BIRTH Phase 9（类型 Pilot）即为 Phase 1 的执行体。
> 已完成 BIRTH Phase 9 的 wiki **不重新执行**，只做核验（1-A / 1-B / 1-C）和补建（1-D）。
> 未做过类型 Pilot 的 wiki（如直接从 BIRTH Phase 8 跳入 GROW）需完整执行 1-E。
>
> **目标**：每个主要类型有 2–5 个 standard 质量词条作为质量基线，图式模板稳定，
> 首批纠错 gene 归档，可支撑 Phase 2 批量建设。
>
> **广度:深度 = 0:10**（先立质量标尺，不铺面）。
> 参考 `$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md §Phase 1`。

---

### 1-A 读取 Pilot 产出

从 BIRTH Phase 9 / `local/memory/boot_summary.md` 提取种子层完成状态：

- [ ] 确认 `boot_summary.md` 包含 Pilot EVV 汇总：
  ```bash
  grep -A 20 "Pilot EVV" local/memory/boot_summary.md
  ```
  提取并记录（填入 `grow_baseline.md` 如未填写）：

  | 类型 | Pilot 页数 | EVV 均分（最终轮）| 模板稳定 | 遗留问题 |
  |------|----------|----------------|---------|---------|
  | {{type1}} | {{n}} | {{score}} | ✓/✗ | {{问题}} |
  | {{type2}} | {{n}} | {{score}} | ✓/✗ | {{问题}} |

- [ ] 确认每种已 Pilot 类型满足种子层最低标准：
  - Pilot 页数 ≥ 2（至少有对比参照）
  - EVV 最终轮均分 ≥ 75（低于此值说明语料不足或模板有问题，不可进入 Phase 2）
  - 模板经 ≥ 2 轮 EVV 后无结构性变动（template frozen）

  > 若某类型 EVV 均分 < 75 → 该类型不进入 Phase 2 批量建设，先定位根因：
  > 语料不足（接受现状，Phase 2 筛候选）/ 模板问题（修模板后再跑 1 轮 EVV）。

---

### 1-B 确认图式模板

每种已 Pilot 类型必须有对应图式模板文件，且内容已根据 EVV 反馈稳定：

- [ ] 列出 `local/template/` 下已有模板：
  ```bash
  ls local/template/
  ```
  确认每个主要类型均有 `{type}-schema.md`，且文件内容反映了 EVV 最终轮的模板约定。

- [ ] 对每个模板文件确认以下内容存在：
  - `## frontmatter 字段`（含必填/可选标注）
  - `## 标准节结构`（列出各 `## 节名`，注明必选/可选）
  - `## 写作约束`（篇幅上限、引文密度、wikilink 要求等）
  - `## 质量评分标准`（本类型的 EVV 评分维度，从 EVV6 日志提取）

  > 若模板缺失上述任一部分 → 补全后再进入 Phase 2，Phase 2 批量建设的质量一致性依赖于此。

- [ ] 识别 **type-survey 中有但尚无模板的类型**（新类型）：
  ```bash
  grep -E "^###|估算数量" logs/butler/type-survey.md 2>/dev/null
  ```
  对照 `local/template/`，列出：新类型 = {{type-A, type-B, …}}。
  新类型在 Phase 2.1-A 开始时优先建立 Mini-Pilot（2–3 页 + 1 轮 EVV5）。

---

### 1-C 确认首批纠错 Gene 归档

种子层的核心产出之一是从 Pilot 错误中提炼的纠错 gene。按纠错 gene 演化机制：

> 发现批量错误 → 写 gene → 批量修复存量 → gene 归档 → 下轮 W4 加入检查
> （详见 `$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md §纠错 gene 演化机制`）

- [ ] 检查是否有 EVV 日志记录的错误模式已转化为 gene 文件：
  ```bash
  ls local/gene/ 2>/dev/null || echo "local/gene/ 不存在"
  ls ref/spec/ | grep -i "rule\|lint\|fix\|error" 2>/dev/null || true
  ```

- [ ] 对照 EVV6 各类型日志，列出已知批量错误模式：

  | 错误模式 | 来源类型 | 已有 gene/规则 | 待归档 |
  |---------|---------|-------------|--------|
  | {{错误描述}} | {{type}} | ✓/✗ | {{file}} |

  > 常见种子层错误（参考其他 wiki 数据）：
  > - wikilink 系统性缺失（某类型全部词条均无内链）
  > - PN 引注格式不一致（括号类型/多PN合并/段落号偏移）
  > - AI 链式破折号表达（各 wiki 普遍）
  > - 标题含 wikilink（`## [[...]]` 非法，批量出现时需 gene 修复）

- [ ] 每个已识别的批量错误模式，确认处理路径之一：
  a. 已有 gene → 记录 gene 编号
  b. 已有 `ref/spec/` 规则文件 → 记录文件路径
  c. 未归档 → 在 Phase 2 开始前写入 `local/gene/` 或提 RFC

---

### 1-D 处理新类型（如有）

若 1-B 发现 type-survey 中存在未 Pilot 的类型（event / index / place 等）：

- [ ] 对每个新类型，在 Phase 2.1-A 开始时执行 **Mini-Pilot**（不阻塞 Phase 1 验收）：
  1. 参考现有最相似类型的模板，起草新类型 `{type}-schema.md`
  2. 使用 NEW1 建 2–3 个代表性词条（手选语料最丰富的候选）
  3. 执行 1 轮 EVV5（schema 反思）
  4. 根据 EVV5 结论更新模板，记录本类型质量上限
  5. 若均分 ≥ 75 → 模板可用，可进入 Phase 2 批量建设
  6. 若均分 < 75 → 分析根因（通常是语料稀薄），决定是否纳入 Phase 2

- [ ] 记录新类型 Mini-Pilot 计划（写入 wiki 的 GROW.md Phase 2.1-A 节）：
  - 新类型：{{type-A}}，计划使用 NEW1 建 {{n}} 页，计划 EVV5 轮次
  - 语料来源：{{corpus_search 关键词}}

---

### 1-E 完整执行种子层（BIRTH Phase 9 未做时）

> 仅当 wiki 未执行 BIRTH Phase 9 时需要此节。已完成 BIRTH Phase 9 的 wiki 跳过。

- [ ] 对每个主要类型（按 type-survey.md 优先级顺序）执行：
  1. `SCN27-type-pilot-build`：手选 3 个代表性候选，使用 NEW1 建 stub
  2. `RCH2-enrich-grade`：逐页 enrich 至 standard
  3. `EVV5-type-pilot-reflect`：第 1 轮 schema 反思，更新模板
  4. 使用 NEW1 再建 3 页 → 再跑 EVV5 → 使用 NEW1 再建 3 页 → `EVV6-type-template-meta-reflect`
  5. 均分 ≥ 75 且模板无结构变动 → 本类型种子层完成
- [ ] 所有主要类型完成后执行 Phase 9 EXIT-GATE（见 `BIRTH.spec.md §9-X`）
- [ ] 完成后在 GROW.md 补写 Phase 1 记录（等同于 BIRTH Phase 9 记录）
- [ ] **为 Pilot 阶段引入的所有 type 完善 TYPE_LABELS**：
  参照 Phase 0-B 的检查方法，确认所有新增 type 均已在 `docs/wiki/local/config/types.js` 中注册语言标签（按 `WIKI_LANG`：zh → 中文，en → English）。

---

### 1-X 退出条件

Phase 1 完成的标志（全部满足方可进入 Phase 2）：

- [ ] 所有主要类型各有 ≥ 2 个 standard 页面作为质量基准
- [ ] 每种类型有稳定的 `local/template/{type}-schema.md`（EVV 后无结构变动）
- [ ] `local/memory/boot_summary.md` 或 GROW.md 中记录了各类型 EVV 均分基线
- [ ] 所有 Pilot 遗留的批量错误模式已分类（已归档 gene / 已记录待处理 / 已确认可接受）
- [ ] `grow_baseline.md` 已填写 Phase 1 完成状态（通常在 Phase 0 已完成）
- [ ] 新类型（如有）的 Mini-Pilot 计划已写入 GROW.md Phase 2.1-A

> **关键判断**：若某类型语料本身稀薄（Pilot 后候选池已基本见底），
> 无需强行凑够页数；在 1-A 确认均分 ≥ 75 且模板稳定后即可视为该类型种子层完成，
> 直接进入 Phase 2 扩张其他类型。候选耗尽的判断规则在 Phase 2.1-B 中定义。

---

> **Phase 1 完成后**：进入 Phase 2（广度扩张）。
> Phase 2 的第一步是处理新类型 Mini-Pilot（如有），再开始按类型批量建设。

---

## Phase 2：广度扩张（Phase 2.1 起）（Expansion，R~50–500）

> **分桶结构检查**（Phase 启动时执行一次，`LNT16`）：
> `python3 wiki/scripts/lint_bucket_structure.py --fix`
>
> **目标**：按类型顺序逐一扩张，每种类型的主要候选耗尽后再推进下一种，
> 最终 stub% < 20%，主要类型覆盖率 > 60%。
>
> **广度:深度 = 7:3**。建页为主，每类完成后立即提质一批，不让 stub 积压。
> 参考 `$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md §Phase 2` 和 `§每轮质量门`。

> **执行顺序**（Phase 2 启动后严格按序）：
> 1. **2.1-0** 基本配置（WU quota、butler.json、state 初始化）
> 2. **2.1-Showcase** 首批精品样板奠基（NEW36，每类型 2 页，按 corpus 频率选）—— *Phase 2 起步唯一一次，强制先于扩张*
> 3. **2.1-A** 新类型 Mini-Pilot（如有未做模板的新类型）
> 4. **2.1-B** 类型扩张主循环
> 5. **2.1-C / D / E** 每轮 EXIT-GATE / 日志 / 类型完成 wikify

---

### 2.1-0 基本配置（Phase 2 开始前一次性执行）

在进入批量建设前，与用户确认每轮工作量上限，写入 `local/config/butler.json`。

#### 2.1-0-A 展示常用任务 WU 参考表

向用户打印以下参考值（来源：`$MEMEX_ROOT/skills/SKILL_W2_Butler基因表达.md §WU计费概览`）：

| 任务类型 | 代表 gene | WU | 说明 |
|---------|----------|-----|------|
| 新建词条（standard 档）| NEW1-create-page | **100** | 包含 corpus_search + 写作 + frontmatter |
| 质量提升（basic→standard）| RCH2-enrich-grade | **50** | 补引文 + 扩散文 |
| 发现候选 | SCN28-wanted-discover | **30** | 扫描红链 + LLM 候选发现 |
| wikilink 注入（单页）| BLK3-wikilink-pass | **50** | 全页 plain text → `[[...]]` |
| schema 反思 | EVV5-type-pilot-reflect | **80** | 扫描全类型 + 输出反思报告 |
| frontmatter 字段补全 | FLD1-update-description | **5** | 单字段批量写入 |
| 格式修复（PN/wikilink）| FIX10/FIX11 | **2–10** | 逐条修复 |

**典型轮次 WU 消耗**：

| 轮次模式 | 包含操作 | 预估 WU |
|---------|---------|---------|
| 轻量轮 | 5 页 NEW1 新建 | ~500–650 |
| 标准轮 | 3 页 NEW1 新建 + 2 页 enrich | ~400–500 |
| 重型轮 | 5 页 NEW1 新建 | ~500–600 |
| 发现轮 | discover + 队列整理 | ~50–80 |
| wikify 轮 | 10 页 wikilink pass | ~200–300 |

#### 2.1-0-B 与用户确认 WU quota

询问用户：

```
每轮 WU 上限建议设为多少？

  推荐选项：
  A — 500 WU/轮（5 页 NEW1，适合稳健推进）
  B — 800 WU/轮（混合轮，速度更快）
  C — 1000 WU/轮（批量建设模式，适合集中建站期）
  D — 自定义

  说明：WU 上限只是软约束，butler 在单轮内不会因为 WU 超限而中断；
  超限时 W3 自评会记录超支，下轮优先选轻量任务补偿。
```

用户确认后，记录：`wu_quota_per_round = {{N}}`

#### 2.1-0-C 写入 butler.json

在现有 `local/config/butler.json` 中追加 `wu_quota_per_round` 字段：

```json
{
  "corpus_file": "...",
  "chapter_pattern": "...",
  "wu_quota_per_round": {{N}},
  "grow_phase": 2
}
```

> `grow_phase` 字段供 butler 和 /grow skill 读取当前阶段，无需每次重新做 Phase 0 摸底。

- [ ] 确认字段已写入且 JSON 合法：
  ```bash
  python3 -c "import json; print(json.load(open('local/config/butler.json')))"
  ```
- [ ] 提交配置变更：
  ```bash
  git add local/config/butler.json
  bash wiki/scripts/skill_commit.sh "config: Phase 2 WU quota 配置（{{N}} WU/轮）"
  ```

---

### 2.1-Showcase 首批精品样板奠基（强制，Phase 2 起步唯一一次）

> **目标**：在 Phase 2 大规模扩张前，先用 `NEW36-seed-showcase-build` 打造一轮跨类型精品样板，作为后续 2.1-B 批量建页的质量基线与模板溯源。
>
> **执行时机**：Phase 2 启动、2.1-0 配置完成后立即执行；必须先于 2.1-A Mini-Pilot 与 2.1-B 类型扩张。
> **方法论依据**：`skills/gene/summary/premium-seed-pages.md`

#### 选页规则

- **每种 LAW.md §四 列出的核心类型选 2 页**（共 6–10 页，按 wiki 实际类型数）
- **选页判据：原文出现频率最高**——对每种类型的候选实体跑：
  ```bash
  WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/butler/corpus_search.py" "<候选实体>" --max 20
  ```
  取命中段落数最高的两个实体（同类型已有 `quality: featured` 页则跳过，避免重复打磨）
- **跨样板互引**：本轮 6–10 页之间必须 seealso 互引，被引 ≥ 2，避免孤岛

#### 执行流程

- [ ] 1. 读 `LAW.md` §四 列表，列出核心类型（一般 3–5 种）
- [ ] 2. 对每种类型跑 corpus_search，记录每个候选实体的命中段数，取 Top 2，写入本轮日志「选页表」：

  | 类型 | 候选实体 | corpus 命中段数 | 入选 | 主要 PN 源 |
  |------|---------|----------------|------|-----------|
  | person | ... | ... | ✅/❌ | ... |

- [ ] 3. 按 `NEW36-seed-showcase-build` 八要素逐页建页，每页满足：
  - frontmatter 完整含 `quality: featured`
  - 开篇导语 ≥3 个 wikilink
  - H2 章节 3–6 个（按类型骨架，见 NEW36）
  - blockquote 原著引文 ≥2 处带 PN
  - 至少 1 处结构化元素（表格/列表/::: image）
  - 章尾 seealso 引向其他样板
- [ ] 4. **每 5 页一次 EVV5 反思**（`EVV5-type-pilot-reflect`）
- [ ] 5. 全部建完后**一次 EVV6 元反思**（`EVV6-type-template-meta-reflect`）固化 `local/template/{type}-schema.md`

#### EXIT-GATE（必做）

- [ ] 6–10 页全部 `quality: featured`，八要素自检表行行 ✓
- [ ] 互引图无孤岛（每页被引 ≥2）
- [ ] EVV5 至少 1 次、EVV6 1 次，反思日志已写入
- [ ] 已固化至少 N–1 个类型模板（N = 核心类型数）

未通过任一项 → 不得进入 2.1-A / 2.1-B，补做到满足。

#### 日志与提交

- 日志路径：`logs/grow/SHOWCASE-r{N}.md`（N 取当前 round，见 state.counters.current_round）
- 计入 `phase2_iteration = 1` 的首轮，state 中标注 `showcase_done: true`
- 单页或每 2–3 页提交一次：
  ```bash
  bash wiki/scripts/wiki_commit.sh "wiki: showcase {{slug-list}} (NEW36, phase2 奠基)"
  ```

---

### 2.1-A 新类型 Mini-Pilot（如有）

若 Phase 1 发现了尚无模板的新类型（type-survey 中有但未 Pilot）：

**对每个新类型，在扩张该类型前执行 Mini-Pilot（2–3 页 + 1 轮 EVV5）**：

- [ ] 参考最相近类型的 `*-schema.md`，起草 `local/template/{type}-schema.md`
- [ ] 手选 2–3 个语料最丰富的候选，使用 NEW1 建页至 standard（走完整写作流程）
- [ ] 执行 EVV5：扫描这 2–3 页，识别系统性问题，更新模板
- [ ] 均分 ≥ 75 → 模板可用，**将该类型加入 2.1-B 串行扩张队列，后续使用 NEW1 建页全部走 2.1-B 标准流程**
- [ ] 均分 < 75 → 分析根因后决定是否继续（接受 stub 档 / 暂不纳入 Phase 2 / 补语料后重测）

> Mini-Pilot 同样须执行每轮 EXIT-GATE（见 §2.1-C），并写入日志（见 §2.1-D）。
> Mini-Pilot 的 2–3 页计入 2.1-B 的建页总数，无需另行统计。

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
    "showcase_done": False,  # 2.1-Showcase 完成后置 True；未完成不得进入 2.1-A/B
    "current_type": "{{第一个扩张类型}}",
    "type_queue": ["{{type1}}", "{{type2}}", "{{type3}}"],  # 按 2.1-B 确认的顺序
    "closed_types": [  # Pilot 已饱和类型（如 strategy）若存在，预登记到此列表
    ],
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
      "discover_periodic_interval": 10,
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

---

### 2.1-B 类型扩张顺序

类型扩张采用**串行模式**：一种类型的主要候选耗尽后，再开始下一种。不同类型不混合建页。

**顺序由以下原则决定（在具体 wiki 的 GROW.md 中记录实际顺序）**：

1. **新类型优先**：Mini-Pilot 未做的类型先做，建立质量基准后再批量
2. **基础实体在前**：对其他类型有高引用价值的类型先建（概念 > 人物 > 公司 > 事件）
3. **候选充足优先**：剩余候选 < 5 条的类型跳到队列末尾，避免强行扩张枯竭类型

**候选耗尽判断**：

> 当某类型连续 3 轮 discover 发现的新候选 < 3 条时，判定该类型候选基本耗尽，
> 停止扩张，转入下一类型。不要强行凑数。
> 耗尽后的类型在 GROW.md 中标记「候选耗尽，已关闭」。

**discover 轮次调度规则**：

> discover 本身消耗一个完整轮次（`SCN28-wanted-discover`，约 30–50 WU），
> 应在以下时机主动安排，而非等候选池见底才发现：
>
> - **触发条件 A**：当前类型队列有效候选 < 10 条（近三轮建页速率下此数量约够 5 轮）
> - **触发条件 B**：每完成 10 轮建页轮次（定期刷新），不论候选是否充足
>
> discover 轮次同样须写日志（格式同 2.1-D），EXIT-GATE 只需执行 G4（记录完整性），
> 跳过 G1/G2/G3/G5（本轮无 NEW1 新建/修改页）。

**EVV5 周期检查节奏**：每完成 10 轮建页轮次，安排一次 EVV5（`EVV5-type-pilot-reflect`，约 80 WU）。

> - 对当前正在扩张的类型执行：扫描该类型全部已建页面，反思模板是否需要调整
> - EXIT-GATE：仅执行 G4（记录完整性），跳过 G1/G2/G3/G5（本轮无 NEW1 新建/修改页）
> - **若发现结构性问题**（某节约束不清、字段普遍缺失等）→ 更新 `local/template/{type}-schema.md`，对存量页执行 backfill，写 RFC
> - **若无结构变动** → 日志记录「模板稳定，无需更新」，继续建页节奏
> - EVV5 轮次写日志（格式同 2.1-D，`gene: EVV5`，`type: 当前类型`）
>
> EVV5 与 discover 可合并为同一轮（约 110–130 WU），避免两个轻量轮占据两个日志。

---

### 2.1-B-pre · 每轮 pre-flight check（强制，每轮第一步）

> **每句有据**：本轮建页时须遵守"每句有据"铁律——正文每一句断言必须来自 corpus_search 命中段落，逐句标注 PN，禁止以训练数据常识替代原文依据（详见 NEW1-create-page.md Step 3）。

butler 启动每一轮前，必须先读 state，决定本轮任务类型，再执行任何操作。

> **本轮公告**：**R{{round}} — Phase 2 — {{gene}} — {{type}} — 5 页**
>
> 每轮启动时在日志 frontmatter 的 `round` 字段声明当前轮次号，确保各 phase 的 round 编号始终可追踪。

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

同时检查 state 与 pages.json 一致性（reconciliation，完整规则见 `grow-state-machine.md §7`）：
```python
import json
from collections import Counter
s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}

actual_types = set(v['type'] for v in entries.values())
known_types = (
    set(s['type_queue'])
    | ({s['current_type']} if s['current_type'] else set())
    | {e['type'] for e in s['closed_types']}
)
untracked = actual_types - known_types
missing   = known_types - actual_types
if untracked:
    print(f"WARN: pages.json 中有 state 未跟踪的类型: {untracked}")
if missing:
    print(f"WARN: state 中有 pages.json 无对应页面的类型: {missing}")
# current_type 页数核验
if s['current_type']:
    actual_count = Counter(v['type'] for v in entries.values()).get(s['current_type'], 0)
    for entry in s['closed_types']:
        if entry['type'] == s['current_type'] and entry['final_count'] != actual_count:
            print(f"WARN: state reconciled — {s['current_type']} "
                  f"final_count {entry['final_count']} → {actual_count}")
            entry['final_count'] = actual_count
```

**第二步：null-guard**

```python
if s['current_type'] is None:
    # 类型队列已空，进入 Phase 2.N-Z 处理流程，本轮停止决策
    raise SystemExit("current_type is None → 执行 2.N-Z 总结流程")
```

**第三步：决定本轮任务类型**（按优先级，第一个命中即决定；完整算法见 `grow-state-machine.md §3`）

| 优先级 | 条件 | 本轮 gene |
|--------|------|---------|
| 1a | `rounds_since_last_evv5 >= evv5_interval` 且 `rounds_since_last_discover >= discover_periodic_interval` | `EVV5+SCN28`（两者同时到期，合并执行）|
| 1b | `rounds_since_last_evv5 >= evv5_interval` | `EVV5` |
| 2 | `discover_streak_low >= type_close_streak` | `CLOSE+SCN28`（关闭当前类型 + discover） |
| 3 | `queue_size < discover_queue_threshold` 或 `rounds_since_last_discover >= discover_periodic_interval` | `SCN28` |
| 4 | `stub% >= 20%` | `RCH2`（强制 enrich 5 页，暂停 NEW1 新建）|
| 5 | `stub% in [15%, 20%)` | `NEW1+RCH2`（混合轮：3 新建 + 2 enrich）|
| 6 | 默认 | `NEW1`（新建 5 页，standard 档）|

> **gene 枚举**：`NEW1` / `RCH2` / `SCN28` / `EVV5` / `EVV5+SCN28` / `CLOSE+SCN28` / `NEW1+RCH2` / `BLK3` / `EVV6`。
> 日志 frontmatter 的 `gene` 字段必须是以上枚举值之一，不得随意命名。
>
> **优先级 2 说明**：关闭动作（写 closed_types、更新 current_type、重置计数器）先于 discover 执行，确保 discover 结果进入新类型的候选队列。

**第四步：决定后的动作**

- `NEW1` → 本轮新建 **5 页**（standard 档），**逐页串行**：每页完整执行 NEW1 流程（corpus_search → 写作 → frontmatter），写完一页后 `sleep 1`，再写下一页；禁止并行。
- `RCH2` → 从当前类型的候选池中选最需要质提的页面，本轮 enrich **5 页**至 standard，**逐页串行**，每页完成后 `sleep 1`。
- `NEW1+RCH2` → 混合轮：3 页新建 + 2 页 enrich，新建和 enrich 交替执行，每页完成后 `sleep 1`。
- `SCN28` / `EVV5` / `CLOSE+SCN28` / `EVV5+SCN28` → 各自的标准流程，不涉及大量页面写入。
- `BLK3` → 类型完成后执行（见 2.1-E），不走此决策矩阵。

**第五步：本轮日志 frontmatter 扩展**（在 2.1-D 格式基础上新增字段）

```yaml
---
round: 47
date: 2026-05-22
type_round: 12               # 该类型内第几轮
phase: "2.1"
current_type: concept
gene: EVV5+SCN28             # 必须是 gene 枚举值
new_candidates: 5            # 仅含 SCN28 的轮必填，其余省略
pages: [...]
result: accept
---
```

**第六步：EXIT-GATE 通过后更新 state**

```python
import json

s = json.load(open('local/state/grow_state.json'))
gene = "{{本轮 gene}}"           # 必须是 gene 枚举值之一
new_candidates = None            # SCN28 / CLOSE+SCN28 / EVV5+SCN28 轮填实际数值，其余填 None

s['counters']['current_round'] += 1
s['counters']['type_round'] += 1

# 使用 'in' 子串匹配支持复合 gene（EVV5+SCN28 / CLOSE+SCN28）
if 'EVV5' in gene:
    s['counters']['rounds_since_last_evv5'] = 0
else:
    s['counters']['rounds_since_last_evv5'] += 1

if 'SCN28' in gene or 'CLOSE' in gene:
    s['counters']['rounds_since_last_discover'] = 0
    if new_candidates is not None:
        if new_candidates < s['thresholds']['type_close_new_candidate_min']:
            s['counters']['discover_streak_low'] += 1
        else:
            s['counters']['discover_streak_low'] = 0

s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

**第七步：state 与页面文件同批 commit**

```bash
git add local/state/grow_state.json docs/wiki/pages.json logs/gene-express/{{本轮日志}}
bash wiki/scripts/skill_commit.sh "R{{N}}: {{gene}} {{type}} {{slug}}"
```

> state 更新必须与页面变更同批 commit，不拆分两步，避免 session 中断导致 state 滞后。

---

### 2.1-C 每轮 EXIT-GATE（必做，不可跳过）

每轮使用 NEW1 建页完成后、写日志和 commit 之前，按以下顺序执行五道检查门。
**G1 失败立即回滚，不继续后续检查。任一门未通过，当轮阻塞，修复后才能开启下一轮。**

来源：`$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md §每轮质量门`，
以及 butler W2 执行框架（`$MEMEX_ROOT/skills/SKILL_W2_Butler基因表达.md`）。

#### G1 · 内容完整性（对本轮所有修改页）

| 条件 | 检测 | 处置 |
|------|------|------|
| 字数缩减 ≥ 20% | `QLT6-size-loss-detection` | **Critical**：`git checkout` 回滚，重新执行 |
| 关键节丢失 | `QLT6` 关键节白名单 | **Critical**：同上 |
| 字数缩减 10–20% | `QLT6` Warning | 人工确认合理后放行，否则回滚 |

#### G2 · 格式与质量重点检查（对本轮 NEW1 新建/修改页）

> 以下 **E1–E7** 直接来自 BIRTH Phase 9 EXIT-GATE，是每轮必须过的核心关卡。
> 任一项未通过，当轮阻塞，修复后方可写日志和 commit。

| 编号 | 检查项 | 检测 gene | 修复 gene |
|------|--------|----------|----------|
| **E1** | frontmatter 结构完整（所有 key 存在，无缺失字段）| `CHK9` | 补全所有字段；quality 按实际档位填写 |
| **E2** | 质量档位达到本轮目标档 | `QLT6` | 补散文/引文/节直至达标 |
| **E3** | 必填字段内容非空（id/type/label/description/quality 均有实际值）| `CHK6-N3` | `FLD1-update-description` |
| **E4** | 标题行无 wikilink（`## [[...]]` 非法）| `CHK6-N5` | 移除标题内 `[[]]`，保留纯文字 |
| **E5** | PN 引注有效性（引用的段落真实存在）| `QUO23` | 修正 PN 编号或删除无效引注 |
| **E6** | 正文规范通过 | `LNT14` | 按 LNT14 逐项修复 |
| **E7** | blockquote 均有 PN 标注 | 人工扫描 `^>` 行 / `QUO23` | 补 `[NNN-PPP]` 或确认来源 |

**补充检查项**（E 项全部通过后执行）：

| 条件 | 检测 gene | 修复 gene |
|------|----------|----------|
| PN 引注格式错误（括号类型/多PN合并）| `CHK6-N1` / `QUO7` | `FIX10-pn-format-repair` |
| wikilink 截断或格式错误 | `CHK6-N2` / `LNT9` | `FIX11/15-wikilink-repair` |
| label 与已有页面重名 | `CHK6-N4` | `NEW19-homonym-disambig` |
| 段落超长（> 200 字无换行）| `LNT1` | `PRE2-split-long-paragraph` |
| 破折号密度超标 | `LNT2` | `HKP31-fix-dash-density` |

#### G3 · 写作质量（对本轮 NEW1 新建/修改页）

| 条件 | 检测 gene | 修复 gene |
|------|----------|----------|
| 叙述段无 PN 支撑 | `CHK6-C4` / `QUO22` | 补引文或删无据叙述 |
| 废话：复读引文 | `QLT11-T1` | 删叙述，留引文 |
| 废话：主观评价语（"最X之一"）| `QLT11-T2` | 加 PN 或删除 |
| AI 链式表达（"此外…不仅…还…"）| `CHK6-C3` | `FIX6-cot-text-repair` |

#### G4 · 记录完整性（每轮必查）

| 条件 | 说明 | 处置 |
|------|------|------|
| recent.jsonl 未更新 | 本轮 NEW1 新建/修改页未写入 | 补写 recent 条目（含时间戳和摘要）|
| history 记录缺失 | NEW1 新建页无首次修订记录 | `FIX12-backfill-revision-history` |
| 账本未记账 | actions.jsonl 本轮行动未写入 | 补写（动作类型/WU/slug）|
| 队列未更新 | 本轮消费的任务仍留在队列 | 移除已处理条目 |

#### G5 · 系统集成（NEW1 新建页首次必查，或每 5 页抽查 1 页）

对应 `CHK7-new-page-system-check` S1–S7：

| 检查项 | 通过条件 |
|--------|---------|
| S1 页面渲染 | 能正常加载，无空白/崩溃 |
| S2 PN 引注插件 | `[NNN-PPP]` 被插件识别并渲染 |
| S3 Infobox | 字段无 undefined/null/空行 |
| S4 Wikilink | `[[...]]` 渲染为可点击链接，已有目标无 404 |
| S5 History 入口 | 有 History 入口且本次修订可见 |
| S6 Recent 收录 | `Special:Recent` 中本页可见 |
| S7 交叉验证 | Recent 与 History 时间戳一致 |

**执行顺序**：G1 → G2 → G3 → G4 → G5（按频率）。G1 失败直接回滚，不继续。

**stub% 控制规则（与 EXIT-GATE 并行执行）**：

每轮 EXIT-GATE 通过后，检查当前 stub%：

```python
python3 -c "
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k:v for k,v in d['pages'].items() if v.get('type') not in ('chapter','overview','list')}
q = Counter(v.get('quality','?') for v in entries.values())
stub_pct = q.get('stub',0) / max(len(entries),1) * 100
print(f'stub%: {stub_pct:.1f}%  ({q.get(\"stub\",0)}/{len(entries)})')
"
```

| stub% 触发条件 | 动作 |
|--------------|------|
| stub% ≥ 20% | ⚠️ 下一轮强制安排 enrich 批次（RCH2，5 页），暂停 NEW1 新建 |
| stub% 15–20% | 下一轮安排 3 页 NEW1 新建 + 2 页 enrich（标准轮）|
| stub% < 15% | 正常建页节奏，无需特殊处置 |

> **目的**：将 stub% 控制在 20% 以内是 Phase 2 退出条件之一。
> 每轮轮次日志中记录当前 stub%，形成可追踪的趋势曲线。

---

### 2.1-D 每轮日志（必做，与 BIRTH Pilot 格式一致）

每轮完成 EXIT-GATE 后，写入 `logs/gene-express/` 一个日志文件。

**文件命名**：`{YYYY-MM-DD}-R{N}-{gene}-{type}-{slug或摘要}.md`

例：`2026-05-22-R35-NEW1-{{type}}-{{slug}}.md`、`2026-05-22-R40-RCH2-{{type}}-batch-enrich.md`

**日志格式**：

```markdown
---
round: {{N}}
date: {{YYYY-MM-DD}}
gene: {{gene-id}}
pages: [{{slug1}}, {{slug2}}]
type: {{type}}
result: accept / reject / defer
---

## 执行摘要

一段话描述本轮做了什么（建页/enrich/discover），输入是什么，产出是什么。

## 页面处理记录

| 页面 | 操作 | 结果 | 备注 |
|------|------|------|------|
| {{slug}} | create / enrich | accept | {{简短说明}} |

## EXIT-GATE 检查

**G1 优先检查（失败立即回滚，不继续后续检查）：**

| 门 | 结果 | 问题与处置 |
|----|------|---------|
| G1 内容完整性 | PASS / FAIL | {{如 FAIL 说明回滚原因}} |

**G2 核心格式检查（E1–E7，来自 BIRTH Phase 9 EXIT-GATE）：**

| 编号 | 检查项 | 结果 | 问题与处置 |
|------|--------|------|---------|
| E1 | frontmatter 结构完整（所有 key 存在）| PASS / FAIL | |
| E2 | 质量档位达标 | PASS / FAIL | |
| E3 | 必填字段内容非空 | PASS / FAIL | |
| E4 | 标题无 wikilink | PASS / 修复 N 处 | |
| E5 | PN 引注有效性 | PASS / 修复 N 处 | |
| E6 | 正文规范（LNT14）| PASS / 修复 N 处 | |
| E7 | blockquote 有 PN | PASS / 修复 N 处 | |

**G2 补充格式 / G3 写作质量 / G4 记录 / G5 系统集成：**

| 门 | 结果 | 问题与处置 |
|----|------|---------|
| G2 补充格式检查 | PASS / 修复 N 处 | {{问题类型}} |
| G3 写作质量 | PASS / 修复 N 处 | {{问题类型}} |
| G4 记录完整性 | PASS | — |
| G5 系统集成 | PASS / 抽查 {{slug}} | — |

## 遗留问题

{{本轮发现但未处理的问题，写入下轮待处理队列}}
```

> **日志是问责机制**：EXIT-GATE 结果必须如实记录，不得只写 PASS 略过检查。
> 如某门发现问题并修复，在「问题与处置」栏写清楚修了什么。

---

### 2.1-E 类型完成后 Wikify

每种类型的候选耗尽（扩张关闭）后，**立即执行一次该类型的 wikify pass**，不积压到最后。

> 时机依据：`$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md §Wikify 与断链补全的时机`
> —— 首次 wikify 在每类批次建完后，命中率高；积压越久，后续修复代价越大。

执行步骤：

```bash
# 1. 对该类型所有页面执行 wikilink 注入（BLK3-wikilink-pass）
python3 wiki/scripts/butler/bulk_wikilink.py --type {{type}}

# wikify 完成后立即补录历史（bulk_wikilink.py 绕过了 record_revision.py）
git diff --name-only HEAD -- ':(glob)docs/wiki/pages/**/*.md' | while read f; do
  slug=$(basename "$f" .md)
  python3 wiki/scripts/record_revision.py "$slug" \
    --summary "wikify: BLK3 wikilink 注入（{{type}}）" --author butler
done

# 2. 扫描断链（断链 = gap 候选，直接入队）
# 使用 SCN7-wanted-pages-scan 或 SCN28-wanted-discover 替代
python3 "$MEMEX_ROOT/wiki/scripts/butler/scan_wanted_pages.py" \
  --pages-dir docs/wiki/pages >> logs/butler/queue.md 2>/dev/null \
  || echo "无 scan_wanted_pages.py，改用 SCN28 基因手动扫描"

# 3. 重建 backlinks
python3 "$MEMEX_ROOT/wiki/scripts/build_backlinks.py" --stats
git add docs/wiki/backlinks.json

# 4. 写入日志（格式同 2.1-D，gene: BLK3）
```

> ⚠️ `bulk_wikilink.py` 内置跳过标题行的保护，但执行后**必须补录 record_revision.py**，否则 recent / history 界面不显示本次变更（见 `BLK3-wikilink-pass.md §写入铁律`）。
> 断链条目入队前执行 SCN6 质量门（过滤通用词/过短词）。

- [ ] wikify 完成后，关闭该类型并更新 state：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  closed_type = s['current_type']
  d = json.load(open('docs/wiki/pages.json'))
  final_count = sum(1 for v in d['pages'].values() if v.get('type') == closed_type)

  s['closed_types'].append({
      'type': closed_type,
      'closed_at_round': s['counters']['current_round'],
      'final_count': final_count,
      'evv6_score': None   # Phase 2.N-Z-0 时填写
  })
  s['type_queue'] = [t for t in s['type_queue'] if t != closed_type]
  s['current_type'] = s['type_queue'][0] if s['type_queue'] else None
  # 重置所有类型级计数器；EVV5 间隔从新类型第 0 轮开始计
  s['counters']['type_round'] = 0
  s['counters']['discover_streak_low'] = 0
  s['counters']['rounds_since_last_evv5'] = 0
  json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  print(f'{closed_type} 已关闭，下一类型：{s["current_type"]}，剩余队列：{s["type_queue"]}')
  ```

- [ ] 若 `type_queue` 已空（`current_type == None`）→ 触发 Phase 2.N 全局退出检查（见 2.1-X），不再启动新的类型轮次

---

### 2.1-X 退出条件

以下全部满足，Phase 2.1 完成，进入 2.1-Z 总结报告（由 2.1-Z 决定下一步进入 Phase 2.2 还是 Phase 3）：

- [ ] 所有主要类型的候选均已耗尽或标记「关闭」
- [ ] stub% < 20%（create:enrich 至少 2:1 保证）
- [ ] 各主要类型覆盖率 > 60%（候选天然枯竭的类型除外）
- [ ] 新类型（如有）Mini-Pilot 均分 ≥ 75，模板可用
- [ ] 每种已关闭类型均已执行 wikify pass + 断链入队
- [ ] backlinks.json 已重建，链接密度 > 5 条/词条
- [ ] 所有轮次日志完整写入 `logs/gene-express/`

**关键判断点**：

> **外层提前退出触发器**（与 2.1-B 的单类型耗尽判断互补）：
> 当连续 3 轮 discover 全类型新候选合计 < 5 条时，
> 不等候选彻底归零，立即关闭 Phase 2.1，直接进入 2.1-Z 总结。
> （对比：2.1-B 的「某类型连续 3 轮 < 3 条」是关闭单个类型；此处是所有类型同时枯竭的全局信号。）
> 经验：强行等候选彻底归零往往导致 stub 积压成巨额维护债务；提前转比强行铺面代价小得多。

---

### 2.1-Z Phase 2.1 总结报告

> 类比 BIRTH Phase 10（boot_summary），在 2.1-X 验收通过后立即执行。
> **产出文件**：`local/memory/grow_phase2_summary.md`
> 此文件是下一阶段（Phase 2.N+1 或 Phase 3）启动的前置依据，butler `/grow` skill 读取它确认本轮广度扩张已结案。

---

#### 2.1-Z-PHQ Phase 级综合质检（分析开始前必须完成）

> 执行 Phase 级综合质检：`$MEMEX_ROOT/ref/spec/workflow-phase-quality-check.md`
> 产出：`logs/grow/phase-quality-check/{YYYY-MM-DD}-phase2-phq.md`

PHQ-A FAIL（注册不一致）→ 先修复，再继续后续步骤。
PHQ 高优先级问题须在 2.1-Z-0 EVV6 之前修复完毕；中/低优先级记录后可继续。

---

#### 2.1-Z-0 EVV6 全库评审（Phase 2.1 关闭前唯一一次）

在汇总日志和写总结之前，对 Phase 2.1 期间扩张的每种类型执行一次 `EVV6-type-template-meta-reflect`。
这是 Phase 2.1 的质量基线封存，为下一阶段的 enrich 优先级提供数据依据。

- 对每种已关闭类型（含 Mini-Pilot 新类型）各执行一轮 EVV6：

  ```
  EVV6-type-template-meta-reflect → type: {{type}}
  输入：该类型全部页面
  输出：综合质量均分（0–100）+ 主要扣分模式（1–3 条）
  ```

- 每种类型写独立日志（`gene: EVV6`，`type: {{type}}`），EXIT-GATE 只需 G4
- 记录结果：

  | 类型 | EVV6 均分 | 主要扣分模式 | Phase 3 优先级 |
  |------|---------|-----------|-------------|
  | {{type}} | {{score}} | {{模式描述}} | 高（< 75）/ 中（75–85）/ 低（> 85）|

- 均分 < 75 → 该类型列为 Phase 3 最高 enrich 优先级，Phase 3 开始前先批量 enrich 至 75+
- 均分 ≥ 75 且 < 85 → 正常进入 Phase 3 enrich 队列
- 均分 ≥ 85 → Phase 3 可降低优先级，资源优先分配给低分类型

> EVV6 是 Phase 2.1 的质量封存点，相当于 BIRTH Phase 9 EVV6 的角色。
> Phase 2.1 期间每 10 轮的 EVV5 是「过程检查」，2.1-Z-0 EVV6 是「阶段关闭评审」，两者互补。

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

---

#### 2.1-Z-A 汇总轮次日志与 RFC

从 `logs/gene-express/` 汇总 Phase 2.1 期间的所有轮次数据：

```bash
# 统计 Phase 2.1 期间的轮次日志数量（将 N_start 替换为实际起始轮次）
ls logs/gene-express/ | grep -E "^[0-9]{4}-[0-9]{2}-[0-9]{2}-R[0-9]+" | \
  awk -F'-R' '{n=$2+0; if(n>=N_start) print}' | wc -l  # N_start = Phase 2.1 实际起始轮

# 统计各类型建页数（从日志 frontmatter 中 gene: NEW1 的条目）
grep -l "gene: NEW1" logs/gene-express/*.md 2>/dev/null | wc -l

# 统计 enrich 轮次
grep -l "gene: RCH2" logs/gene-express/*.md 2>/dev/null | wc -l
```

汇总 Phase 2.1 期间的 RFC：
```bash
# 列出 Phase 2.1 期间提交的 RFC（按日期过滤）
ls ref/rfc/ | xargs -I{} head -5 ref/rfc/{} 2>/dev/null | grep -A4 "status:"
```

提取每轮日志中 EXIT-GATE 发现的问题（跨轮统计高频错误类型）：
```bash
grep -h "FAIL\|修复" logs/gene-express/*.md 2>/dev/null | sort | uniq -c | sort -rn | head -20
```

---

#### 2.1-Z-B Phase 2 过程复盘

回顾五个层面，判断是否需要提 RFC 或更新文档：

**1. Gene 层**：Phase 2.1 期间新增或修改了哪些 gene？

```bash
# 列出 Phase 2.1 期间新增的 gene 文件（按 git log 过滤）
git log --since="{{phase2_start_date}}" --name-only --diff-filter=A -- 'local/gene/**' 'ref/spec/**' \
  | grep -E "\.(md|json)$"
```

对每个新增 gene：确认触发来源（哪轮 EXIT-GATE）、覆盖的错误模式、是否已在 W4 门控中注册。

---

**2. 流程层**：EXIT-GATE 高频 FAIL 分析

从 2.1-Z-A 的汇总结果中，找出触发次数 ≥ 3 的检查项，逐一回答：
- 该项频繁 FAIL 的根本原因是什么？（写作习惯？模板约束不够清晰？）
- 现有 gene 是否足够覆盖这个错误？还是需要新增或加强？

---

**3. 模板层**：各类型 schema 是否需要修订？

从所有 Phase 2 轮次日志中提取模板相关的反馈：
```bash
# 搜索日志中出现"模板""schema""结构""节"相关讨论
grep -h -i "模板\|schema\|节结构\|新增节\|删除节\|字段" logs/gene-express/*.md 2>/dev/null \
  | grep -v "^|" | sort -u
```

对每种类型逐一判断：
- 有无词条反复在同一节扣分（说明该节约束描述不清）
- 有无词条因某节「可选」但实际上每个 standard 词条都有（说明应改为「建议」甚至「必选」）
- 有无词条某节内容持续偏薄（说明模板的写作示例或字数下限不够指导）

结论之一的格式：`{{type}}-schema.md：{{建议改动}} → 是否提 RFC`

---

**4. 新类型发现**：Phase 2 discover 轮次中有无新类型候选？

```bash
# 从 discover 轮次日志中提取「新类型」相关记录
grep -h "新类型\|未知类型\|type.*未知\|建议新增.*type" logs/gene-express/*.md 2>/dev/null
```

同时检查 Phase 2.1 期间 discover 发现的候选中，是否有不属于现有任何 type 的词条（若某类候选词条反复出现但无对应 type，可能是新 type 信号）：
- 发现 ≥ 3 个同类未归类候选 → 考虑新类型，写入 `logs/butler/type-survey.md`，Phase 3 建立 Mini-Pilot
- 发现 1–2 个 → 暂归入最近似类型，在候选备注中标记

- [ ] 将本节发现的新类型写入 state（无新类型则写空数组）：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  s['pending_new_types'] = [
      # 示例：{'type': '{{new_type}}', 'candidate_count': {{N}}, 'corpus_check': 'ok'}
      # 无新类型时留空数组 []
  ]
  json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
  ```

---

**5. 规范层**：`GROW.spec.md` 有无歧义或缺失？

执行 Phase 2 过程中遇到的规范不明确之处（如 discover 节奏边界、stub% 控制阈值合理性、wikify 时机判断），
整理后判断是否需要提 RFC 更新 spec。

---

#### 2.1-Z-C 提交复盘 RFC（按需）

基于 2.1-Z-B 五层分析，汇总需要提 RFC 的变更：

| 变更来源 | 目标文件 | 变更描述 | 优先级 |
|---------|---------|---------|--------|
| 模板层 | `local/template/{{type}}-schema.md` | {{改动描述}} | 高/中/低 |
| Gene 层 | `local/gene/{{gene-id}}.md` | {{改动描述}} | 高/中/低 |
| 规范层 | `$MEMEX_ROOT/GROW.spec.md` | {{改动描述}} | 高/中/低 |
| 新类型 | `logs/butler/type-survey.md` | {{新类型名称及候选数}} | 中/低 |

- 高优先级：Phase 3 启动前必须处理（阻塞正确执行）
- 中优先级：Phase 3 期间处理（影响质量但不阻塞）
- 低优先级：写入 housekeeping 队列，不阻塞 Phase 3

对每个高/中优先级变更，用 `/rfc` 提交并记录 issue URL。

---

#### 2.1-Z-D 写入总结文档

将以下内容写入 `local/memory/grow_phase2_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase2_completed: {{YYYY-MM-DD}}
butler_round_start: R{{N_start}}
butler_round_end: R{{N_end}}
---

# Phase 2.1 广度扩张总结

## 基本统计

| 指标 | 数值 |
|------|------|
| Phase 2.1 总轮次 | {{N}} 轮（R{{start}}–R{{end}}）|
| 新建词条数 | {{N}} 页 |
| enrich 轮次 | {{N}} 轮（{{N}} 页提质）|
| discover 轮次 | {{N}} 轮 |
| wikify 轮次 | {{N}} 轮（覆盖 {{N}} 页）|
| 提交 RFC（Phase 2.1 期间）| {{N}} 个 |
| 词条总数（Phase 2.1 结束）| {{N}} 页（含 Pilot {{N_pilot}} 页）|
| stub% 变化 | {{start%}} → {{end%}} |

## 类型扩张数据

| 类型 | 起始页数 | 新建页数 | 结束页数 | enrich 页 | wikify 状态 | 关闭日期 |
|------|---------|---------|---------|----------|-----------|---------|
| {{type}} | {{n}} | {{n}} | {{n}} | {{n}} | ✓/✗ | {{date}} |

## EVV6 全库评审结果（Phase 2 关闭评审）

| 类型 | 页数 | EVV6 均分 | 主要扣分模式 | Phase 3 优先级 |
|------|------|---------|-----------|-------------|
| {{type}} | {{n}} | {{score}} | {{模式}} | 高/中/低 |

## 质量演化（stub% 趋势）

| 时间节点 | 词条总数 | stub 数 | stub% |
|---------|---------|--------|-------|
| Phase 2.1 开始（R{{N}}）| {{n}} | {{n}} | {{%}} |
| 中期检查（R{{N}}）| {{n}} | {{n}} | {{%}} |
| Phase 2.1 结束（R{{N}}）| {{n}} | {{n}} | {{%}} |

## EXIT-GATE 高频问题汇总

> 跨 Phase 2 所有轮次，哪些检查项最常 FAIL，说明写作流程中的系统性弱点。

| 检查项 | 触发次数 | 处置模式 | 是否新增 gene |
|--------|---------|---------|------------|
| {{E/G 编号}} | {{N}} 次 | {{修复方式}} | ✓/✗ |

**纠错 gene 演化（Phase 2.1 期间新增）**：

| gene 文件 | 触发来源 | 归档状态 |
|----------|---------|---------|
| {{gene-id}} | {{错误模式}} | ✓ 已归档 |

## 链接网络成效

| 指标 | Phase 2.1 开始 | Phase 2.1 结束 | 变化 |
|------|-----------|-----------|------|
| wikilink 总数 | {{N_start}} 条 | {{N_end}} 条 | +{{N}} |
| 平均每词条链接数 | {{avg_start}} 条 | {{avg_end}} 条 | +{{N}} |
| backlinks 覆盖率 | {{%_start}} | {{%_end}} | +{{%}} |

## 模板修订意见（来自日志分析）

> 对每种类型的 schema 文件，记录 Phase 2 实践中发现的改进点。

| 类型 | schema 文件 | 问题描述 | 建议改动 | 优先级 | RFC 编号 |
|------|-----------|---------|---------|--------|---------|
| {{type}} | `{{type}}-schema.md` | {{频繁扣分的节/字段}} | {{具体改动}} | 高/中/低 | {{RFC-N 或 —}} |

## 新类型发现（Phase 2 discover 产出）

> discover 轮次中发现的、不属于现有 type 的候选词条归纳。

| 候选词条群 | 建议新 type 名 | 候选数 | 语料充足性 | 处理决策 |
|----------|-------------|--------|---------|---------|
| {{词条1/词条2/词条3}} | {{type-name}} | {{N}} | ✓/△/✗ | Phase 3 Mini-Pilot / 暂归入 {{existing-type}} / 搁置 |

> 无新类型候选 → 本节填「Phase 2 discover 未发现新类型，现有 type 体系完整」。

## RFC 清单（Phase 2.1 期间）

| 编号 | slug | status | 目标文件 | 描述 |
|------|------|--------|---------|------|
| {{RFC-N}} | {{slug}} | proposed/implemented | {{file}} | {{一句话}} |

## 对 Phase 3 的启示

**质量偏低词条**（优先 enrich 目标）：
- {{slug}}（{{原因：语料薄/引文少/节不完整}}）

**类型间质量差异**：
- {{type1}} 词条整体偏弱，原因：{{}}
- {{type2}} 词条质量稳定，Phase 3 可降低优先级

**高频 EXIT-GATE 问题的根因**：
- {{问题}} → Phase 3 开始前先修复存量，再制定预防 gene

**butler 使用 NEW1 建页建议（对 Phase 3）**：
- {{1–3 条最有价值的操作建议，来自 Phase 2 实践}}

## 下一阶段判断

> **规则**：Phase 2.1 结束后，下一步取决于是否发现了新类型。

| 条件 | 下一步 |
|------|--------|
| 2.1-Z-B 发现新类型（候选 ≥ 3 条）| **启动 Phase 2.N**（N = 上一轮序号 + 1，从 2.2 开始）|
| 无新类型，2.1-X 全部满足 | **进入 Phase 3**（深度提升）|
| 无新类型，2.1-X 部分未满足 | **修复后进入 Phase 3** |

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

**Phase 2.N 命名规则与结构**：

> Phase 2 是广度扩张系列。首次扩张为 Phase 2.1（子节 2.1-A / 2.1-B / … / 2.1-X / 2.1-Z）。
> 每发现一批新类型，启动下一个子阶段：Phase 2.2 / Phase 2.3 / …，各自拥有独立的子节编号：
>
> ```
> Phase 2.2：
>   2.2-A  新类型 Mini-Pilot
>   2.2-B  扩张顺序
>   2.2-C  每轮 EXIT-GATE
>   2.2-D  每轮日志
>   2.2-E  类型完成后 Wikify
>   2.2-X  退出条件
>   2.2-Z  总结报告（PHQ + EVV6 + 汇总 + 分析）
>         └ 2.2-Z 的「下一阶段判断」：
>             有新类型 → Phase 2.3
>             无新类型 → Phase 3
> ```
>
> 所有 Phase 2.N 复用 Phase 2 的所有规范（2-C EXIT-GATE、2-D 日志格式、2-E Wikify、PHQ workflow），
> 子节编号只是加了版本前缀，执行逻辑完全相同。
> GROW.md 中为每个 Phase 2.N 新增独立章节，参数速查表的「当前阶段」字段同步更新。

**结论**：{{进入 Phase 3 / 发现新类型 N 种，启动 Phase 2.2（新类型：{{type-list}}）}}
```

- [ ] 写入完成，提交：
  ```bash
  git add local/memory/grow_phase2_summary.md
  bash wiki/scripts/skill_commit.sh "docs: GROW Phase 2 总结报告完成"
  ```

---

### 2.1-Z-X 验收标准

- [ ] PHQ 日志存在（`logs/grow/phase-quality-check/{date}-phase2-phq.md`），高优先级问题已修复
- [ ] 所有类型均有 EVV6 均分记录（2-Z-0 完成）
- [ ] `local/memory/grow_phase2_summary.md` 存在且无 `{{占位符}}`
- [ ] 所有类型在文件中均标记「已关闭」且有关闭日期
- [ ] EXIT-GATE 高频问题已分析根因（非简单列举）
- [ ] 各类型 schema 修订意见已填写（无需修改则明确注明「无」）
- [ ] 新类型发现已填写（无发现则明确注明「无」）
- [ ] 高/中优先级 RFC 均已提交或记录到 housekeeping
- [ ] 下一阶段判断结论明确（进入 Phase 3 / 启动 Phase 2.2）
- [ ] `local/config/butler.json` 中 `grow_phase` 已按判断结论更新

> **2.1-Z 完成后**：凭总结报告的「下一阶段判断」结论：
> - 无新类型 → 正式启动 Phase 3，`butler.json` 中 `grow_phase` 更新为 `3`
> - 发现新类型 → 启动 Phase 2.2，GROW.md 新增 Phase 2.2 章节，`grow_phase` 保持 `2`
>
> 每个 Phase 2.N 完成后重复此判断，直到无新类型为止，再进入 Phase 3。

---

## Phase 3：深度扩张（Deep Expansion）

> **目标**：在 Phase 2 广度覆盖的基础上，持续大规模建设新页面，
> 直至候选自然枯竭或页面规模达到 Phase 2 的 10 倍。
> 新建:提质 = 6:4，滚动纠偏确保比例不偏差。提质轮内 RCH1:RCH2 = 1:1。
>
> **广度:深度 = 6:4**（建页为主，提质随行，与 Phase 2 的 7:3 不同但框架一致）。
> 提质 4 槽中：RCH1（内容增补）2 槽 + RCH2（质量升档）2 槽，滚动窗口内各不超 2。
> 参考 `$MEMEX_ROOT/ref/spec/butler-phased-strategy-seed.md §Phase 3`。
>
> **启动前提**：Phase 2 已全部完成，`local/memory/grow_phase2_summary.md` 存在且包含各类型 EVV6 均分。

> **【Commit 约定】Phase 3 为滚动轮次制，每轮必须 commit，不跨轮积压。**
> - **每轮 commit 时机**：EXIT-GATE（3.1-C）通过后，执行第十步 commit（见 §3.1-B-pre）
> - **commit 格式**：`bash wiki/scripts/skill_commit.sh "R{{N}}: {{gene}} {{type}} {{slug}}"`
> - **同批原则**：`grow_state.json`、`pages.json`、本轮日志文件必须在同一个 commit 中，不拆分
> - **不 commit 的后果**：session 中断后 state 与 pages 不同步，pre-flight 检查将报错阻塞

---

### 3.0 前置核验

> **分桶结构检查**（Phase 3 启动时执行一次，`LNT16`）：
> `python3 wiki/scripts/lint_bucket_structure.py --fix`

在进入 Phase 3 批量扩张之前，确认 Phase 2 已真正完成，基线数据完整。

#### 3.0-A Phase 2 完成确认

- [ ] Phase 2 总结报告存在且无 `{{占位符}}`：
  ```bash
  cat local/memory/grow_phase2_summary.md
  ```
  确认字段：`phase2_completed`（日期）、各类型 `final_count`、`EVV6 均分`。

- [ ] Phase 2 退出条件满足或已豁免：
  - stub% < 20% 或已记录豁免理由
  - 各主要类型覆盖率 > 60% 或已标注候选天然枯竭

- [ ] state 文件中 Phase 2 已关闭：
  ```python
  import json
  s = json.load(open('local/state/grow_state.json'))
  assert s['phase2_closed'] == True
  print(f'Phase 2 已关闭。grow_phase={s["grow_phase"]}')
  ```

- [ ] `local/config/butler.json` 中 `grow_phase` 已更新为 `3`。

- [ ] 但轮次计数器存在且持续增长：
  ```bash
  cat logs/butler/round_counter.txt 2>/dev/null || echo "round_counter.txt 不存在，记录当前轮次为 0"
  ```

#### 3.0-B 基线指标读取

从 Phase 2 总结中提取 Phase 3 起始基线指标：

```python
import json

# 读 Phase 2 summary 的 frontmatter
with open('local/memory/grow_phase2_summary.md') as f:
    for line in f:
        print(line.strip())
```

记录以下数据（写入 `local/memory/grow_phase3_baseline.md`，格式同 Phase 0 基线快照）：

| 指标 | 数值 |
|------|------|
| Phase 2 结束时页面总数 | `{{P2_total}}` |
| 10 倍兜底上限 | `{{P2_total × 10}}` |
| 当前 stub 数 / stub% | `{{n}} / {{%}}` |
| 当前 featured+ 数 / 比率 | `{{n}} / {{%}}` |
| 各类型 EVV6 均分 | `{{type}}: {{score}}` |
| 链接密度（wikilinks/页） | `{{avg}}` |

```bash
# 快速确认当前计数
python3 -c "
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k:v for k,v in d['pages'].items() if v.get('type') not in ('chapter','overview','list')}
types = Counter(v['type'] for v in entries.values())
quals = Counter(v.get('quality','?') for v in entries.values())
print(f'词条总数: {len(entries)}')
print(f'按类型: {dict(types)}')
print(f'按质量: {dict(quals)}')
print(f'stub%: {quals.get(\"stub\",0)/len(entries)*100:.1f}%')
print(f'featured%: {(quals.get(\"featured\",0)+quals.get(\"premium\",0))/len(entries)*100:.1f}%')
"
```

#### 3.0-C 候选充足性快速评估

确认 Phase 3 启动时候选池是否充足：

```bash
wc -l logs/butler/queue.md
python3 -c "
import json
d = json.load(open('docs/wiki/pages.json'))
# 从 Phase 2 summary 中 EVV6 均分 < 85 的类型 → 优先扩张
print('EVV6 低分类型 = 优先扩张目标')
"
```

- [ ] 候选充足（队列 > 50 条）→ 正常启动
- [ ] 候选接近枯竭（队列 < 20 条）→ 先在 Phase 3 开始前执行 2–3 轮 discover 补候选
- [ ] **在 Phase 0 中所有未满足的 type 标签检查（TYPE_LABELS 完整性）此处同样适用**：
  确认 `docs/wiki/pages.json` 中所有 type 均已在 `docs/wiki/local/config/types.js` 中注册语言标签（按 `WIKI_LANG`：zh → 中文，en → English）。
  若存在未注册 type → 立即补录，否则页面底部类型标签显示为空白。

#### 3.0-D 写入基线文件

将以上数据写入 `local/memory/grow_phase3_baseline.md`，提交归档：

```bash
git add local/memory/grow_phase3_baseline.md
bash wiki/scripts/skill_commit.sh "docs: GROW Phase 3 基线记录"
```

---

### 3.0-E GROW.md 追踪节标准格式

> 每个 Phase 的 GROW.md 章节末尾须维护一个「追踪节」（Tracking Section），
> 记录该 Phase 的实际执行状态。追踪节的内容来自 grow_state.json 和 gene-express 日志，
> 由 butler 每轮 pre-flight 检查同步状态。
>
> 以下为 Phase 3 追踪节模板。Phase 4/5 复用此格式，仅修改 Phase 编号和比例 spec。

**位置**：GROW.md 中每个 Phase 章节的末尾、退出条件之前。

**模板**：

```markdown
### {{phase}}.T 执行追踪（Tracking）

> 自动同步自 grow_state.json。更新不及时会阻塞下一轮 pre-flight。

#### 类型进度

| 类型 | 状态 | 当前页数 | 关闭轮次 | EVV6 均分 |
|------|------|---------|---------|----------|
| {{type1}} | 进行中/已关闭/待扩张 | {{n}} | R{{N}} / — | {{score}} / — |
| {{type2}} | 进行中/已关闭/待扩张 | {{n}} | R{{N}} / — | {{score}} / — |

#### 最近 {{N}} 轮 Gene 分布（last_10_genes）

| NEW1 | RCH1 | RCH2 | SCN28 | EVV5 | W5 | 其他 |
|------|------|------|-------|------|-----|------|
| {{n}} | {{n}} | {{n}} | {{n}} | {{n}} | {{n}} | {{n}} |

#### 比例合规状态

| 指标 | spec 要求 | 当前值（滚动窗口） | 合规 |
|------|---------|----------------|------|
| NEW1:RCH | 6:4 | {{new1}}:{{rch1+rch2}} | ✅ 合规 / ⚠️ 偏差中 |
| RCH1:RCH2 | 1:1 | {{rch1}}:{{rch2}} | ✅ 合规 / ⚠️ 偏差中 |

> **偏差记录**（如有）：
> - 偏差起始轮次：R{{N}}
> - 偏差原因：{{如 NEW1 连续超出上限，因 XX 类型集中建页}}
> - 恢复策略：{{接下来 N 轮强制 enrich 纠偏}}
```

**同步规则**：

1. **类型进度表**：每次 grow_state.json 中 closed_types / current_type / type_queue 变化时更新
2. **Gene 分布表**：每次 grow_state.json 中 last_10_genes 变化时更新
3. **比例合规状态**：每次 rolling window 更新后重新计算并更新标记
4. grow_state.json 的 `last_updated_round` 字段记录最后同步轮次，pre-flight 据此判断 GROW.md 是否滞后

---

### 3.1-0 基本配置（Phase 3 开始前一次性执行）

#### 3.1-0-A WU quota 确认

Phase 3 的 WU 消耗模式与 Phase 2 不同：

| 轮次模式 | 包含操作 | 预估 WU |
|---------|---------|---------|
| 轻量轮 | 5 页 NEW1（basic）| ~400–500 |
| 标准轮 | 3 页 NEW1（basic）+ 2 页 enrich | ~400–500 |
| RCH1 轮 | 5 页 RCH1（内容增补）| ~400–500 |
| RCH2 轮 | 5 页 RCH2（质量升档）| ~300–500 |
| 发现轮 | SCN28 discover + 队列整理 | ~50–80 |
| W5 反思轮 | 全类型质量扫描 + 分析 | ~100–150 |
| wikify 轮 | 单类型 wikilink 注入 | ~100–200 |

检查 `local/config/butler.json` 中的 `wu_quota_per_round`，询问用户是否要为 Phase 3 调整。

#### 3.1-0-B 初始化 Phase 3 state

从 Phase 2 的 grow_state.json 读取 closed_types 的 EVV6 数据，按分数升序排序，写入新的 state：

```python
import json, os
# 读取 Phase 2 state
s = json.load(open('local/state/grow_state.json'))

# 从 grow_phase2_summary.md 获取 EVV6 排序（或按 closed_types 原有记录排序）
closed = s.get('closed_types', [])
# 按 EVV6 分数升序排列（低分优先）
closed_sorted = sorted(closed, key=lambda x: x.get('evv6_score', 0) or 0)
type_order = [c['type'] for c in closed_sorted]

os.makedirs('local/state', exist_ok=True)
state = {
    "schema_version": 1,
    "wiki": s.get('wiki', '{{wiki-name}}'),
    "grow_phase": "3.1",
    "phase3_start_round": s['counters']['current_round'] + 1,
    "phase2_end_page_total": 0,   # 32 行填入实际值
    "phase3_page_limit_10x": 0,   # Phase 2 结束页面数 × 10

    "current_type": type_order[0] if type_order else None,
    "type_queue": type_order[1:] if len(type_order) > 1 else [],
    "closed_types": [],

    "counters": {
        "current_round": s['counters']['current_round'] + 1,
        "type_round": 0,
        "rounds_since_last_evv5": 0,
        "rounds_since_last_discover": 0,
        "discover_streak_low": 0,
        "rounds_since_last_w5": 0,
        "new1_count_window": 0,
        "rch1_count_window": 0,
        "rch2_count_window": 0,
        "window_start_round": s['counters']['current_round'] + 1,
    },

    "thresholds": {
        "evv5_interval": 15,
        "discover_queue_threshold": 10,
        "discover_periodic_interval": 10,
        "type_close_streak": 3,
        "type_close_new_candidate_min": 3,
        "w5_interval": 29,
        "rolling_window_size": 10,
        "rolling_new1_max": 6,
        "rolling_rch1_max": 2,
        "rolling_rch2_max": 2,
    },

    "last_10_genes": [],
    "last_updated_round": s['counters']['current_round']
}
json.dump(state, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
print(f'Phase 3 state 初始化完成。类型队列: {type_order}')
```

- [ ] 确认文件合法：
  ```bash
  python3 -c "import json; s=json.load(open('local/state/grow_state.json')); print(s['grow_phase'], s['current_type'])"
  ```

- [ ] 提交：
  ```bash
  git add local/state/grow_state.json
  bash wiki/scripts/skill_commit.sh "config: 初始化 Phase 3 state"
  ```

#### 3.1-0-C Phase 3 参数展示

向用户展示 Phase 3 的核心运行参数：

```
Phase 3 运行参数

  ┌────────────────────────────────────────────────────────────┐
  │ 框架: 类型串行扩张 + 每类型完成后关闭                        │
  │ 建页:提质 = 6:4（NEW1 6 : RCH1 2 : RCH2 2）                │
  │ 滚动窗口: 最近 10 轮，NEW1 ≥ 6 时强制 enrich；              │
  │           enrich 内 RCH1:RCH2 = 1:1，各不超 2              │
  │ EVV5 间隔: 15 轮  │  Discover 间隔: 10 轮               │
  │ W5 反思: 每 29 轮强制 │  Wikify: 类型关闭时执行             │
  │ 退出条件: 候选枯竭（3 轮 < 5 条）或                    │
  │           页面达 Phase 2 的 10 倍（{limit} 页）     │
  └────────────────────────────────────────────────────────────┘
```

用户确认后可开始运行。

---

### 3.1-A 类型扩张顺序

所有 Phase 2 已关闭类型重新打开，按 EVV6 评分升序排列（低分优先扩张）。

**排序原则**：
1. **低分优先**：EVV6 均分 < 75 的类型排在最前，优先建页以补充语料
2. **候选充足优先**：同分段内候选剩余更多的类型优先
3. **基础实体在前**：概念 > 人物 > 事件 > 组织（对其他类型引用价值高）

**当前类型队列**（来自 3.1-0-B 初始化）：

```
{{type_queue 按序列出}}
```

**候选耗尽判断**（同 Phase 2）：

> 当某类型连续 3 轮 discover 发现的新候选 < 3 条时，判定该类型候选基本耗尽，
> 停止扩张，转入下一类型。

**全局候选枯竭判断**（退出条件之一）：

> 当连续 3 轮 discover 全类型新候选合计 < 5 条时，
> 不等单个类型逐个耗尽，立即触发 Phase 3 退出流程（见 3.1-X）。

---

### 3.1-B-pre 每轮 pre-flight check（强制，每轮第一步）

> **⚠️ 每轮开始前必读提醒**
>
> 1. **Slug 语言**：页面 slug 必须使用本 wiki 的默认语言（`WIKI_LANG`）。
>    中文 wiki（`WIKI_LANG=zh`）→ slug 用中文拼音或中文词，**禁止用英文 slug**；
>    英文 wiki（`WIKI_LANG=en`）→ slug 用英文，**禁止用中文 slug**。
>    每次新建页面前先确认 `WIKI_LANG`，再决定 slug。
>
> 2. **逐页串行写入**：本轮无论新建（NEW1）还是 enrich（RCH1/RCH2），
>    **每次只处理一个页面**，完成后暂停 1 秒，再处理下一个。
>    **禁止并行同时写多个页面**。

> **每句有据**：NEW1 新建页时须遵守"每句有据"铁律——正文每一句断言必须来自 corpus_search 命中段落，逐句标注 PN，禁止以训练数据常识替代原文依据。Phase 3 新建目标为 basic 档，即使档位降低，引文准确性的要求不降低。

> **本轮公告**：**R{{round}} — Phase 3 — {{gene}} — {{type}} — 5 页**
>
> 每轮启动时在日志 frontmatter 的 `round` 字段声明当前轮次号，确保各 phase 的 round 编号始终可追踪。

**第一步：读 state**

```bash
python3 -c "
import json
s = json.load(open('local/state/grow_state.json'))
print(f'phase={s[\"grow_phase\"]}  type={s[\"current_type\"]}  type_round={s[\"counters\"][\"type_round\"]}')
print(f'evv5_due_in={s[\"thresholds\"][\"evv5_interval\"]-s[\"counters\"][\"rounds_since_last_evv5\"]} 轮')
print(f'w5_due_in={s[\"thresholds\"][\"w5_interval\"]-s[\"counters\"][\"rounds_since_last_w5\"]} 轮')
print(f'window: NEW1={s[\"counters\"][\"new1_count_window\"]}  RCH1={s[\"counters\"][\"rch1_count_window\"]}  RCH2={s[\"counters\"][\"rch2_count_window\"]}  (max NEW1={s[\"thresholds\"][\"rolling_new1_max\"]}, RCH1/RCH2≤{s[\"thresholds\"][\"rolling_rch1_max\"]}/{s[\"thresholds\"][\"rolling_window_size\"]})')
"
```

同时检查 state 与 pages.json 的一致性（同 Phase 2 的 reconciliation 脚本，字段检查改为 Phase 3 的阈值）。

**第二步：GROW.md 同步检查**

检查 GROW.md 中是否包含最新轮次的执行追踪数据，以及 round_counter.txt 一致性：

```python
import json, re
from pathlib import Path

s = json.load(open('local/state/grow_state.json'))
state_round = s['counters']['current_round']

# 检查 round_counter.txt 一致性
counter_path = Path('logs/butler/round_counter.txt')
if counter_path.exists():
    counter_round = int(counter_path.read_text().strip())
    diff = abs(state_round - counter_round)
    if diff > 3:
        print(f'⚠️ 轮次计数器偏差：round_counter.txt={counter_round}，grow_state.json={state_round}（差异 {diff} 轮，阈值 3）')
        raise SystemExit('轮次计数器一致性检查不通过 → 中止本轮')
    elif diff > 0:
        print(f'⚠️ 轮次计数器小偏差：{counter_round} vs {state_round}（差异 {diff} 轮，在阈值内，建议人工确认）')
    else:
        print(f'✅ round_counter.txt 与 grow_state.json 一致：{counter_round}')
else:
    print(f'⚠️ round_counter.txt 不存在，跳过一致性检查')

# 检查 GROW.md 追踪节是否滞后
grow_md = Path('GROW.md')
if grow_md.exists():
    text = grow_md.read_text()
    recorded = re.findall(r'(?<=R)\d+', text)
    if recorded:
        max_recorded = max(int(r) for r in recorded)
        if max_recorded < state_round:
            print(f'⚠️ GROW.md 滞后：追踪节最后记录轮次 R{max_recorded}，当前 state 轮次 R{state_round}')
            print(f'   差异 {state_round - max_recorded} 轮。请先同步 GROW.md（更新「.T 执行追踪」节），再开始本轮。')
            raise SystemExit('GROW.md 同步检查不通过 → 中止本轮')
        elif max_recorded > state_round:
            print(f'⚠️ GROW.md 超前于 state（R{max_recorded} > R{state_round}），建议确认一致性')
        else:
            print(f'✅ GROW.md 追踪节已同步至最新轮次 R{state_round}')
    else:
        print(f'⚠️ GROW.md 中未发现轮次记录，首次初始化跳过同步检查')
else:
    print(f'⚠️ GROW.md 不存在，跳过同步检查')
```

**比例合规性检查**（作为 GROW.md 同步的一部分）：

```python
import json
s = json.load(open('local/state/grow_state.json'))
n1 = s['counters']['new1_count_window']
r1 = s['counters']['rch1_count_window']
r2 = s['counters']['rch2_count_window']
total = n1 + r1 + r2
print(f'滚动窗口比例: NEW1={n1}  RCH1={r1}  RCH2={r2}  (spec NEW1:RCH = 6:4, RCH1:RCH2 = 1:1)')
if total > 4:
    n1_ratio = n1 / total
    if n1_ratio > 0.65:
        print(f'⚠️ ⚠️ 比例偏差已触发：NEW1 占比 {n1_ratio*100:.0f}%（spec ≤ 60%），需在 GROW.md 追踪节标记「偏差中」并记录恢复策略')
    elif n1_ratio > 0.6:
        print(f'⚠️ 比例偏差预警：NEW1 占比 {n1_ratio*100:.0f}%，接近上限，后续轮次注意 enrich 配比')
    else:
        print(f'✅ NEW1:RCH 比例合规')
else:
    print(f'(窗口累计 {total} 轮，数据不足不做比例判定)')
```

**第三步：10 倍上限检查**

每轮检查页面总数是否触及兜底上限。若达到，立即退出 Phase 3（终止当前类型扩张，不新建也不 enrich）：

```python
import json
s = json.load(open('local/state/grow_state.json'))
limit = s.get('phase3_page_limit_10x', 0)
if limit > 0:
    d = json.load(open('docs/wiki/pages.json'))
    entries = {k: v for k, v in d['pages'].items()
               if v.get('type') not in ('chapter', 'overview', 'list')}
    if len(entries) >= limit:
        raise SystemExit(f'=== 10 倍上限触发：{len(entries)} >= {limit} → 进入 3.1-Z 总结')
```

**第四步：null-guard**

若 `current_type is None` → 类型队列已空，触发 3.1-X 退出条件检查。

**第五步：决定本轮任务类型**

优先级规则（按序，第一个命中即决定）：

| 优先级 | 条件 | 本轮 gene | 说明 |
|--------|------|----------|------|
| 1a | `rounds_since_last_evv5 >= evv5_interval` 且 `rounds_since_last_discover >= discover_periodic_interval` | `EVV5+SCN28` | 两者同时到期，合并执行 |
| 1b | `rounds_since_last_evv5 >= evv5_interval` | `EVV5` | schema 周期检查 |
| 2 | `rounds_since_last_discover >= discover_periodic_interval` 或 `queue_size < discover_queue_threshold` | `SCN28` | 候选补充 |
| 3 | `rounds_since_last_w5 >= w5_interval` | `W5-REFLECT` | 强制质量反思 |
| 4 | 滚动窗口内 `new1_count_window > rolling_new1_max` | `RCH1` 或 `RCH2` | 比例纠偏强制 enrich（见注） |
| 5 | `stub% >= 20%` | `RCH1` 或 `RCH2` | 强制 enrich 5 页（见注） |
| 6 | 默认 | `NEW1` | 新建 5 页（basic 档）|

> **gene 枚举**（Phase 3）：`NEW1` / `RCH1` / `RCH2` / `SCN28` / `EVV5` / `EVV5+SCN28` / `W5-REFLECT` / `BLK3` / `RFT`。
> 日志 frontmatter 的 `gene` 字段必须是以上枚举值之一。
>
> **enrich 内 RCH1/RCH2 子决策**（优先级 4/5 触发时）：
> - `rch1_count_window <= rch2_count_window` → 本轮用 `RCH1`（内容增补）
> - `rch1_count_window > rch2_count_window` → 本轮用 `RCH2`（质量升档）
> - 单类不超 `rolling_rch1_max`（默认 2）/ `rolling_rch2_max`（默认 2）
>
> **W5-REFLECT 轮**（优先级 3）：W5 不抢占 EVV5 和 discover，仅在前两者均未到期时触发。
> W5 轮独立于 6:4 比例之外，不计入窗口计数。
>
> **RFT（restructure）轮**：不作为独立轮次优先级触发。
> 在 RCH1/RCH2 轮内，若当前 enrich 的页面 enrich 次数 ≥ 3，附带执行 restructure。
>
> **BLK3（wikify）轮**：不计入 6:4 比例，在类型关闭时触发（见 3.1-E），
> 不在此决策矩阵中作为独立优先级。

**第六步：窗口计数更新**

每轮确定 gene 后，更新滚动窗口计数器：

```python
import json
s = json.load(open('local/state/grow_state.json'))
gene = "{{本轮 gene}}"
window_size = s['thresholds']['rolling_window_size']
current_round = s['counters']['current_round']

# 将本轮 gene 加入 last_10_genes 队列
s['last_10_genes'].append(gene)
if len(s['last_10_genes']) > window_size:
    removed = s['last_10_genes'].pop(0)
    # 被移出窗口的如果是 NEW1/RCH1/RCH2，对应计数减 1
    if removed == 'NEW1':
        s['counters']['new1_count_window'] = max(0, s['counters']['new1_count_window'] - 1)
    elif removed == 'RCH1':
        s['counters']['rch1_count_window'] = max(0, s['counters']['rch1_count_window'] - 1)
    elif removed == 'RCH2':
        s['counters']['rch2_count_window'] = max(0, s['counters']['rch2_count_window'] - 1)

# 将本轮 gene 加入窗口计数（仅 NEW1/RCH1/RCH2 计入比例）
if gene == 'NEW1':
    s['counters']['new1_count_window'] += 1
elif gene == 'RCH1':
    s['counters']['rch1_count_window'] += 1
elif gene == 'RCH2':
    s['counters']['rch2_count_window'] += 1

json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

**第七步：决定后的动作**

- `NEW1` → 本轮建 5 页 basic，**逐页串行**：每页完整执行 NEW1 流程（corpus_search → 写作 → frontmatter），
  写完一页后 `sleep 1`，再写下一页；禁止并行。
- `RCH1` → 从 `logs/butler/queue.md` 选质量最低的页面追加内容，本轮处理 5 页，
  **逐页串行**：每页完成后 `sleep 1`；禁止并行。
- `RCH2` → 从 `logs/butler/queue.md` 选质量最低的页面质量升档，本轮处理 5 页，
  **逐页串行**：每页完成后 `sleep 1`；禁止并行。
- `SCN28` / `EVV5` / `W5-REFLECT` → 各自的标准流程
- `BLK3` → 类型完成后执行（见 3.1-E），不走此决策矩阵

**第八步：日志 frontmatter 扩展**

```yaml
---
round: {{N}}
date: {{YYYY-MM-DD}}
phase: "3.1"
current_type: {{type}}
gene: {{gene}}                  # 必须是 Phase 3 gene 枚举值
type_round: {{N}}
ratio_window: "{{new1_count}}N/{{rch2_count}}R"   # 新增：用于追踪 6:4 比例
new_candidates: {{N}}           # 仅含 SCN28 的轮
w5_findings: {{N}}              # 仅 W5-REFLECT 轮，本轮发现的重要问题数
pages: [{{slug1}}]
result: accept
---
```

**第九步：EXIT-GATE 通过后更新 state**

```python
import json

s = json.load(open('local/state/grow_state.json'))
gene = "{{本轮 gene}}"
new_candidates = None

s['counters']['current_round'] += 1
s['counters']['type_round'] += 1

if 'EVV5' in gene:
    s['counters']['rounds_since_last_evv5'] = 0
else:
    s['counters']['rounds_since_last_evv5'] += 1

if gene == 'W5-REFLECT':
    s['counters']['rounds_since_last_w5'] = 0
else:
    s['counters']['rounds_since_last_w5'] += 1

if 'SCN28' in gene:
    s['counters']['rounds_since_last_discover'] = 0
    if new_candidates is not None:
        if new_candidates < s['thresholds']['type_close_new_candidate_min']:
            s['counters']['discover_streak_low'] += 1
        else:
            s['counters']['discover_streak_low'] = 0
else:
    s['counters']['rounds_since_last_discover'] += 1

s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

**第十步：state 与页面文件同批 commit**

```bash
git add local/state/grow_state.json docs/wiki/pages.json logs/gene-express/{{本轮日志}}
bash wiki/scripts/skill_commit.sh "R{{N}}: {{gene}} {{type}} {{slug}}"
```

---

### 3.1-C 每轮 EXIT-GATE（必做，不可跳过）

> 同 Phase 2 的五门检查体系，以下仅说明与 Phase 2 的差异点。
> 未列出的检查项完全复用 Phase 2 2.1-C 的对应内容。

#### G1 · 内容完整性

完全同 Phase 2（字数缩减检测、关键节丢失检查）。无变化。

#### G2 · 格式与质量重点检查

差异点：

| 编号 | Phase 2 版本 | Phase 3 版本 |
|------|-------------|-------------|
| **E2** | 质量档位达到 **standard** | 质量档位达到 **basic**（NEW1 新建页）|
| E1/E3/E4/E5 | 不变 | 不变 |
| E6 | 正文规范通过（LNT14）| 不变 |
| E7 | blockquote 均有 PN 标注 | 不变 |
| **新增 E8** | （无）| **（RCH2 轮附加）append-only 约束**：旧版所有节标题在新版中均有对应位置 |

**E2 检测脚本**：

```python
import json
# 对本轮新建页：检查 quality 字段是否 >= basic
pages = json.load(open('docs/wiki/pages.json'))
for slug in {{本轮页面列表}}:
    q = pages['pages'].get(slug, {}).get('quality', '')
    assert q in ('basic', 'standard', 'featured', 'premium'), f'{slug}: quality={q} 未达标'
```

**E8 检测（仅 RCH2 轮）**：

```bash
# 对比 enrich 前后版本中节标题的差异
# 旧版节标题必须在新版中都有对应位置
page_file=$(find docs/wiki/pages -name "{{slug}}.md" | head -1)
git diff HEAD -- "$page_file" | grep "^\+## " | while read line; do
  section=$(echo "$line" | sed 's/^\+//')
  if ! git show HEAD:"$page_file" | grep -q "$section"; then
    echo "FAIL: 新增节标题 '$section' 不在旧版中"
  fi
done
```

补充检查项同 Phase 2（PN 格式、wikilink 截断、label 重名、段落超长、破折号密度）。无变化。

#### G3 · 写作质量

同 Phase 2。未因 basic 档位降低而放宽——basic 只是篇幅和深度要求降低，但引文准确性和语言质量不降低。

#### G4 · 记录完整性

同 Phase 2。无变化。

#### G5 · 系统集成

同 Phase 2（每 5 页抽查 1 页）。无变化。

#### Restructure 附加检查（RCH2 轮 enrich ≥ 3 次页面的安全约束）

在标准 EXIT-GATE 全部通过后，对本次 RCH2 轮中触发了 restructure 的页面执行：

| 检查项 | 检测方式 | 处置 |
|--------|---------|------|
| 新旧字数比 ≥ 90% | 新旧版本字数对比 | FAIL → 回滚 |
| 旧版所有节标题在新版有对应位置 | `git diff` 检测 | FAIL → 回滚 |
| restructure 变动 > 100 行 | `git diff --stat` | Warning → 人工确认后再提交 |
| restructure 前 git snapshot 存在 | `git stash list` 或手动备份 | 缺失 → 补做 snapshot 再继续 |
| restructure 后 EVV5 验证 | `QUO22` / `CHK6` 抽样检查 | 发现批量问题 → 修复后再提交 |

> restructure 安全约束继承自 `butler-phased-strategy-seed.md §多次 Enrich 后的逻辑整理`，
> 具体规则（字数 ≥ 90%、旧节保留、100 行人确、snapshot 强制）不得绕过。
> 单次 restructure 变动的页面 ≤ 3 页，超出则分多轮执行。

---

### 3.1-D 每轮日志

格式完全复用 Phase 2 2.1-D 的日志模板。文件名和 frontmatter 按 Phase 3 规则：

**文件命名**：`{YYYY-MM-DD}-R{N}-{gene}-{type}-{slug或摘要}.md`

例：`2026-06-01-R201-NEW1-concept-sigmoid-function.md`、`2026-06-02-R202-RCH2-concept-batch-enrich.md`

**gene 枚举值**（Phase 3 版本）：

Phase 3 有效的 gene 值：`NEW1` / `RCH1` / `RCH2` / `SCN28` / `EVV5` / `EVV5+SCN28` / `W5-REFLECT` / `BLK3` / `RFT`

> `RFT` 只在 enrich 页面 ≥ 3 次、触发 restructure 的 RCH1/RCH2 轮次中使用。
> 一个轮次同时做了 enrich 和 restructure（同一页）→ 日志 gene 填 `RCH1` 或 `RCH2`，在备注中注明 restructure。

**日志 frontmatter**（与 Phase 2 区别处标 `★`）：

```yaml
---
round: {{N}}
date: {{YYYY-MM-DD}}
phase: "3.1"                          # ★
current_type: {{type}}
gene: {{gene}}                        # ★ 必须是 Phase 3 gene 枚举值
type_round: {{N}}
ratio_window: "{{new1_count}}N/{{rch2_count}}R"   # ★ 新增
new_candidates: {{N}}                 # SCN28/W5-REFLECT 轮必填
w5_findings: {{N}}                    # W5-REFLECT 轮必填
pages: [{{slug1}}, {{slug2}}]
result: accept
---
```

日志正文格式（EXIT-GATE 记录表）同 Phase 2 2.1-D。

---

### 3.1-E 类型完成后 Wikify

完全复用 Phase 2 2.1-E 的流程和脚本：

1. 对该类型所有页面执行 `BLK3-wikilink-pass`
2. 补录 `record_revision.py`
3. 扫描断链入队
4. 重建 backlinks
5. 写日志（gene: `BLK3`）
6. 关闭类型并更新 state

关闭类型时 state 更新脚本（同 Phase 2，仅 grow_phase 检查变为 `3.1`）：

```python
import json
s = json.load(open('local/state/grow_state.json'))
closed_type = s['current_type']
d = json.load(open('docs/wiki/pages.json'))
final_count = sum(1 for v in d['pages'].values() if v.get('type') == closed_type)

s['closed_types'].append({
    'type': closed_type,
    'closed_at_round': s['counters']['current_round'],
    'final_count': final_count,
})
s['type_queue'] = [t for t in s['type_queue'] if t != closed_type]
s['current_type'] = s['type_queue'][0] if s['type_queue'] else None
# 重置所有类型级计数器
s['counters']['type_round'] = 0
s['counters']['discover_streak_low'] = 0
s['counters']['rounds_since_last_evv5'] = 0
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

类型关闭时**不执行 EVV6**（与 Phase 2 不同）。Phase 3 的 EVV6 在 3.1-Z-0 整体评审时做，不在每类型关闭时独立执行。

---

### 3.1-F Restructure（触发式）

> **执行时机**：在 RCH2 轮中，若 enrich 的页面 enrich 次数 ≥ 3，在执行 enrich 后附带执行 restructure。
> **不设为独立轮次**。restructure 日志合并写入同一 RCH2 日志中。

**检测脚本**（在 RCH2 轮 pre-flight 阶段执行）：

```bash
# 检查当前类型的页面中 enrich 次数 ≥ 3 的页面
# enrich 次数从 pages.json 中的 enrich_count 字段获取（若存在），
# 或从 revision history 中统计
python3 -c "
import json
s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))
target_type = s['current_type']
candidates = []
for slug, info in d['pages'].items():
    if info.get('type') != target_type:
        continue
    ec = info.get('enrich_count', 0)
    if ec >= 3:
        candidates.append((slug, ec))
candidates.sort(key=lambda x: -x[1])  # 最多 enrich 的优先
print(f'需 restructure 的页面（{target_type}）:')
for slug, ec in candidates:
    print(f'  {slug} (enrich {ec}x)')
"
```

**restructure 操作步骤**：

1. `git stash` 创建当前工作区快照
2. 备份目标页面（`page_file=$(find docs/wiki/pages -name "{slug}.md" | head -1); cp "$page_file" "$page_file.rft.bak"`）
3. 执行 restructure：
   - 合并重复内容（多次 enrich 追加的同义段落）
   - 按模板重排节的顺序
   - 消除冗余句（同一事实在不同节出现多次）
   - 散落正文中的事实归入对应节
4. 安全约束检查（见 3.1-C Restructure 附加检查）
5. 所有检查通过 → 覆盖原文件，删除 `.bak`
6. 任何检查 FAIL → `git checkout` 恢复，删除 `.bak`

**日志**（合并入 RCH2 轮日志）：

在 RCH2 日志的「执行摘要」中注明：

```
## 执行摘要

enrich: {{slug}}（standard→featured）
restructure: {{slug}}（enrich 4 次，合并 2 段重复内容，重排节顺序）
```

---

### 3.1-G W5 反思（每 29 轮强制）

> 来自 `butler-phased-strategy-seed.md §Phase 3` 的要求：
> 每 mod 29 轮强制 W5 反思，专项扫描批量错误模式。

**触发**：决策矩阵优先级 3（`rounds_since_last_w5 >= w5_interval`）。

**W5 反思内容**（按优先级扫描）：

1. **破折号滥用** — 扫描当前类型全部页面的破折号密度（`LNT2`）
2. **AI 链式表达** — 扫描"此外…不仅…还…"等模式（`CHK6-C3`）
3. **无 PN 断言** — 扫描叙述段中缺少 PN 引注的句子（`QUO22`）
4. **截断 wikilink** — 扫描 `[[...` 但未闭合的 wikilink（`LNT9`）
5. **批量格式错误** — 扫描当前类型高频错误模式

**发现问题的处理**：

```
发现批量错误模式
  → 写成新 gene 或更新现有 gene
  → 对立即可执行的存量问题执行批量修复
  → 记录到日志（w5_findings 计数）
  → 下轮 W4 评估在门控中加入该检查
```

路径继承自策略 seed 的「纠错 gene 演化机制」：

```
QLT11/12（发现废话/抽查）
LNT1-13（格式检查）      → FIX1-25（批量修复）→ RUL1（错误→规则）→ CHK7（新页检查门）
CHK6（合规扫描）
```

**日志**：

- gene: `W5-REFLECT`
- frontmatter 强制填写 `w5_findings`（本轮发现的重要问题数）
- EXIT-GATE 只需执行 G4（记录完整性），跳过 G1/G2/G3/G5
- W5 轮不计入 6:4 滚动窗口计数

---

### 3.1-X 退出条件

Phase 3 在以下任一条件满足时退出。两个条件是**或**关系——任意一个先达到即触发。

#### 条件 A：候选枯竭（优先退出）

当以下条件同时满足时，判定全类型候选基本枯竭：

| 条件 | 阈值 |
|------|------|
| 连续 discover 轮次 3 轮 | 全类型新候选合计 < 5 条 |
| 类型队列已空（`current_type is None`）| 所有类型均已关闭或尝试过扩张 |
| 最近 3 轮 discover 中无新类型候选 | 无新增 type 信号 |

触发候选枯竭 → 进入 3.1-Z 总结流程。

#### 条件 B：10 倍上限兜底

当页面总数（不含 chapter/overview/list）达到 Phase 2 结束时页面总数的 10 倍时，立即停止扩张。

```bash
python3 -c "
import json
s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))
entries = {k:v for k,v in d['pages'].items() if v.get('type') not in ('chapter','overview','list')}
limit = s.get('phase3_page_limit_10x', 0)
print(f'当前词条: {len(entries)} / 上限: {limit}')
if len(entries) >= limit:
    print('=== 10 倍上限触发 ===')
"
```

触发 10 倍上限 → 进入 3.1-Z 总结流程。

#### 兜底循环保护

若两者均未触发但 butler 连续 5 轮进入 `W5-REFLECT` 或 `SCN28` 且单轮产出 < 3 条（即既无法新建也无法 enrich）→ 判定 Phase 3 异常终结，进入 3.1-Z 总结记录异常原因。

---

### 3.1-Z 总结报告

> 类比 Phase 2 2.1-Z。在退出条件触发后执行。
> **产出文件**：`local/memory/grow_phase3_summary.md`

#### 3.1-Z-PHQ Phase 级综合质检

在汇总日志之前，执行 `$MEMEX_ROOT/ref/spec/workflow-phase-quality-check.md`。
产出：`logs/grow/phase-quality-check/{YYYY-MM-DD}-phase3-phq.md`

#### 3.1-Z-0 EVV6 全库评审

对 Phase 3 期间所有活跃类型（非 Phase 2 已关闭且在 Phase 3 未触及的类型可跳过）执行一轮 EVV6。

- 每种类型写独立日志（`gene: EVV6`），EXIT-GATE 只需 G4
- 记录各类型均分及与 Phase 2 EVV6 的对比

| 类型 | Phase 2 EVV6 | Phase 3 EVV6 | 变化 | 备注 |
|------|-------------|-------------|------|------|
| {{type}} | {{score}} | {{score}} | ±{{delta}} | {{说明}} |

#### 3.1-Z-A 汇总轮次统计

```bash
# Phase 3 轮次总量
ls logs/gene-express/ | grep -c "^[0-9]"
# NEW1 轮次
grep -l "gene: NEW1" logs/gene-express/*.md 2>/dev/null | wc -l
# RCH2 轮次
grep -l "gene: RCH2" logs/gene-express/*.md 2>/dev/null | wc -l
# 实际 NEW1:RCH2 比例
```

#### 3.1-Z-B 复盘

回顾五项（同 Phase 2 2.1-Z-B）：
1. **Gene 层**：Phase 3 新增/修改的 gene
2. **流程层**：EXIT-GATE 高频 FAIL 分析
3. **模板层**：各类型 schema 修订意见
4. **新类型发现**：Phase 3 discover 有无新类型候选
5. **规范层**：GROW.spec.md 歧义或缺失

#### 3.1-Z-C 写入总结文档

```markdown
---
wiki: {{wiki-name}}
phase3_completed: {{YYYY-MM-DD}}
exit_reason: candidate_depletion / page_limit / abnormal
butler_round_start: R{{N_start}}
butler_round_end: R{{N_end}}
---

# Phase 3 深度扩张总结

## 基本统计

| 指标 | 数值 |
|------|------|
| Phase 3 总轮次 | {{N}} |
| 新建词条数（NEW1）| {{N}} |
| enrich 轮次（RCH2）| {{N}} |
| 实际 NEW1:RCH2 比例 | {{N}}:{{N}} |
| discover 轮次 | {{N}} |
| W5 反思轮次 | {{N}} |
| restructure 触发次数 | {{N}} |
| wikify 轮次 | {{N}} |
| 词条总数（Phase 3 结束）| {{N}} |
| stub% | {{%}} |
| featured+% | {{%}} |

## 类型扩张数据

| 类型 | Phase 2 页数 | Phase 3 新增 | 结束页数 | 关闭轮次 |
|------|------------|------------|---------|---------|
| {{type}} | {{n}} | {{n}} | {{n}} | R{{N}} |

## EVV6 对比

| 类型 | Phase 2 | Phase 3 | 变化 |
|------|---------|---------|------|
| {{type}} | {{s2}} | {{s3}} | ±{{d}} |

## 退出原因

{{候选枯竭 / 10 倍上限 / 异常终结 的具体说明}}

## 对 Phase 4 的启示

{{基于 Phase 3 实践的归纳}}

## 下一阶段判断

| 条件 | 下一步 |
|------|--------|
| stub% < 5% | **进入 Phase 4**（洞察层）|
| 候选枯竭但质量未达标 | **Phase 3.2：集中提质**（6:4 → 2:8，以 enrich 为主）|
| 上限触发但候选未枯竭 | **Phase 3.2：继续扩张**（维持 6:4，更换语料源后继续）|
```

#### 3.1-Z-X 验收标准

- [ ] PHQ 日志存在，高优先级问题已修复
- [ ] 所有类型有 EVV6 均分记录（3.1-Z-0）
- [ ] `grow_phase3_summary.md` 存在且无 `{{占位符}}`
- [ ] 退出原因明确
- [ ] 下一阶段判断结论清晰
- [ ] `butler.json` 中 `grow_phase` 已按判断结论更新为 `4` 或 `3.2`

---

> **Phase 3 完成后**：凭总结报告的「下一阶段判断」决定进入 Phase 4（全库体检）或 Phase 3.2（集中提质）。

---

## Phase 4：全库体检与体系固化（Quality Audit）

> **目标**：消化 Phase 3 积累的质量债，固化类型体系，整合链接结构。
> **本 Phase 不扩页面数量**——所有操作以发现、修复、反思、链接为主。
> 无滚动窗口计数器（不建新页，比例控制机制不适用）。
>
> **启动前提**：Phase 3 总结报告（`local/memory/grow_phase3_summary.md`）存在，
> 各类型 EVV6 均分已记录，Phase 3 退出原因明确。

> **【Commit 约定】Phase 4 无滚动轮次，按子任务粒度 commit。**
> - **每个子任务（4-0/4-A/4-B/4-C/4-D/4-E/4-Z）完成后立即 commit**，不跨子任务积压
> - **4-B Fix 轮**：每修复一批（同一类型或同一问题类别）后 commit，不攒多天再提交
> - **commit 格式**：`bash wiki/scripts/skill_commit.sh "phase4/{{subtask}}: {{一句话描述}}"`
>   例如：`phase4/4-B: fix P1 幻觉 3 处 (person)`、`phase4/4-C: EVV6 反思 person/concept`
> - **产出文件 commit 范围**：修改的页面 + 对应 `logs/grow/phase4/` 记录文件 + `pages.json`（如有变更）

---

### 4-0 Phase 3 遗留任务扫描（先于体检执行）

> **分桶结构检查**（Phase 4 启动时执行一次，`LNT16`）：
> `python3 wiki/scripts/lint_bucket_structure.py --fix`

**目标**：在执行全库 Lint 扫描之前，回顾 Phase 3 全程 gene-express 日志，
提取各轮总结中"提到过但未完成"的工作项，判断是否纳入本次 Phase 4 执行计划。

#### 扫描方法

```bash
# 1. 定位 Phase 3 期间的日志文件（按起始轮次范围过滤）
#    Phase 3 轮次范围从 grow_state.json 的 phase3_start_round 读取
PHASE3_ROUNDS=$(python3 -c "
import json
s = json.load(open('local/state/grow_state.json'))
start = s.get('phase3_start_round', '')
end   = s.get('phase3_end_round', '')
print(f'Phase 3 轮次范围: R{start} – R{end}')
")
echo "$PHASE3_ROUNDS"

# 2. 从日志文件中提取"遗留任务"相关语句
#    常见标记：「下一步」「待办」「建议」「未完成」「TODO」「留待」「后续」「Phase 4」
grep -h -n "下一步\|待办\|建议\|未完成\|TODO\|留待\|后续\|Phase.4\|跳过\|本轮未" \
    logs/gene-express/*.md 2>/dev/null \
  | grep -v "^Binary" \
  | sort > logs/grow/phase4/phase3-unfinished-raw.txt

wc -l logs/grow/phase4/phase3-unfinished-raw.txt
```

#### 处置决策矩阵

逐条阅读提取结果，按以下逻辑分类：

| 分类 | 判断标准 | 处置 |
|------|---------|------|
| **A 已覆盖** | 4-A lint 套件（4-A-1/4-A-2/4-A-3）会自动检查此项 | 标记「已覆盖」，跳过 |
| **B 有价值** | 具体且有改善空间，属于 P1/P2 质量问题 | 加入 `logs/grow/phase4/unfinished-backlog.md`，4-B 优先处理 |
| **C 可选** | 改进有益但不紧迫（P3），不影响进入 Phase 5 | 加入 housekeeping 队列 |
| **D 已过时** | Phase 3 结束时已自然解决，或被新决策取代 | 直接丢弃，不记录 |

#### 输出文件

```markdown
<!-- logs/grow/phase4/unfinished-backlog.md -->
# Phase 3 遗留任务 Backlog

生成时间: {{date}}
扫描范围: Phase 3 logs/gene-express/（共 N 个日志文件）

## B 类——纳入 4-B 执行（优先级降序）

- [ ] 来源: R045 日志「…原文摘录…」→ 处置方案: …
- [ ] …

## C 类——housekeeping（可选）

- …

## 已标记跳过（A/D 类，仅供参考）
…
```

#### 执行要点

- **本步骤只读**，不修改任何页面
- B 类条目计入 4-B 工作量估算；若 B 类 ≥ 5 项，4-B 须优先消化遗留任务再处理新 Lint 发现
- 若 Phase 3 轮次日志不完整（< 80% 轮次有日志），在报告中注明覆盖缺口

- [ ] `logs/grow/phase4/phase3-unfinished-raw.txt` 已生成
- [ ] `logs/grow/phase4/unfinished-backlog.md` 已生成，B/C 类条目已分类
- [ ] B 类条目数量已记录（影响 4-B 优先级排序）

```bash
git add logs/grow/phase4/phase3-unfinished-raw.txt logs/grow/phase4/unfinished-backlog.md
bash wiki/scripts/skill_commit.sh "phase4/4-0: Phase 3 遗留任务扫描完成（B类 N 项）"
```

---

### 4-A 全库 Lint 扫描（体检）

**目标**：对全库所有非 chapter 词条执行覆盖式扫描，产出优先级分级问题清单。
所有 gene 以报告/dry-run 模式运行，**本节不修改任何文件**。

```bash
# 统一产出目录
mkdir -p logs/grow/phase4
echo "# Phase 4 Lint Audit — $(date +%F)" > logs/grow/phase4/lint-audit.md
```

#### 4-A-1 格式规范性扫描（所有 wiki 必跑）

检查页面结构、标点、引注格式、frontmatter 完整性等机械性规范问题。

| Gene | 检查内容 | 关键输出 |
|------|---------|---------|
| `CHK14` | 零 PN 引注检测（实质内容页全量扫描） | 零 PN 页面清单（按类型分组 + 处理建议）|
| `QUO7` | PN 引注格式（半角括号、合并 PN、格式违规）| 违规行列表 |
| `FIX24` | PN 定义格式与不当赋号 | 异常章节列表 |
| `LNT3` | Frontmatter 完整性（必填字段缺失）| 缺字段页面列表 |
| `LNT14` | 空 wikilink（`[[]]` 或目标不存在）| 断链列表 |
| `LNT2` | 标点格式（全半角混用、多余空格等）| 问题行列表 |
| `HKP22` | 基础格式巡检（含质量分布快照）| 汇总报告 |
| `CHK6` | wiki 页面全量合规（C1–C9）| 合规报告 |
| `FLD1` | description 字段为空或占位值 | 缺失页面列表 |
| `FIX8` | 内容特征词 vs 类型声明一致性 | 误分类候选列表 |
| `compute_quality.py --report` | 全库质量分布（stub/basic/…/premium）| 基准快照，写入 `logs/grow/phase4/quality-baseline.md` |

> **CHK14 阈值**：零 PN 实质内容页 ≥ 5 页 → 本轮 Phase 4 质检不通过，须修至低于阈值方可继续。

#### 4-A-2 幻觉专项扫描（所有 wiki 必跑）

> 完整幻觉基因总览及调度建议见 `skills/gene/summary/hallucination-detection.md`。
> 本节按其 H1/H2/H3 分类执行 Phase 4 全库扫描，重型基因可按抽样比例运行。

**抽样约定**：
- 全量扫描：全库所有非 chapter 词条
- 抽样扫描（适用于 WU ≥ 40 的重型基因）：按词条总数的 20–30% 随机抽取，
  优先抽 stub/basic 档、enrich 次数多的页面；结果外推估算全库问题密度

---

**H1 · 引文幻觉**（字符串级，最危险，优先执行，建议全量）

| Gene | WU | 覆盖 | 检查内容 |
|------|-----|------|---------|
| `COR9` | 60 | 全量 | 所有 blockquote/引号做字符串级原文验证，输出 `FABRICATED_QUOTE` 列表 |
| `CHK8` | 25 | 全量 | 引文五维合法性门控（PN 格式/章节存在/内容匹配/句子完整/主题相关）|
| `FIX9` | 40 | 抽样 20% | PN 定位 → 发言人归因 → 引文原文存在性三层审计，发现即修复 |

---

**H3 · 归因幻觉**（PN 与引文语义一致性）

| Gene | WU | 覆盖 | 检查内容 |
|------|-----|------|---------|
| `QUO6` | 15 | 全量 | blockquote 中 PN 值与语料实际段落是否一致 |
| `QUO10` | 20 | 全量 | PN 所指原文段落与引文内容语义吻合度（捏造时 PN 往往无法对齐）|
| `QUO23` | 20 | 抽样 30% | 正文行内 PN：断言句关键词在对应段落的覆盖率 |
| `QUO24` | 30 | 抽样 20% | 批量 PN 标注与 corpus 实际内容一致性，检测文字错位/段落漂移 |

QUO23 四类结果：

| 结果 | 含义 | 处置优先级 |
|------|------|----------|
| `ok` | PN 准确，断言与语料一致 | — |
| `wrong_pn` | 有更好的 PN，当前引注偏离 | P2 |
| `no_citation_needed` | 概括性陈述，无需精确 PN | P3（删去 PN 即可）|
| `not_in_corpus` | 全书几乎无对应内容，疑为书外知识 | **P1（幻觉）** |

---

**H2 · 事实幻觉**（陈述性内容可信度，抽样为主）

| Gene | WU | 覆盖 | 检查内容 |
|------|-----|------|---------|
| `QUO22` | 40 | 全量 | 叙述句/PN 比 > 5 的页面（大量裸断言），比例 > 40% 列为 P1 |
| `RSN3` | 40 | 抽样 20% | 跨篇章扫描矛盾/时间矛盾/数量矛盾，标记疑似幻觉陈述 |
| `KLG4` | 50 | 抽样 20% | 随机+分层抽样，逐条对照原文评估断言准确率/召回率 |

---

**文风异常**（AI 写作模式残留，全量，补充项）

| Gene | WU | 检查内容 |
|------|-----|---------|
| `FIX6` | — | 链式推理残留："由此可见""综上所述""这说明了"等 AI 推导句式 |
| `QLT9` | — | 废话污染：空洞定性（"是一个重要人物"）、无信息增量评价句 |

---

**幻觉扫描产出**：写入 `logs/grow/phase4/hallucination-report.md`，按 H1/H2/H3 分节，
P1 条目（FABRICATED_QUOTE、not_in_corpus、裸断言密度超标页面）单独汇总至文件头。

> **强制停轮阈值**（进入 4-B 前检查，any-of）：
> - H1：`COR9` 或 `FIX9` 发现 `FABRICATED_QUOTE` ≥ 3 条，**或**
> - H2：`QUO22` 裸断言密度 > 40% 页面 ≥ 3 页，**或**
> - H2：`QUO23` `not_in_corpus` ≥ 5 条，**或**
> - 文风：`FIX6` 命中 ≥ 10 处
>
> 触发任一条件 → 4-B 必须先修幻觉，再处理其他问题。

#### 4-A-3 语料自适应套件（按语料性质追加）

从 `local/config.md` 读取 `CORPUS_TYPE`（若无则人工判断），按下表追加运行：

| 语料类型 | 追加 Gene | 原因 |
|---------|----------|------|
| 史书 / 历史叙事 | `LNT1`（段落格式）、`NER1`（人名消歧）| 人名异体字混用、段落碎片化 |
| 科技 / 学术 | `LNT1`（段落格式）、`LNT15`（::: 区块格式）| 代码块/公式块格式问题多 |
| 文学 / 人文 | `HKP31`（破折号滥用）、`LNT11`（脚注完整性）| 文风问题、脚注引用缺失 |
| 多语混合 | `LNT12`（非拉丁字符 OCR 核验）| 字符误认风险 |

> 4-A-2 已覆盖幻觉检测（QUO22/QUO23/FIX6/QLT9），本套件不重复追加。

#### 4-A-4 问题汇总与优先级分级

**Workflow 加速**：4-A-1（格式扫描）、4-A-2（幻觉扫描）、4-A-3（语料自适应）三项完全独立，可并行执行：

```
Workflow({scriptPath: "$MEMEX_ROOT/ref/workflows/phase4-lint-parallel.js"})
```

该脚本通过 `parallel` barrier 同时分发三项扫描到三个 agent，合并结果写入 `logs/grow/phase4/lint-audit.md`。

合并 4-A-1 / 4-A-2 / 4-A-3 所有输出，写入 `logs/grow/phase4/lint-audit.md` 头部：

| 优先级 | 标准 | 处理 |
|--------|------|------|
| P1 | 影响正确性（幻觉、PN 错误引用、`not_in_corpus` 断言）| 4-B 优先修复，不可带入 Phase 5 |
| P2 | 影响完整性（frontmatter 缺字段、空 wikilink、`wrong_pn`）| 4-B 修复 |
| P3 | 影响格式（标点、破折号、`no_citation_needed` PN）| 4-B 酌情修复，可降级至 housekeeping |

- [ ] `logs/grow/phase4/lint-audit.md` 已生成，包含各 gene 输出摘要
- [ ] `logs/grow/phase4/hallucination-report.md` 已生成，P1 条目已汇总至头部
- [ ] `logs/grow/phase4/quality-baseline.md` 已生成（4-Z 对比用）
- [ ] P1/P2/P3 问题数已统计，强制停轮阈值已核查
- [ ] CHK14 零 PN 实质内容页 < 5 页（≥ 5 页则 4-B 须优先补注）

```bash
git add logs/grow/phase4/lint-audit.md logs/grow/phase4/hallucination-report.md logs/grow/phase4/quality-baseline.md
bash wiki/scripts/skill_commit.sh "phase4/4-A: Lint 扫描完成（P1=N, P2=N, P3=N）"
```

---

### 4-B 问题归类与系统性修复（Fix 轮）

**核心判断**：问题是个案还是系统性？

```
问题清单
  ├── 个案（同类 < 3 处）→ 当轮直接修复
  └── 系统性（同类 ≥ 3 处）→ 判断根因
        ├── 模板 / 约定问题 → 修改 local/template/<type>-schema.md + LAW.md → 批量修复
        └── memex 框架问题 → 提交 RFC，等 ADM2 落地后再修复（记录为 blocked）
```

#### 4-B-1 幻觉强制停轮规则

若 4-A-2 强制停轮阈值触发（any of 三条）：
- Layer 1 `not_in_corpus` ≥ 5 条，**或**
- Layer 2 P1（裸断言密度 > 40%）页面 ≥ 3 页，**或**
- Layer 3 `FIX6` 命中 ≥ 10 处

则按以下步骤处理，**优先于其他 Fix 任务**：

1. **立即暂停 Fix 轮**，不继续修其他问题
2. 定位对应类型的模板（`local/template/<type>-schema.md`）
3. 检查模板是否缺少"每句有据"铁律约束（RCH1/RCH2 铁律节）
4. 补充模板约束后，**重新执行 4-A-2 扫描确认收敛**
5. 收敛后继续修复

#### 4-B-2 Fix 轮执行记录

每轮 Fix 写入 `logs/gene-express/YYYY-MM-DD-R{R}-FIX-phase4-NNN.md`，frontmatter：

```yaml
---
phase: "4-B"
date: YYYY-MM-DD
gene: FIX
p1_fixed: N
p2_fixed: N
p3_fixed: N
template_revised: true/false   # 是否触发模板修订
rfc_filed: true/false          # 是否提交 RFC
blocked_items: N               # 待 RFC 落地才能修复的问题数
---
```

#### 4-B-3 完成条件

- [ ] 所有 P1 问题已修复或记录为 blocked（附 RFC 编号）
- [ ] 所有触发模板修订的系统性问题已更新对应 `local/template/`
- [ ] 触发 RFC 的 memex 问题已提交，编号记入 `logs/grow/phase4/lint-audit.md`
- [ ] `logs/grow/phase4/fix-summary.md` 存在，记录修复前后 P1/P2 数量对比

> **4-B Commit 节律**：每修复一批（同类型或同问题类别）立即 commit，不积压多天。

```bash
# 每轮 Fix 完成后
git add docs/wiki/pages.json docs/wiki/pages/ local/template/ logs/grow/phase4/
bash wiki/scripts/skill_commit.sh "phase4/4-B: fix {{问题类别}} {{N}}处 ({{type}})"
# 例：phase4/4-B: fix P1 幻觉 3 处 (person)
# 例：phase4/4-B: 更新模板 local/template/person-schema.md 补充「每句有据」约束
```

---

### 4-C 分类型深度反思

**强制规则**：本 wiki **所有已建立的类型**（包括 Phase 1–3 全程建立的类型），无论 EVV6 均分高低，全部执行。
（均分高的类型可快速过，但不可跳过。）

#### 4-C-1 执行顺序

按 Phase 3 总结报告中 EVV6 均分**升序**排列，低分类型优先：

```python
# 从 Phase 3 summary 读取类型均分，升序排列
import json
with open('local/memory/grow_phase3_summary.md') as f:
    # 提取各类型 EVV6 均分，排序
    pass
```

#### 4-C-2 每种类型执行流程

```
EVV6（类型模板元反思）
  → 记录均分、主要扣分模式
  → 若发现 schema 缺失 → 更新 local/template/<type>-schema.md
  → EVV1（页面 schema 逐页复查，随机抽 3–5 页样本）
  → 若抽检发现系统性内容问题 → 返回 4-B Fix 轮
  → 写入类型反思日志 logs/gene-express/YYYY-MM-DD-R{R}-EVV6-{type}-phase4.md
```

均分参考基准（来自 Phase 3 EVV6）：

| 均分范围 | 处理深度 |
|---------|---------|
| < 70 | 深度抽检（≥ 5 页），逐条列举扣分模式，模板必须修订 |
| 70–84 | 标准抽检（3 页），视扣分模式决定是否修订模板 |
| ≥ 85 | 快速过（2 页），确认无退化即可 |

#### 4-C-3 完成条件

- [ ] 所有已建立类型均有 `logs/gene-express/*-EVV6-{type}-phase4.md` 日志
- [ ] 所有均分 < 70 的类型模板已修订
- [ ] 类型反思汇总表填写完整：

| 类型 | Phase 3 EVV6 | Phase 4 EVV6 | 模板修订 | 主要扣分模式 |
|------|-------------|-------------|---------|------------|
| {{type}} | {{score}} | {{score}} | 是/否 | {{描述}} |

> **4-C Commit 节律**：每完成一种类型的 EVV6 反思后立即 commit。

```bash
# 每种类型 EVV6 完成后
git add logs/gene-express/*-EVV6-{{type}}-phase4.md local/template/{{type}}-schema.md
bash wiki/scripts/skill_commit.sh "phase4/4-C: EVV6 反思完成 {{type}}（均分 N→N）"
```

---

### 4-D 新类型勘探

**时机**：4-C 反思完成后执行——此时对各类型的边界最为清晰。

执行 `SCN23`（type-survey 勘探）：

- 扫描全库所有词条，重点关注被归入 concept/overview 但结构上更接近独立类型的实体
- **新类型成立标准**：候选数 ≥ 10，且现有类型无法准确表达其语义结构

决策分支：

```
发现候选 ≥ 10，语义明确
  → 执行 EVV8（类型体系演进）
  → 补建 local/template/<new-type>-schema.md
  → 更新 types.js TYPE_LABELS（按 WIKI_LANG）
  → 现有词条按需重新分类（type 字段更新）
  → 新类型的页面建设：留 Phase 5 执行，不在本 Phase 新建

候选 < 10 或语义模糊
  → 记入 logs/butler/queue.md P3 节，Phase 5 持续观察
```

- [ ] `SCN23` 扫描已执行，结果写入 `logs/grow/phase4/type-discovery.md`
- [ ] 所有新类型决策（新建 or 搁置）有明确记录

```bash
git add logs/grow/phase4/type-discovery.md local/template/ docs/wiki/pages.json
bash wiki/scripts/skill_commit.sh "phase4/4-D: 新类型勘探完成（发现 N 类，搁置 N 类）"
```

---

### 4-E 全面 Wikify + 断链修复

**顺序**：先修断链（避免 wikify 引入更多断链），再做 wikify，最后重建索引。

#### 4-E-1 断链修复

```bash
# 基于 4-A LNT14 产出的断链列表
python3 "$MEMEX_ROOT/wiki/scripts/lint_empty_wikilinks.py" --fix
```

使用 `LNK2`（fix-links）处理其他类型断链。

#### 4-E-2 全库 Wikify

```bash
# BLK3：增量自动链接化（4-C 后 alias 有更新，需重跑）
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/wikify_chapters.py"

# BLK4（可选）：语义实体补链，适合实体密度高的 wiki
# 运行 BLK4 基因（BLK4-semantic-wikilink-pass）
```

Wikify 前执行 dry-run 审查，同 BIRTH.spec.md §Phase 9-C 的逐章语义审查规则（不可批量跳过）。

#### 4-E-3 重建反向链接索引

```bash
python3 "$MEMEX_ROOT/wiki/scripts/build_backlinks.py" --stats
git add docs/wiki/backlinks.json
```

- [ ] 断链列表清零（或记录无法修复的残留）
- [ ] Wikify dry-run 审查完成，误链已加入 `local/wikify_deny.txt`
- [ ] backlinks.json 已重建，词条"引用此页"区块正常显示

```bash
git add docs/wiki/backlinks.json docs/wiki/pages.json docs/wiki/pages/ local/wikify_deny.txt
bash wiki/scripts/skill_commit.sh "phase4/4-E: Wikify + 断链修复完成（断链清零/残留 N）"
```

---

### 4-Z 验收与状态固化

#### 4-Z-A 量化验收

```python
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
quals = Counter(v.get('quality', '?') for v in entries.values())
print(f'词条总数: {len(entries)}（与 Phase 3 结束时相同，无扩张）')
print(f'按质量: {dict(quals)}')
print(f'stub%: {quals.get("stub", 0) / len(entries) * 100:.1f}%')
print(f'featured%: {(quals.get("featured", 0) + quals.get("premium", 0)) / len(entries) * 100:.1f}%')
```

#### 4-Z-B 退出条件（全部满足方可进入 Phase 5）

- [ ] `logs/grow/phase4/lint-audit.md` 所有 P1 问题已修复或有明确 RFC 编号
- [ ] 所有已建立的类型（包括 Phase 1–3 全程建立的类型）完成 EVV6 + EVV1 抽检，日志存在
- [ ] 均分 < 70 的类型模板已修订
- [ ] 新类型勘探结论明确（type-discovery.md 存在）
- [ ] Wikify 完成，backlinks 索引已重建
- [ ] 页面总数未增加（验证无误建页）
- [ ] `grow_phase4_summary.md` 存在，包含质量提升前后对比数据
- [ ] `butler.json` 中 `grow_phase` 已更新为 `5`

#### 4-Z-C 总结文档格式与屏幕打印

写入 `local/memory/grow_phase4_summary.md` 前，先在屏幕打印核心要点：

```python
import json, datetime
from collections import Counter

d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
quals = Counter(v.get('quality', '?') for v in entries.values())
total = len(entries)

# 从 logs/grow/phase4/lint-audit.md 读取 P1/P2/P3 数（或手动填入）
p1_found = "{{p1_found}}"
p1_fixed = "{{p1_fixed}}"
p1_blocked = "{{p1_blocked}}"

featured_pct = (quals.get('featured', 0) + quals.get('premium', 0)) / total * 100
stub_pct = quals.get('stub', 0) / total * 100

print('=' * 60)
print(f'  Phase 4 深度体检总结  {datetime.date.today()}')
print('=' * 60)
print(f'  词条总数    : {total}')
print(f'  质量分布    : ' + '  '.join(
    f'{q}={quals.get(q,0)}' for q in ('stub','basic','standard','featured','premium')))
print(f'  featured%   : {featured_pct:.1f}%')
print(f'  stub%       : {stub_pct:.1f}%')
print(f'  P1 发现/修复/阻塞 : {p1_found} / {p1_fixed} / {p1_blocked}')
print(f'  模板修订    : {{templates_revised}}')
print(f'  新类型发现  : {{new_types_discovered}}（延至 Phase 5）')
print(f'  Wikify 链接 : {{wikify_links_added}} 条新增')
print('=' * 60)
print('  → 进入 Phase 5（详见 grow_phase4_summary.md）')
print('=' * 60)
```

总结文档写入 `local/memory/grow_phase4_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase4_completed: {{YYYY-MM-DD}}
p1_issues_found: N
p1_issues_fixed: N
p1_blocked_rfc: N
templates_revised: [type1, type2]
new_types_discovered: [type3]   # 空则 []
new_types_deferred_to_phase5: [type3]
wikify_links_added: N
backlinks_rebuilt: true
featured_pct_before: {{%}}
featured_pct_after: {{%}}
stub_pct_before: {{%}}
stub_pct_after: {{%}}
---

# Phase 4 深度体检总结

## Lint 体检结果
## 系统性问题与模板修订
## 分类型 EVV6 汇总
## 新类型勘探结论
## Wikify 与链接整合
## Phase 5 启动建议
```

---

> **Phase 4 完成后**：进入 Phase 5（扩张层 II，含 List 与洞察页面）。

---

## Phase 5：深化与洞察层（Deepening & Insight）

> **目标**：在 Phase 4 质量基线之上，进一步降低新建比例，加强质量深化、结构重组、主题聚合与跨实体洞察。
> 本 Phase 四条主线并行：① 有选择性地继续建页（NEW1 比例降至 3/10）；
> ② 深化现有页面质量（超越 RCH1/RCH2，引入 RCH3/RCH4/QUO3 等）；
> ③ 对最长/最乱的页面执行逻辑重组（RFT2/RFT9，占 2/10）；
> ④ 基于现有内容反思，系统建设 List 聚合页面。
> **Phase 结束前先完成精品冲刺**（10–20 页达到 featured/premium），再执行三维深度反思。

> **【Commit 约定】Phase 5 为滚动轮次制，每轮必须 commit，不跨轮积压。**
> - **每轮 commit 时机**：EXIT-GATE（§5.7）通过后，执行 §5.7 末尾的 commit 步骤
> - **commit 格式**：`bash wiki/scripts/skill_commit.sh "R{{N}}: {{gene}} {{slug}}"`
> - **同批原则**：`grow_state.json`、`pages.json`、本轮日志文件必须在同一个 commit 中
> - **精品冲刺（5.Y）及深度反思（5-Z）各自独立 commit**：
>   `phase5/5-Y: 精品冲刺完成（featured N 页）`、`phase5/5-Z: 三维深度反思完成`

---

### 5.0 Phase 5 初始化

#### 5.0-A 启动条件

> **分桶结构检查**（Phase 5 启动时执行一次，`LNT16`）：
> `python3 wiki/scripts/lint_bucket_structure.py --fix`

进入 Phase 5 前，确认：
- Phase 4 退出条件全部满足（`butler.json` 中 `grow_phase = 5`）
- Phase 4 总结报告 `local/memory/grow_phase4_summary.md` 存在

#### 5.0-B 初始化 Phase 5 state

```python
import json
s = json.load(open('local/state/grow_state.json'))

# Phase 5 独立 state 字段
s['grow_phase'] = '5'
s['phase5_start_round'] = s['counters']['current_round'] + 1

# 重置窗口计数器
s['counters']['new1_count_window']    = 0
s['counters']['enrich_count_window']  = 0   # 所有 enrich 变体（RCH1/2/3/4/QUO3/RCH9）合并计
s['counters']['qry2_count_window']    = 0   # QRY2 QRY2 — Query 聚合页建设
s['counters']['rft_count_window']     = 0   # 新：RFT2/RFT9 逻辑重组
s['counters']['rch1_count_window']    = 0
s['counters']['rch2_count_window']    = 0
s['counters']['rounds_since_last_w5'] = 0
s['counters']['discover_streak_low']  = 0   # 候选枯竭追踪（5.X 退出条件依赖）
s['last_10_genes'] = []

# Phase 5 阈值：NEW1 3/10，ENRICH 3/10，QRY2 2/10，RFT 2/10
# 守卫继承自 Phase 3/4 的间隔阈值（防御旧 state 迁移后缺失）
s['thresholds'].setdefault('evv5_interval', 15)
s['thresholds'].setdefault('w5_interval', 29)
s['thresholds'].setdefault('discover_queue_threshold', 10)
s['thresholds'].setdefault('discover_periodic_interval', 10)
s['thresholds']['rolling_new1_max']    = 3   # 从 Phase 3 的 6 降至 3
s['thresholds']['rolling_enrich_max']  = 3   # 所有 enrich 变体总计上限
s['thresholds']['rolling_qry2_max']    = 2   # List 页面上限
s['thresholds']['rolling_rft_max']     = 2   # 新：逻辑重组上限
s['thresholds']['rolling_window_size'] = 10

# 精品冲刺目标（5.Y 节使用）——不做硬性配额，按搜索热度前 5% 选页
s['phase5_featured_target'] = None  # 不做硬性配额，搜索热度前 5% 设为 featured

# 清理 Phase 2/3 遗留字段（Phase 5 滚动轮次制不再使用类型队列）
s.pop('current_type', None)
s.pop('type_queue', None)
s.pop('closed_types', None)

json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
print('Phase 5 state 初始化完成')
```

#### 5.0-C Phase 5 参数展示

```
Phase 5 运行参数

  ┌────────────────────────────────────────────────────────────┐
  │ 建页:深化:重组:聚合 = 3:3:2:2（NEW1:ENRICH:RFT:QRY2）      │
  │ 滚动窗口: 最近 10 轮；NEW1 ≥ 3 时强制 enrich/RFT/QRY2      │
  │ Enrich 变体: RCH1/RCH2/RCH3/RCH4/QUO3/RCH9（按缺口选）    │
  │ RFT: 最长/最乱页面逻辑重组（RFT2 章节重排 / RFT9 叙事重组） │
  │ QRY2: QRY2 query 聚合页（::: query 为主体，动态渲染）      │
  │ 精品冲刺: 搜索热度前 5% 设为 featured（5.Y 节）             │
  │ EVV5 间隔: 15 轮  │  W5 反思: 每 29 轮                     │
  │ 退出: 页面总数达 3000 或全局候选枯竭（3 轮 < 5 条）          │
  └────────────────────────────────────────────────────────────┘
```

---

### 5.1 每轮 pre-flight check（强制，每轮第一步）

> **⚠️ 每轮开始前必读提醒**（同 Phase 3，Phase 5 继续执行）
>
> **本轮公告**：**R{{round}} — Phase 5 — {{gene}} — 5 页**
>
> 每轮启动时在日志 frontmatter 的 `round` 字段声明当前轮次号，确保各 phase 的 round 编号始终可追踪。
>
> 1. **Slug 语言**：页面 slug 必须使用本 wiki 的默认语言（`WIKI_LANG`）。
>    `WIKI_LANG=zh` → 中文/拼音 slug；`WIKI_LANG=en` → 英文 slug。
>    每次新建页面前先确认 `WIKI_LANG`，再决定 slug。
>
> 2. **逐页串行写入**：每轮无论新建（NEW1/QRY2）还是 enrich（所有变体），
>    **每次只处理一个页面**，完成后暂停 1 秒，再处理下一个。禁止并行。

**第一步：读 state 并展示窗口**

```python
import json
s = json.load(open('local/state/grow_state.json'))
print(f'phase={s["grow_phase"]}  round={s["counters"]["current_round"]}')
print(f'window: NEW1={s["counters"]["new1_count_window"]}  '
      f'ENRICH={s["counters"]["enrich_count_window"]}  '
      f'RFT={s["counters"]["rft_count_window"]}  '
      f'QRY2={s["counters"]["qry2_count_window"]}  '
      f'(max: NEW1≤{s["thresholds"]["rolling_new1_max"]}, '
      f'ENRICH≤{s["thresholds"]["rolling_enrich_max"]}, '
      f'RFT≤{s["thresholds"]["rolling_rft_max"]}, '
      f'QRY2≤{s["thresholds"]["rolling_qry2_max"]})')
# 精品冲刺进度（搜索热度统计）
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
featured_n = sum(1 for v in entries.values()
                 if v.get('quality') in ('featured', 'premium'))
total = len(entries)
top5 = total // 20
print(f'精品: {featured_n} 页  │  搜索热度前 {top5} 页可设为 featured  │  页面总数: {total}')
```

**第二步：GROW.md 同步检查**

检查 GROW.md 追踪节是否与 grow_state.json 同步，以及 round_counter.txt 一致性：

```python
import json, re
from pathlib import Path

s = json.load(open('local/state/grow_state.json'))
state_round = s['counters']['current_round']

# round_counter.txt 一致性
counter_path = Path('logs/butler/round_counter.txt')
if counter_path.exists():
    counter_round = int(counter_path.read_text().strip())
    diff = abs(state_round - counter_round)
    if diff > 3:
        print(f'⚠️ 轮次计数器偏差：round_counter.txt={counter_round}，grow_state.json={state_round}（差异 {diff} 轮，阈值 3）')
        raise SystemExit('轮次计数器一致性检查不通过 → 中止本轮')
    elif diff > 0:
        print(f'⚠️ 轮次计数器小偏差：{counter_round} vs {state_round}（差异 {diff} 轮）')
    else:
        print(f'✅ 计数器一致：{counter_round}')

# GROW.md 追踪节滞后检查
grow_md = Path('GROW.md')
if grow_md.exists():
    text = grow_md.read_text()
    recorded = re.findall(r'(?<=R)\d+', text)
    if recorded:
        max_recorded = max(int(r) for r in recorded)
        if max_recorded < state_round:
            print(f'⚠️ GROW.md 滞后：追踪节最后记录轮次 R{max_recorded}，当前 state 轮次 R{state_round}')
            print(f'   差异 {state_round - max_recorded} 轮。请先同步 GROW.md，再开始本轮。')
            raise SystemExit('GROW.md 同步检查不通过 → 中止本轮')
        else:
            print(f'✅ GROW.md 追踪节已同步至最新轮次 R{state_round}')
    else:
        print(f'⚠️ GROW.md 中未发现轮次记录，跳过同步检查')
else:
    print(f'⚠️ GROW.md 不存在，跳过同步检查')
```

**比例合规性检查**（追踪节更新依据）：

```python
import json
s = json.load(open('local/state/grow_state.json'))
n1 = s['counters']['new1_count_window']
r1 = s['counters']['rch1_count_window']
r2 = s['counters']['rch2_count_window']
total = n1 + r1 + r2
print(f'滚动窗口比例: NEW1={n1}  RCH1={r1}  RCH2={r2}  (spec NEW1:RCH = 6:4)')
if total > 4:
    if n1 / total > 0.65:
        print(f'⚠️ ⚠️ 比例偏差：NEW1 占比 {n1/total*100:.0f}%（spec ≤ 60%），需在 GROW.md 追踪节标记「偏差中」')
    elif n1 / total > 0.6:
        print(f'⚠️ 比例预警：NEW1 占比 {n1/total*100:.0f}%，接近上限')
    else:
        print(f'✅ 比例合规')
else:
    print(f'(窗口累计 {total} 轮，数据不足)')
```

---

### 5.2 每轮决策矩阵

| 优先级 | 条件 | 本轮 gene | 说明 |
|--------|------|----------|------|
| 1a | `rounds_since_last_evv5 >= evv5_interval` 且 discover 到期 | `EVV5+SCN28` | 合并执行 |
| 1b | `rounds_since_last_evv5 >= evv5_interval` | `EVV5` | schema 周期检查 |
| 2 | discover 到期或 `queue_size < discover_queue_threshold` | `SCN28` | 候选补充 |
| 3 | `rounds_since_last_w5 >= w5_interval` | `W5-REFLECT` | 强制质量反思 |
| 4 | `new1_count_window > rolling_new1_max` | 深化 enrich（见 5.3）| 比例纠偏 |
| 5 | `rft_count_window < rolling_rft_max` 且 有长页候选 | `RFT`（见 5.3-B）| 保证重组比例 |
| 6 | `qry2_count_window < 1`（本窗口尚无 QRY2 页）| `QRY2` | 保证 QRY2 页面产出 |
| 7 | `stub% >= 15%` | 深化 enrich（见 5.3）| 强制提质 |
| 8 | 默认 | `NEW1` | 新建 5 页（basic 档）|

> **gene 枚举**（Phase 5）：`NEW1` / `QRY2` / `RFT2` / `RFT9` / `RCH1` / `RCH2` / `RCH3` / `RCH4`
> / `QUO3` / `RCH9` / `SCN28` / `EVV5` / `EVV5+SCN28` / `W5-REFLECT` / `BLK3`
> / **`FLD9`**（QRY2 前置字段回填）/ **`QRY3`**（query 语法后置验证）

> **窗口计数**：NEW1 → `new1_count_window`；QRY2 → `qry2_count_window`；
> RFT2/RFT9 → `rft_count_window`；所有 RCH*/QUO3 → `enrich_count_window`（合并）；其余不计入。

> **终止检查**（每轮 pre-flight 时检查）：
> - 页面总数（非 chapter/overview/list）≥ 3000 → 进入 5.Y 精品冲刺，然后 5-Z
> - 连续 3 轮 discover 新候选 < 5 条（全局枯竭）→ 同上

---

### 5.3 深化 Enrich 子决策（Phase 5 版）

Phase 5 enrich 槽不再只有 RCH1/RCH2，按以下缺口优先级选择：

```
当前类型页面缺口评估
  ├── 有 person 页面缺少多视角节（"他人眼中"）          → RCH4-multi-perspective
  ├── 有 concept 页面无通俗解释节                       → RCH3-add-explanation
  ├── 有 person/event 页面引文数 < 3（高价值页）         → QUO3-add-section
  ├── wiki=历史古籍 且 有页面缺历代评价节                → RCH9-historical-evaluation-section
  ├── 有页面 quality < basic（stub 存量）               → RCH2-enrich-grade
  └── 默认：轮流 RCH1（内容追加） / RCH2（质量升档）
```

约束：
- `rch1_count_window` 和 `rch2_count_window` 各不超过 2（同 Phase 3）
- RCH3/RCH4/QUO3/RCH9 共享剩余 enrich 槽（合计不超过 `rolling_enrich_max - rch1 - rch2`）
- 每 5 轮 enrich 轮中，安排 1 轮 `HKP34`（对全库被引用最多的 N 页集中深化，独立轮次，不计入窗口）

#### 5.3-B RFT 子决策（逻辑重组）

**触发条件**：优先级 5 命中（`rft_count_window < rolling_rft_max` 且有长页候选）

**候选选取**：

```python
import json, pathlib
d = json.load(open('docs/wiki/pages.json'))
pages_dir = pathlib.Path('docs/wiki/pages')
candidates = []
for slug, meta in d['pages'].items():
    if meta.get('type') in ('chapter', 'overview', 'list'):
        continue
    p = pages_dir / f'{slug}.md'
    if not p.exists():
        continue
    txt = p.read_text()
    # 估算 prose 字符数（去掉 blockquote 和表格）
    prose_len = sum(len(l) for l in txt.splitlines()
                    if l.strip() and not l.startswith(('>', '|', '#', '```')))
    if prose_len > 1500:   # 超过 1500 字视为长页
        candidates.append((slug, prose_len))
candidates.sort(key=lambda x: -x[1])
print('Top 10 长页候选:')
for slug, n in candidates[:10]:
    print(f'  {slug}: {n} chars')
```

**RFT2 vs RFT9 选择**：

| 使用 RFT2 | 使用 RFT9 |
|----------|----------|
| 页面 H2 节 ≥ 5，节序逻辑混乱 | 页面 H2 节 < 5，但段落重复/叙事跳跃 |
| 多轮 enrich 后节标题冗余 | prose 中有明显的重复叙述段落 |
| 章节重排即可解决 | 需要段落级语义合并和重排 |

每轮 RFT 处理 5 页，逐页串行，每页完成后 `sleep 1`。
RFT 后置检查：运行 `wiki/scripts/butler/check_size_loss.py` 确认无内容损失（QLT6-size-loss-detection）。

---

### 5.4 QRY2 — Query 聚合页建设

> 完整基因定义见 `skills/gene/QRY2-query-page-create.md`。

**核心原则**：页面主体是 `::: query` 块，动态渲染，无需人工维护词条列表。
prose 只写引言（1–3 句）和说明节，不在正文中手写词条名。

#### QRY2 执行链：FLD9 → QRY2 → QRY3

```
FLD9（字段覆盖率保障）→ QRY2（建 query 页）→ QRY3（语法与空结果验证）
```

| 步骤 | 基因 | 作用 | 触发条件 |
|------|------|------|---------|
| 前置 | `FLD9` | 从正文批量提取字段值写入 frontmatter | 目标字段覆盖率 < 30% |
| 主体 | `QRY2` | 新建以 `::: query` 为主体的 list 页面 | 每轮 QRY2 决策时 |
| 后置 | `QRY3` | lint 检查：语法/空结果/字段拼写 | 每页写入后立即运行 |

**为什么需要 FLD9**：query 块的过滤字段（如 `era`、`affiliation`、`birthday`）
必须来自 frontmatter，而早期词条的这些字段往往为空——尽管原始信息已在正文散文中。
FLD9 的职责是将正文中已有的信息结构化提取并写入 frontmatter，
使 query 块能够真正过滤出有意义的结果，而非渲染空表格。

#### 四类聚合模式

| 模式 | 示例（以史书 wiki 为例）| 关键 query 参数 |
|------|----------------------|---------------|
| **类型索引** | 全部人物索引（带质量档）| `type: X, sort: label` |
| **字段筛选** | 有生卒年记载的人物 | `birthyear: NOT NULL` |
| **统计排行** | 被引用最多 Top 50 | `sort: total_refs, limit: 50` |
| **标签分组** | 按家族/机构归组 | 多个 `tags:` 块各一个 H2 节 |

#### 前置检查（执行前）

**⚠️ 字段覆盖率是 QRY2 的前提条件**：若 query 过滤依赖特定 frontmatter 字段，
须先确认该字段覆盖率 ≥ 30%。原始信息通常已在页面正文中，需通过 `FLD9` 结构化提取。

```python
import json
d = json.load(open('docs/wiki/pages.json'))
target_type, target_field = '{{type}}', '{{field}}'
entries = [v for v in d['pages'].values() if v.get('type') == target_type]
filled = [v for v in entries if v.get(target_field)]
rate = len(filled) / len(entries) if entries else 0
print(f'{target_field} 填写率: {len(filled)}/{len(entries)} ({rate*100:.0f}%)')
# rate < 0.30 → 先运行 FLD9（query-field-normalize）批量回填
# rate >= 0.30 → 可直接 QRY2
```

#### 执行步骤

1. 从 `logs/butler/queue.md` QRY2 候选池取主题（若无候选，先跑 `SCN26`）
2. 检查目标字段填写率（< 30% → **先运行 `FLD9` 批量回填**，而非跳过或换字段）
3. 设计 `::: query` 参数（过滤/排序/显示字段）
4. 起草页面：frontmatter（type=list）+ 引言段 + query 块 + 说明节（可选）
5. 通过 `add_page.py` 写入，每页完成后 `sleep 1`
6. 运行 `QRY3`（`lint_query_blocks.py`）验证语法无 error

#### 后置检查

- [ ] `QRY3` lint：无 error 级别问题
- [ ] query 块渲染结果非空（有实际数据，不是空表）
- [ ] 主体无硬编码词条列表（全部来自 query 块）
- [ ] 引言段不含无据断言
- [ ] 页面质量档至少 basic

---

### 5.5 每轮执行（第六步：决定后的动作）

- `NEW1` → 建 5 页 basic，逐页串行，每页完成后 `sleep 1`，禁止并行
- `QRY2` → 建 5 个 List 页面，逐页串行，每页完成后 `sleep 1`，禁止并行
- 所有 enrich 变体（RCH1/2/3/4/QUO3/RCH9）→ 处理 5 页，逐页串行，每页完成后 `sleep 1`
- `SCN28` / `EVV5` / `W5-REFLECT` → 各自的标准流程

**窗口计数更新**（每轮 gene 确定后）：

```python
import json
s = json.load(open('local/state/grow_state.json'))
gene = "{{本轮 gene}}"
window_size = s['thresholds']['rolling_window_size']

s['last_10_genes'].append(gene)
if len(s['last_10_genes']) > window_size:
    removed = s['last_10_genes'].pop(0)
    if removed == 'NEW1':
        s['counters']['new1_count_window'] = max(0, s['counters']['new1_count_window'] - 1)
    elif removed == 'QRY2':
        s['counters']['qry2_count_window'] = max(0, s['counters']['qry2_count_window'] - 1)
    elif removed in ('RCH1', 'RCH2', 'RCH3', 'RCH4', 'QUO3', 'RCH9'):
        s['counters']['enrich_count_window'] = max(0, s['counters']['enrich_count_window'] - 1)
    if removed == 'RCH1':
        s['counters']['rch1_count_window'] = max(0, s['counters']['rch1_count_window'] - 1)
    elif removed == 'RCH2':
        s['counters']['rch2_count_window'] = max(0, s['counters']['rch2_count_window'] - 1)

if gene == 'NEW1':
    s['counters']['new1_count_window'] += 1
elif gene == 'QRY2':
    s['counters']['qry2_count_window'] += 1
elif gene in ('RFT2', 'RFT9'):
    s['counters']['rft_count_window'] += 1
elif gene in ('RCH1', 'RCH2', 'RCH3', 'RCH4', 'QUO3', 'RCH9'):
    s['counters']['enrich_count_window'] += 1
    if gene == 'RCH1':
        s['counters']['rch1_count_window'] += 1
    elif gene == 'RCH2':
        s['counters']['rch2_count_window'] += 1

json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
```

---

### 5.6 每轮日志（frontmatter）

```yaml
---
round: {{N}}
date: {{YYYY-MM-DD}}
phase: "5"
gene: {{gene}}                 # Phase 5 gene 枚举值
enrich_variant: {{variant}}    # 仅 enrich 轮填写（RCH1/RCH2/RCH3/RCH4/QUO3/RCH9）
list_type: {{type}}            # 仅 QRY2 轮填写（timeline/thematic/index/insight）
pages: [{{slug1}}, ...]
result: accept
window_snapshot: "{{new1}}N/{{enrich}}E/{{lst1}}L"
---
```

---

### 5.7 EXIT-GATE（每轮必做，Phase 5 版）

复用 Phase 3 的 E1–E8 检查门，以下调整：



| 检查门 | Phase 3 版本 | Phase 5 调整 |
|--------|-------------|-------------|
| E2 | 质量档 basic | NEW1 轮仍为 basic；QRY2 轮 List 页至少 basic |
| 新增 E9 | — | **QRY2 后置**：wikilink 无悬空，覆盖率 ≥ 80% |

**EXIT-GATE 通过后：state 更新 + 同批 commit**

```bash
# state 更新（同 Phase 3 第九步逻辑，字段名与 Phase 5 state 一致）
python3 -c "
import json
s = json.load(open('local/state/grow_state.json'))
s['counters']['current_round'] += 1
s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
"

# state + 页面 + 日志同批 commit（不拆分两步，避免 session 中断导致 state 滞后）
git add local/state/grow_state.json docs/wiki/pages.json logs/gene-express/{{本轮日志}}
bash wiki/scripts/skill_commit.sh "R{{N}}: {{gene}} {{slug}}"
```

> **约定**：每轮必须在 EXIT-GATE 通过后立即 commit，不跨轮积压。
> state 更新与页面变更**必须同批 commit**。

---

### 5.8 W5 反思（每 29 轮强制，Phase 5 版扩展）

在 Phase 3 W5 扫描基础上，额外增加：

- **List 页面回顾**：已建 List 页面是否有遗漏主题？是否有被多页引用但无 List 页的聚合点？
- **RCH3/RCH4 效果评估**：解释节/多视角节是否显著提升 EVV1 分？
- **洞察候选积累**：本窗口内 SCN26 发现了哪些高价值跨实体联系，是否已列入 List 候选池？

---

### 5.X 退出条件

以下任一条件触发，进入 5.Y 精品冲刺，完成后再进入 5-Z 深度反思：

```
A. 页面总数（非 chapter/overview/list）≥ 3000
B. 全局候选枯竭：连续 3 轮 discover 新候选 < 5 条
C. 用户主动触发
```

退出检查在每轮 pre-flight 的 `10 倍上限检查` 处一并执行：

```python
import json
s = json.load(open('local/state/grow_state.json'))
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
if len(entries) >= 3000:
    raise SystemExit(f'=== Phase 5 退出：页面总数 {len(entries)} ≥ 3000 → 进入 5.Y 精品冲刺')
discover_streak = s['counters'].get('discover_streak_low', 0)
if discover_streak >= 3:
    raise SystemExit(f'=== Phase 5 退出：候选枯竭（连续 {discover_streak} 轮 < 5 条）→ 进入 5.Y 精品冲刺')
```

---

### 5.Y 精品冲刺（进入 5-Z 前必做）

> **目标**：取全库搜索热度前 5% 的词条设为 featured（含 premium），作为 wiki 的旗舰展示页面，
> 并通过 APP5 将其列入首页精选。**5% 是搜索热度的自然分界**（比 10% 更符合幂律分布，避免对短篇幅词条强制凑节注水）。

#### 5.Y-1 候选选取

按搜索热度排序全库词条（以反链数作为搜索热度的代理指标），取前 5%：

```python
import json, pathlib
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
total = len(entries)
top5_count = total // 20

# 搜索热度排序（以反链数为代理指标）
backlinks = json.load(open('docs/wiki/backlinks.json')) if pathlib.Path('docs/wiki/backlinks.json').exists() else {}
all_sorted = sorted(entries.items(), key=lambda kv: -len(backlinks.get(kv[0], [])))
top5_candidates = [slug for slug, _ in all_sorted[:top5_count]]

print(f'全库词条: {total} 页, 前 5% = {top5_count} 页')
print(f'其中已有 featured/premium: {sum(1 for slug in top5_candidates if entries[slug].get("quality") in ("featured","premium"))} 页')
print(f'需提升至 featured: {sum(1 for slug in top5_candidates if entries[slug].get("quality") not in ("featured","premium"))} 页')
```

#### 5.Y-2 精品提升流程

对前 5% 中尚未达 featured 的页面逐页处理：

```
1. compute_quality.py --dry-run <slug>    # 诊断与 featured 的具体缺口
2. 按缺口逐项补足（逐页串行，每页 sleep 1）：
   - prose 字数不足    → RCH1（内容追加）
   - PN 密度不足       → QUO3（专节引文）
   - 缺多视角节        → RCH4（仅 person 类）
   - 质量档未升        → RCH2（升档确认）
3. compute_quality.py <slug>              # 验证已达 featured
4. 写入升档日志
```

#### 5.Y-3 首页精选更新

处理完前 5% 后，运行 `APP5-homepage-featured-curation`：
- 维护首页 `CORE_FEATURED` 列表（或 `featured: true` frontmatter）
- 确保类型多样性（每种主要 type 至少 1 页精品）
- 精品页数量上限按 wiki 首页机制确认

#### 5.Y-4 完成条件

- [ ] 前 5% 词条均已设为 featured（或已具备 featured 质量）
- [ ] APP5 已运行，首页精选列表已更新
- [ ] 每个精品页的 `compute_quality.py` 验证通过
- [ ] 精品冲刺日志 `logs/grow/phase5/featured-sprint.md` 存在

---

### 5-Z 三维深度反思（Phase 5 终局）

> **这是 GROW 流程中最重要的反思节点。**
> 三个维度逐一深挖，产出可操作的结论，指导 wiki 进入成熟期维护或下一轮扩张。

**Workflow 加速**：5-Z-1（覆盖率）、5-Z-2（页面质量）、5-Z-3（洞察）三个维度完全独立，扫描不同数据源、产出不同审计报告，可并行执行：

```
Workflow({scriptPath: "$MEMEX_ROOT/ref/workflows/phase5z-reflection-parallel.js"})
```

该脚本通过 `parallel` barrier 同时运行三个 agent，各写一份独立审计报告后自动合成综合摘要。当 wiki 词条较多（> 200 页）时，从串行约 15min 缩至并行约 5min。

#### 5-Z-1 覆盖率反思

**目标**：找出还没有覆盖，或覆盖薄弱的实体/主题/章节。

| 步骤 | Gene | 产出 |
|------|------|------|
| 穷举类别缺口 | `SCN10-category-exhaustive-discover` | 未建页的实体类目清单 |
| 章节覆盖分析 | `SCN20-chapter-scan-progress` | 各章已建/未建页面比例 |
| 跨 wiki 对比（可选）| `SCN16-cross-project-diff` | 与同类 wiki 的覆盖差距 |

产出文档：`logs/grow/phase5/coverage-audit.md`

格式：
```markdown
## 高优先级缺口（候选 ≥ 5 且无页面）
## 中优先级缺口（候选 2–4）
## 建议下轮（Phase 6）建设顺序
```

#### 5-Z-2 页面质量反思

**目标**：识别质量天花板在哪里，以及哪些页面可以继续提升。

```python
import json
from collections import Counter
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'overview', 'list')}
quals = Counter(v.get('quality', '?') for v in entries.values())
total = len(entries)
print(f'总词条: {total}')
for q in ('stub', 'basic', 'standard', 'featured', 'premium'):
    n = quals.get(q, 0)
    print(f'  {q}: {n} ({n/total*100:.1f}%)')
```

进一步动作：
- 对所有仍为 stub 的页面运行 `EVV1`，判断是否语料稀薄（→ 保留 stub）或有可提升空间（→ 列入下轮 enrich 优先队列）
- 对所有 featured/premium 页面运行 `KLG4`（准确率抽样），确认内容真实性
- 运行 `RSN3`（跨页矛盾扫描），发现需要修正的事实冲突

产出文档：`logs/grow/phase5/quality-audit.md`

#### 5-Z-3 洞察反思

**目标**：从 wiki 整体内容中提炼还未被显式呈现的知识洞察。

| 步骤 | 操作 | 产出 |
|------|------|------|
| 实体关联发现 | `SCN26-entity-insight-generate`（全库扫描）| 跨实体关联假设清单 |
| List 页面盘点 | 统计已建 List 页面数量与主题覆盖 | List 覆盖报告 |
| 空白洞察列举 | 人工反思：wiki 回答了哪些问题？哪些问题还没有答案？| 待答问题清单 |
| 矛盾与张力 | `RSN3` 产出的矛盾列表中，哪些是史料本身的张力（有洞察价值）？| 洞察候选 |

产出文档：`logs/grow/phase5/insight-audit.md`

格式：
```markdown
## 已显式呈现的洞察（通过 List 页面、多视角节等）
## 发现但尚未建页的洞察（SCN26 候选）
## wiki 目前无法回答的问题
## 建议下轮优先处理
```

#### 5-Z-4 综合结论与方向建议

综合三个维度产出 `local/memory/grow_phase5_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase5_completed: {{YYYY-MM-DD}}
new_pages_created: N
list_pages_created: N
enrich_rounds: N
featured_pct_before: {{%}}
featured_pct_after: {{%}}
coverage_gaps_found: N
top_insight_candidates: [...]
---

# Phase 5 深化与洞察层总结

## 三维反思摘要
### 覆盖率：现状与主要缺口
### 页面质量：分布变化与遗留存根
### 洞察：已捕获 vs 待发掘

## 建议下一步行动
### 继续扩张（Phase 6）：优先建设的类型与主题
### 质量深化：仍有提升空间的页面
### 洞察落地：建议转化为 List 或专题页的候选
```

#### 5-Z-5 退出与 state 固化

```python
import json
s = json.load(open('local/state/grow_state.json'))
s['grow_phase'] = '6'   # 或 'mature' 如不再扩张
s['phase5_end_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
# 同步更新 butler.json
b = json.load(open('local/config/butler.json'))
b['grow_phase'] = '6'
json.dump(b, open('local/config/butler.json', 'w'), ensure_ascii=False, indent=2)
print('Phase 5 state 固化完成')
```

- [ ] `logs/grow/phase5/coverage-audit.md` 存在
- [ ] `logs/grow/phase5/quality-audit.md` 存在
- [ ] `logs/grow/phase5/insight-audit.md` 存在
- [ ] `logs/grow/phase5/featured-sprint.md` 存在，前 5% 词条已设为 featured
- [ ] `local/memory/grow_phase5_summary.md` 存在，三维结论明确
- [ ] state 和 `butler.json` 中 `grow_phase` 已更新为 `6`（或 `mature`）
- [ ] `SCN26` 发现的高价值洞察候选已写入 `logs/butler/queue.md`

---

> **Phase 5 完成后**：根据三维反思结论，进入 Phase 6（定向扩张/专题深化）或宣告 wiki 进入成熟维护期。

---

## Phase 6 — 洞察落地与成熟期过渡

**定位**：Phase 2–3 是量的扩张，Phase 4 是质的审计，Phase 5 是质的深化 + 聚合查询。Phase 6 处理的是 Phase 5 没有解决的问题：wiki 有了大量高质量词条和查询页面，但它们还只是"信息的集合"，而不是"知识的合成"。

**Phase 6 入口**：将 `butler.json` 的 `grow_phase` 更新为 `"6-0"`，启动遗留扫描。

**子阶段推进顺序**：`6-0` → `6-A` → `6-B`（循环）→ `6-C` → `6-D` → `6-E` → `6-F` → `6-G` → `6-H` → `6-Z` → `mature`

Phase 6 = **洞察落地 + 类型体系成熟 + 成熟期过渡**，五条主线：

1. **类型体系反思**：在扩张前先做类型裂变审查，确保后续建页使用正确 type
2. **覆盖率尾部收尾**：定向补 Phase 5-Z-1 的高优先级缺口，非滚动扩张
3. **主页精选冲刺**：30 页旗舰词条全量深度处理——refactor + enrich + 幻觉核验 + PN 精确核验
4. **洞察文章建设**：把 SCN26 候选写成有论点的分析性综述（type=insight）
5. **PN 全量质检**：全库行内 PN 断言核验（ADM5 × QUO23）

---

### 6-0 遗留扫描

**目标**：继承 Phase 5 的遗留工作，避免断层。

操作：
- 读取 `logs/grow/phase5/` 下三份审计报告（coverage/quality/insight）
- 读取 `logs/butler/queue.md`，提取 Phase 5 阶段加入但未完成的任务
- 读取 `local/memory/grow_phase5_summary.md`，提取"建议下一步行动"

输出：`logs/grow/phase6/phase5-handoff.md`（遗留任务清单 + 优先级排序）

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-A"`，进入下一节循环。

---

### 6-A 类型体系反思（EVV7）

**目标**：在补建缺口之前先完成类型裂变审查，使后续 6-B 建页直接使用正确的 type，避免事后批量迁移。

执行步骤：

1. 扫描全库类型分布（EVV7 Step 1），识别大型 type（页面数 ≥ 总页面数的 10%）
2. 若无候选 type → 创建空的 `logs/grow/phase6/evv7-reviewed-types.md`，直接推进到 `"6-B"`
3. 对每个候选 type，运行 `EVV7-type-fission-reflect`（每轮一个）：
   - 分析内部异质性 → 提出裂变方案 → 人工审核
   - 审核通过：设计新 type 模板、批量迁移 `type` 字段、重建注册表、更新 CLAUDE.md Page Types 表
   - 审核否决：记录否决原因
4. 每轮结束后在 `logs/grow/phase6/evv7-reviewed-types.md` 追加一行：
   ```
   | {type} | {页面数} | 裂变→{new-type} / 否决:{原因} | {日期} |
   ```
5. 继续下一个候选 type，直到全部候选均出现在追踪文件中

**状态追踪**：`logs/grow/phase6/evv7-reviewed-types.md` 防止重复处理——butler 每次进入 6-A 时先读此文件，已审查的 type 跳过。

退出条件：全部候选大型 type 均已出现在 `evv7-reviewed-types.md`。

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-B"`。

---

### 6-B 覆盖率尾部扫描

**目标**：定向补建 Phase 5-Z-1 识别的高优先级缺口（类型裂变已在 6-A 完成，建页使用正确 type）。

**循环结构**（butler 每轮执行）：

1. 读取 `logs/grow/phase5/coverage-audit.md` 的高优先级缺口列表，与 `pages.json` 比对，得出**当前剩余未建缺口**
2. **退出条件 A（正常退出）**：剩余缺口为零 → 写 `logs/grow/phase6/coverage-sprint.md`，将 `butler.json` 的 `grow_phase` 更新为 `"6-C"`
3. **退出条件 B（边际衰减退出）**：连续 3 轮本轮建页数 = 0（候选实体无足够素材）→ 写 `logs/grow/phase6/coverage-sprint.md`（注明：部分缺口因素材不足跳过），将 `butler.json` 的 `grow_phase` 更新为 `"6-C"`
4. 若仍有缺口且未触发边际衰减 → 选取本轮补建目标（优先 candidate ≥ 5 且无页面的实体，每轮 5–10 页），执行 `NEW1`
5. 补建完成后更新 `pages.json`，记录本轮新建页数，继续下一轮

`logs/grow/phase6/coverage-sprint.md` 格式：

```markdown
# Phase 6 覆盖率冲刺报告

- 初始高优先级缺口数：N
- 最终剩余缺口数：M
- 各轮建页数：[N1, N2, ..., Nk]
- 退出原因：正常完成 / 连续3轮零产出（M个缺口因素材不足跳过）
```

---

### 6-C 主页精选冲刺（30 页）

**目标**：精选 30 页旗舰词条作为 wiki 主页展示内容，逐页做深度 refactor + enrich + 全量质检，杜绝幻觉和 PN 不准确，确保旗舰级品质。

#### 6-C-1 选页

选页来源（综合打分，最终列表固定 30 页）：

- `logs/grow/phase5/featured-sprint.md` 中评分最高的 featured 页
- `logs/grow/phase5/quality-baseline.md` 中的精品词条
- 人工指定的高优先级词条（wiki 核心人物/事件/概念）

将最终 30 页 slug 写入 `logs/grow/phase6/flagship-pages.md`，后续所有步骤以此文件为对象列表。

#### 6-C-2 逐页深度处理

对 `flagship-pages.md` 中每页，用 ADM5 串行执行（每页间隔 5 秒），对每页依次完成：

1. **结构 refactor**：按 `local/template/{type}-schema.md` 检查章节完整性，补全缺失必填节，修正节名
2. **内容 enrich**：深度扩写薄弱节，目标 SCN14 ≥ 88；不达标则继续扩写直到达标
3. **幻觉核验**（KLG4 单页模式）：提取 5–10 个关键事实断言，逐条对照 `pn-source.json` 核实；发现幻觉则当场删改，不保留存疑内容
4. **PN 精确核验**（QUO23 单页模式）：对页面全部行内 PN 断言逐一核验，错误 PN 当场替换，问题记录不写入全局 `quo23-issues.md`（本节单独处理）

每页处理完毕，在 `logs/grow/phase6/flagship-qa.md` 追加状态行：

```
| {slug} | SCN14分 | 幻觉删改N处 | PN修复N处 | ✓完成 |
```

#### 6-C-3 验收

全部 30 页处理完毕后：

- 检查 `flagship-qa.md` 中 SCN14 < 88 的页面，补充处理直到全部达标
- 确认主页 `docs/wiki/home.md`（或 `index.md`）已包含 30 页精选链接，若无则输出提示请人工更新主页模板

退出条件：`flagship-qa.md` 中 30 页均标注 ✓完成，SCN14 均 ≥ 88。

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-D"`。

---

### 6-D 洞察文章建设

**目标**：将 SCN26 发现的跨实体洞察候选，转化为 `type=insight` 的分析性综述文章。

**SYN1 前置检查**：首次执行前确认 `skills/gene/SYN1-*.md` 存在。若不存在，改用内联程序——LLM 直接按"论点→证据→结论"框架撰写综述，不依赖外部 gene。

**循环结构**（每篇一轮，目标 3–5 篇）：

1. 从 `logs/grow/phase5/insight-audit.md` 的"发现但尚未建页的洞察"列表中取下一个候选
2. 若候选列表已空，或已建页数 ≥ 5 → 退出循环
3. 用 SYN1 或内联程序撰写洞察文章：有明确论点、有 PN 引证、有结论段
4. 建页完成后更新 `pages.json`，继续下一篇

产出：`docs/wiki/pages/*/insight-*.md`（type=insight 页面）

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-E"`。

---

### 6-E 轻量体检

**目标**：对 Phase 5 及 Phase 6-B/D 新增页面做瘦身版质量检查（不重复 Phase 4 的全库体检）。

**识别新增页面**：用 git log 取 Phase 5 入口至今的所有新建页面：

```bash
# 从 grow_phase4_summary.md 或 git log 找到 Phase 5 入口 commit
PHASE5_COMMIT=$(git log --oneline --all | grep -i "phase.5\|grow_phase.*5\|5.*phase\|enter.*phase.5" | tail -1 | awk '{print $1}')
# 若无法自动定位，人工确认 commit hash
git diff --name-only --diff-filter=A "${PHASE5_COMMIT}" HEAD -- docs/wiki/pages/ \
  > /tmp/new-pages-phase5plus.txt
echo "新增页面数：$(wc -l < /tmp/new-pages-phase5plus.txt)"
```

检查项：

- `QRY3`：查询块完整性检查（仅针对新增页面中的 QRY2 页面）
- `LNT16`：bucket 结构检查（全库一次）
- `CHK6`：引用合法性抽查（从 `/tmp/new-pages-phase5plus.txt` 取样，≤ 30 页）

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-F"`。

---

### 6-F PN 质检（ADM5 × QUO23）

**目标**：对全部 wiki 页面逐页执行行内 PN 断言语义核验，发现并修复 PN 引注错误（6-C 精选页已做单页处理，此处做全库收网）。

**执行协议**：用 `ADM5`（串行执行器）驱动 `QUO23`，对 `docs/wiki/pages/` 下全部页面逐页处理，处理完一页间隔 5 秒再处理下一页。

**Workflow 加速**（当页面数 > 100 时推荐）：按 30 页一批分包，通过 pipeline 并行核验，节省总耗时。脚本参考：

```
Workflow({scriptPath: "$MEMEX_ROOT/ref/workflows/phase6f-pn-quality-parallel.js"})
```

注意：Phase 6-F Workflow 只做扫描（发现 PN 断言问题但不自动修复），修复仍按 6-F-3 的 ADM5 串行流程逐条处理，避免并行修复引发文件写冲突。

#### 6-F-1 ADM5 × QUO23 串行扫描

**执行主体是 LLM**，而非独立脚本。ADM5 提供串行迭代纪律，QUO23 是 LLM 对每一页执行的检查规程。

ADM5 调用规格：

```
objects: docs/wiki/pages/ 下各分桶子目录中的全部 .md 文件
         （find docs/wiki/pages -mindepth 2 -name "*.md" | sort）
action:  对文件 {target}，按 QUO23 规程执行行内 PN 断言核验，
         将发现的问题追加到 logs/grow/phase6/quo23-issues.md
间隔:    每页处理完毕后等待 5 秒
```

**每页的执行步骤**（LLM 对 `{target}` 执行 QUO23）：

1. 读取 `{target}` 页面正文，提取所有行内 PN 断言（排除 blockquote 行）
2. 对每个断言，在 `pn-source.json` 中找到对应段落，计算关键词覆盖率
3. 若覆盖率不足，全库搜索最佳 PN，按 QUO23 四类标准分类（`ok` / `wrong_pn` / `no_citation_needed` / `not_in_corpus`）
4. 将非 `ok` 的问题追加到 `logs/grow/phase6/quo23-issues.md`：

```markdown
## {slug}

| 类型 | 当前 PN | 断言 | 建议 |
|------|---------|------|------|
| wrong_pn | 008-041 | 韩信谏言刘邦明修栈道 | 改为 008-035（覆盖率 80%）|
| not_in_corpus | 008-039 | 韩信曾与张良密谋议和 | 删句或加[来源待考] |
```

全部页面处理完毕后，汇总统计各类问题数量并打印到屏幕：

```
QUO23 扫描完成
涉及页面：N 页
问题总数：M 条
  wrong_pn:            X 条
  no_citation_needed:  Y 条
  not_in_corpus:       Z 条
```

#### 6-F-3 按问题类型修复

三类问题均由 LLM 直接编辑页面文件，无需调用外部 gene 或脚本。用 ADM5 以 `quo23-issues.md` 中的条目为对象，串行逐条处理。

**`wrong_pn`：替换 PN**

LLM 读取该条目的 `suggested_pn`，在页面文件中找到 `（OLD_PN）` 或 `(OLD_PN)`，直接替换为 `（SUGGESTED_PN）` 或 `(SUGGESTED_PN)`。替换后验证上下文未被破坏。

若通过 `edit_page.py` 写入，须加 `--skip-prose-check` 标志——PN 修正不涉及 prose 内容改动，不应被散文质量门拦截。

**`no_citation_needed`：删去 PN 括号**

LLM 在页面文件中定位该断言句，删去行尾的 `（NNN-PPP）` 或 `(NNN-PPP)` 括号，保留断言句本身不变。

若通过 `edit_page.py` 写入，须加 `--skip-prose-check` 标志。

**`not_in_corpus`：人工确认后处理**

逐条向用户展示，等待人工判断：

```
[not_in_corpus] {slug}
  断言：{assertion}
  上下文：{context}
  全库最高覆盖率：{best_coverage:.0%}
  → a) 删除整句  b) 保留句子并加 [来源待考]  c) 跳过（误判）
```

用户选择后，LLM 执行对应编辑。

#### 6-F-4 验证

修复完成后，**只对 6-F-3 中实际编辑过的页面**重新运行 QUO23 核验（而非重扫全库），确认 `wrong_pn` 和 `no_citation_needed` 数量归零：

```bash
# 取本次 6-F-3 修改的页面列表（从 quo23-fix-summary.md 提取 slug）
grep "^| " logs/grow/phase6/quo23-fix-summary.md | awk -F'|' '{print $2}' | tr -d ' ' \
  | xargs -I{} find docs/wiki/pages -name "{}.md" > /tmp/quo23-recheck.txt
echo "待复核页面：$(wc -l < /tmp/quo23-recheck.txt)"
# 对上述页面重新执行 QUO23 核验（ADM5 驱动，对象为 /tmp/quo23-recheck.txt 列表）
```

若复核发现新问题，补充修复后再次复核，直到该批次归零。

产出：`logs/grow/phase6/quo23-report.json`（扫描报告）、`logs/grow/phase6/quo23-fix-summary.md`（修复汇总）

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-G"`。

---

### 6-G 全站引用合法性检查（ADM5 × CHK6）

**目标**：对全库所有页面逐页执行引用合法性核验，确保 PN 格式符合规范、引用结构无误。与 6-F（语义核验）互补——6-F 核验引用**指向是否正确**，6-G 核验引用**格式是否合法**。

**执行协议**：用 `ADM5`（串行执行器）驱动 `CHK6`，对 `docs/wiki/pages/` 下全部页面逐页处理，每页间隔 5 秒。

#### 6-G-1 ADM5 × CHK6 串行扫描

**执行主体是 LLM**，ADM5 提供串行迭代纪律，CHK6 是 LLM 对每一页执行的检查规程。

ADM5 调用规格：

```
objects: docs/wiki/pages/ 下各分桶子目录中的全部 .md 文件
         （find docs/wiki/pages -mindepth 2 -name "*.md" | sort）
action:  对文件 {target}，按 CHK6 规程执行引用合法性核验，
         将发现的问题追加到 logs/grow/phase6/chk6-issues.md
间隔:    每页处理完毕后等待 5 秒
```

**每页的执行步骤**（LLM 对 `{target}` 执行 CHK6）：

1. 读取 `{target}` 页面，提取所有行内 PN 引注（`（NNN-PPP）` 或 `(NNN-PPP)`）
2. 检查 PN 格式是否符合 `pn_format_lint` 规范：
   - `WIKI_LANG=zh`：必须用全角括号 `（NNN-PPP）`
   - `WIKI_LANG=en`：必须用半角括号 `(NNN-PPP)`
   - NNN 和 PPP 均为三位数字
3. 检查引注目标是否在 `pn-source.json` 中存在（V2 存在性）
4. 将问题追加到 `logs/grow/phase6/chk6-issues.md`：

```markdown
## {slug}

| 问题类型 | 当前写法 | 说明 |
|---------|---------|------|
| pn_format | (8-41) | 应为三位数 (008-041) |
| pn_not_exist | （999-001） | pn-source.json 中无此 PN |
```

全部页面处理完毕后，汇总统计并打印：

```
CHK6 扫描完成
涉及页面：N 页
问题总数：M 条
  pn_format:     X 条
  pn_not_exist:  Y 条
```

#### 6-G-2 按问题类型修复

两类问题均由 LLM 直接编辑页面文件。用 ADM5 以 `chk6-issues.md` 中的条目为对象，串行逐条处理。

**`pn_format`：修正括号格式**

按 WIKI_LANG 将错误格式（如半宽/位数不足）替换为标准格式。示例：`(8-41)` → `(008-041)`，`（8-41）` → `（008-041）`。

**`pn_not_exist`：人工确认后处理**

逐条向用户展示，等待人工判断：

```
[pn_not_exist] {slug}
  引注：{pn}  上下文：{context}
  → a) 删除引注括号（保留句子）  b) 替换为正确 PN  c) 跳过（误判）
```

用户选择后，LLM 执行对应编辑。

#### 6-G-3 验证

**只对 6-G-2 中实际编辑过的页面**重新运行 CHK6 核验，确认 `pn_format` 归零；`pn_not_exist` 已人工处置。

产出：`logs/grow/phase6/chk6-report.json`（扫描报告）、`logs/grow/phase6/chk6-fix-summary.md`（修复汇总）

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-H"`。

---

### 6-H 全站 Wikify（ADM5 × BLK3）

**目标**：对全库所有 wiki 页面做一次全量 wikilink 注入，确保 Phase 6 新建/修改的页面中出现的实体名全部加上 `[[wikilink]]`。这是 Phase 2/3 per-type wikify 的收网版。

**执行协议**：用 `ADM5`（串行执行器）驱动 `BLK3-wikilink-pass`，对 `docs/wiki/pages/` 下全部页面逐页处理，每页间隔 5 秒。

ADM5 调用规格：

```
objects: docs/wiki/pages/ 下各分桶子目录中的全部 .md 文件
         （find docs/wiki/pages -mindepth 2 -name "*.md" | sort）
action:  对文件 {target}，按 BLK3 规程扫描正文，将已有页面的实体名补充为 [[wikilink]]
间隔:    每页处理完毕后等待 5 秒
```

**每页的执行步骤**（LLM 对 `{target}` 执行 BLK3）：

1. 读取页面正文（跳过 frontmatter 和代码块）
2. 与 `pages.json` 的 `label` / `aliases` 字段比对，识别未加链的实体名
3. 按 BLK3 规范注入 `[[wikilink]]`（同一页面同一实体仅首次加链，标题行不加链）
4. 若无变更则跳过（不写文件）

全部页面处理完毕后：

1. 运行 `wiki/scripts/build_registry.py docs/wiki/pages` 重建注册表
2. 补录 revision 记录（`record_revision.py`），确保 recent/history 界面显示本次变更
3. 统计本次新增 wikilink 总数，写入 `logs/grow/phase6/wikify-summary.md`

产出：`logs/grow/phase6/wikify-summary.md`（新增链接数统计）

完成后将 `butler.json` 的 `grow_phase` 更新为 `"6-Z"`。

---

### 6-Z 成熟期移交

**目标**：完成 GROW 建设周期，将 wiki 交接给 butler 进入 maintenance 模式。

#### 6-Z-1 GROW 总结

撰写 `local/memory/grow_phase6_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase6_completed: {{YYYY-MM-DD}}
new_pages_created: N
flagship_pages: 30
flagship_avg_scn14: N
insight_articles: N
type_fissions: [{source-type} → {new-type}, ...]  # 若无则为 []
pn_issues_fixed: N
---

# Phase 6 洞察落地总结

## 类型体系变更（裂变记录）
## 覆盖率尾部收尾结果
## 主页精选 30 页（flagship-qa.md 汇总）
## 洞察文章建成列表
## PN 质检修复汇总
## 遗留问题与建议
```

#### 6-Z-2 Butler 切换为 maintenance 模式

```python
import json
s = json.load(open('local/state/grow_state.json'))
s['grow_phase'] = 'mature'
s['phase6_end_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)

b = json.load(open('local/config/butler.json'))
b['grow_phase'] = 'mature'
b['mode'] = 'maintenance'
json.dump(b, open('local/config/butler.json', 'w'), ensure_ascii=False, indent=2)
print('Phase 6 state 固化完成，wiki 进入 maintenance 模式')
```

### 6-Z 退出检查

- [ ] `logs/grow/phase6/phase5-handoff.md` 存在（6-0 产出）
- [ ] `logs/grow/phase6/evv7-reviewed-types.md` 存在，所有大型 type（≥ 总页面数 10%）均已审查（裂变或确认否决）（6-A 产出）
- [ ] `logs/grow/phase6/coverage-sprint.md` 存在，高优缺口已处理（6-B 产出）
- [ ] `logs/grow/phase6/flagship-pages.md` 存在，包含 30 页 slug（6-C 产出）
- [ ] `logs/grow/phase6/flagship-qa.md` 存在，30 页全部 ✓完成，SCN14 均 ≥ 88（6-C 产出）
- [ ] insight 文章 ≥ 3 篇（type=insight 页面）（6-D 产出）
- [ ] `logs/grow/phase6/quo23-report.json` 存在，`wrong_pn` 和 `no_citation_needed` 已归零，`not_in_corpus` 已人工处置（6-F 产出）
- [ ] `logs/grow/phase6/quo23-fix-summary.md` 存在（6-F 产出）
- [ ] `logs/grow/phase6/chk6-report.json` 存在，`pn_format` 归零，`pn_not_exist` 已人工处置（6-G 产出）
- [ ] `logs/grow/phase6/chk6-fix-summary.md` 存在（6-G 产出）
- [ ] `logs/grow/phase6/wikify-summary.md` 存在，全站 wikilink 注入完成（6-H 产出）
- [ ] `local/memory/grow_phase6_summary.md` 存在，结论明确
- [ ] state 和 `butler.json` 中 `grow_phase` 已更新为 `mature`，`mode` 为 `maintenance`

> **/loop 协议**：mature 是稳态终止状态，不接受自动循环升档。任何升档操作必须显式用户请求。即使 `/loop continue` 被触发，butler 也不得执行 RCH2/RFT9 等升档 gene——仅允许内务维护操作（HKP）。

---

## Phase 7 — 残差发现与终局收尾（Residual Discovery）

> **定位**：Phase 6 完成后 wiki 已进入 maintenance 模式，所有机械/自动化发现方法（SCN7、SCN28、SCN12、SCN23 等）已穷尽。但字符串匹配和统计方法有系统性盲区——单字名、别名消歧、官职称谓、跨段指代、无名事件。
>
> Phase 7 是对全库 chapter 页面执行一次 SCN29 语义发现（逐 PN 阅读），靠历史常识判断捕捉一切漏网实体。这是建站流程的**最后一道语义网**。
>
> **Phase 7/8/9 的 "post-mature" 定位**：这三个 Phase 在 Phase 6 的 "mature" 声明之后执行，每个 Phase 的 state 写入均将 `grow_phase` 保持为 `"mature"`（不改变 wiki 的 maintenance 状态）。且同步更新 butler.json 以保持标识一致。Phase 10 是 GROW 的最终封关。
>
> **可选性**：本 Phase 为可选。仅当 wiki 团队判断机械发现已边际衰减且仍有明显遗漏时启动。无 PN 编号语料的 wiki 跳过。
>
> **并行度**：利用 Workflow 按 chapter 分片并行，每 chapter 分配一个独立 agent 执行 SCN29 全量 PN 反思。实测效力大幅高于串行处理（避免单 agent 疲劳累积）。

---

### 7-0 前置条件

启动本 Phase 前确认：

- [ ] Phase 6 已完全退出（`butler.json` 中 `grow_phase = mature`，`mode = maintenance`）
- [ ] `docs/wiki/pages.json` 存在且包含目前所有页面
- [ ] `pn-source.json` 存在（含全量 chapter PN 编号索引）
- [ ] chapter 页面列表完整：
  ```bash
  find docs/wiki/pages -name "*.md" -path "*/chapter-*" | sort | wc -l
  ```
- [ ] SCN29 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" SCN29
  ```
- [ ] 候选队列 queue.md 当前为空或已无待建候选（Phase 7 使用独立通道）

若以上任一不满足，不得进入 Phase 7。

---

### 7-1 目标 chapter 确认

列出所有待扫描的 chapter 页面（Phase 7 只扫描 type=chapter 的页面，不扫描词条页面）：

```bash
find docs/wiki/pages -name "*.md" -name "chapter-*" | sort > /tmp/phase7-chapters.txt
echo "待扫描 chapter 数：$(wc -l < /tmp/phase7-chapters.txt)"
```

将 chapter 列表写入 `logs/grow/phase7/chapter-list.md`：

```markdown
# Phase 7 SCN29 扫描目标

| # | chapter slug | 文件名 | 已有词条数 | 上次 SCN29 日期 |
|---|-------------|--------|-----------|----------------|
| 1 | chapter-xxx | ... | N | — |
```

> **已有词条数**：以当前 `pages.json` 中 `chapter: xxx` 标签的页面计数。
> **上次 SCN29 日期**：查 `logs/gene-express/` 下是否有此 chapter 的历史 SCN29 日志。首次全量扫描填 `—`。

---

### 7-2 Workflow 并行 SCN29 反思

**核心执行单元**：用 Workflow 工具为每个 chapter 分配独立 agent，每个 agent 对一个 chapter 页面完整执行 SCN29 Phase 1–5 规程。

#### 7-2-A Workflow 设计

**快捷执行**（一步调用，无需阅读伪代码）：

```
Workflow({scriptPath: "$MEMEX_ROOT/ref/workflows/phase7-scn29-parallel.js"})
```

**手动模式**（如需定制参数）：

```javascript
// 伪代码——实际在 Claude Code 中调用 Workflow 工具
// parallel 模式：每 chapter 一个 agent，无相互依赖
const chapters = readChapterList('/tmp/phase7-chapters.txt')
const results = await parallel(chapters.map(ch => () =>
  agent(`对 chapter「${ch.slug}」执行 SCN29 全量 PN 颗粒度反思发现。

## 工作规范
- 严格按 PN（段落编号）逐个处理，禁止跨 PN 合并
- 用历史常识/领域知识判断哪些实体值得建链
- 覆盖：人物/官职/事件/战役/地点/概念/国家/典籍/太岁纪年术语
- 每 PN 处理后至少停顿 5 秒
- **不读 pages.json**，不预处理去除 wikilink
- 输入保留 [[wikilink]] 标注原样

## 输出格式
每个 chapter 写入 logs/gene-express/YYYY-MM-DD-R<N>-SCN29-${ch.slug}.md：

### 原文
（保留 wikilink 标注的原文）

### 应链未链
- 实体名（备注）

### 缺页面建议
- 实体名（类型，理由）

### 备注
消歧判断依据

同时输出汇总表：

| 实体 | 类型 | 理由 | 出现PN |
|------|------|------|--------|

Mislink 记录：

| PN | 原文 | 当前链接 | 应为 | 严重度 |
|----|------|---------|------|--------|
`, {label: `SCN29:${ch.slug}`, phase: 'SCN29 反思', schema: CHAPTER_SCHEMA}))
))
```

**关键参数**：
- 每 chapter 一个独立 agent，互不等待（parallel 模式）
- 每 agent 输出到独立日志文件 `logs/gene-express/YYYY-MM-DD-R<N>-SCN29-{chapter-slug}.md`
- agent 需返回结构化摘要（发现的实体数、缺页面数、mislink 数）

#### 7-2-B 执行步骤

1. 读取 `/tmp/phase7-chapters.txt` 中的 chapter slug 列表
2. 用 Workflow 的 `parallel()` 或 `pipeline()` 启动 N 个 agent（N ≤ 可用 chapter 数）
3. 每个 agent 独立执行 SCN29 全部 5 个 Phase：
   - **Phase 1**：读取 chapter 页面原文（保留 wikilink 标注）
   - **Phase 2**：逐 PN 语义反思——对未标注实体判断是否值得建链，对已标注 wikilink 检查 mislink
   - **Phase 3**：写入反思日志到 `logs/gene-express/`
   - **Phase 4**：汇总缺页面建议表 + mislink 记录
   - **Phase 5**：将缺页面候选写入独立临时文件 `logs/grow/phase7/candidates/{chapter-slug}.md`
4. 所有 agent 完成后，收集全部 `candidates/*.md` 合并去重

> **注意**：上述步骤 3 之前需确保 `logs/grow/phase7/candidates/` 目录已存在（见 7-3-A 的 `mkdir -p`）。建议在 7-2-A 执行前先执行一次 `mkdir -p logs/grow/phase7/candidates/`。

#### 7-2-C 并发控制

- 默认并发度：min(16, chapter 数, CPU 核数 - 2)
- 超过 30 个 chapter 的项目：分批执行，每批 ≤ 16 个 chapter，批间等待人工确认"本批完成"
- 小 wiki（≤ 5 个 chapter）：单批全量执行

---

### 7-3 候选去重与质量门

所有 agent 完成后：

#### 7-3-A 合并候选

```bash
# 将所有 chapter 的缺页面建议合并为一个文件
mkdir -p logs/grow/phase7/candidates/
cat logs/grow/phase7/candidates/chapter-*.md > /tmp/phase7-all-candidates.md
echo "候选总数：$(grep -c "^\- " /tmp/phase7-all-candidates.md)"
```

#### 7-3-B 去重

与 `pages.json` 比对，剔除已建页面：

```python
import json
candidates = open('/tmp/phase7-all-candidates.md').read()
pages = json.load(open('docs/wiki/pages.json'))['pages']
existing = set(pages.keys())
# 可按 label/aliases 做模糊去重，防止同名异写
```

记录去重结果（写入 `logs/grow/phase7/dedup-report.md`）：

| 来源 chapter | 原始候选 | 已存在 | 新增候选 |
|-------------|---------|-------|---------|
| chapter-xxx | N | M | N-M |

#### 7-3-C SCN6 质量门

对新增候选执行 SCN6 源质量门过滤（剔除语料不足、来源不可靠或琐碎无意义的候选）：

```markdown
# SCN6 过滤记录

| 候选实体 | 初始优先级 | SCN6 判定 | 原因 |
|---------|-----------|----------|------|
| 实体A | P1 | 通过 | 语料充足，有明确语义价值 |
| 实体B | P2 | 否决 | 语料仅 1 段，不足以独立成页 |
| 实体C | P1 | 降为 P2 | 仅在 1 个 PN 中出现 |
```

过滤后的候选写入 `logs/grow/phase7/approved-candidates.md`。

---

### 7-4 遗漏实体建页

对 7-3 过滤后的候选，执行 NEW1 建页。

**建页方式二选一**：

#### 7-4-A 串行建页（默认，适合小批量 ≤ 20 页）

从 `approved-candidates.md` 按优先级从高到低逐条执行：

```markdown
- [ ] P1 create | 实体名 | type | SCN29 PN反思，出现N次
- [ ] P2 stub   | 实体名 | type | SCN29 PN反思，首现 NNN-PPP
```

每轮建页数：≤ 10 条（避免批量质量下降）。

执行 `NEW1` 建页脚本：
```bash
python3 wiki/scripts/add_page.py SLUG - --summary "add: SLUG (SCN29 PN反思)" << 'EOF'
[yaml frontmatter + content]
EOF
```

每建一页后在 `logs/grow/phase7/page-creation-log.md` 追加：

```markdown
| 日期 | 实体 | slug | type | 来源 PN |
|------|------|------|------|---------|
| YYYY-MM-DD | 实体名 | entity-slug | person | chapter-xxx-NNN-PPP |
```

#### 7-4-B Workflow 并行建页（适合大批量 > 20 页）

> **适用条件**：用户 Claude Code 具备 workflow 能力，且候选数 > 20。

候选页面之间无相互依赖（交叉链接由后续 7-5-B 断链清零处理），可安全并行。

```javascript
// 伪代码——用 Workflow pipeline 并行建页
// 一次性建页数上限：40 页（避免 tokens 过度消耗）

const candidates = loadApprovedCandidates('logs/grow/phase7/approved-candidates.md')
const BATCH_SIZE = 10
const batches = candidates.slice(0, 40)      // 上限 40 页/轮
  .reduce((acc, c, i) => {
    const idx = Math.floor(i / BATCH_SIZE)
    if (!acc[idx]) acc[idx] = []
    acc[idx].push(c)
    return acc
  }, [])

const results = await pipeline(
  batches,
  // Stage 1：并行建页——每 agent 建一批
  stage1: (batch) => agent(
    `为以下候选实体逐页创建 wiki 页面（共 ${batch.length} 页）：

${JSON.stringify(batch, null, 2)}

对每页执行 NEW1 建页：
1. 使用 \`python3 wiki/scripts/add_page.py SLUG - --summary "add: SLUG (SCN29 PN反思)"\` 建页
2. 内容至少包含：N 段 prose + PN 引用（(NNN-PPP) 格式），type 与候选一致
3. 每页间隔 2 秒（防止文件系统竞争）
4. 在 logs/grow/phase7/page-creation-log.md 追加记录

注意：
- 新建页面不可依赖同批次其他页面（可能不存在）
- 输出格式：每页一行「✅ slug」或「❌ slug + 失败原因」`,
    { isolation: 'worktree' }   // 各 agent 在独立 worktree 中操作，互不冲突
  ),
  // Stage 2：合并结果
  stage2: (allResults) => mergeCreationLogs(allResults)
)
```

**关键参数**：
- 每 agent 负责 10 页，总并发上限 4 agent（40 页/轮）
- 使用 `isolation: 'worktree'` 确保各 agent 的文件操作互不冲突（worktree 在 agent 完成后自动清理）
- 同一 agent 内的 10 页有 2 秒间隔 → 不会竞态
- 当前轮次不提交 git——建页 + 断链清零 + 注册表重建后统一提交

#### 7-4-C 重建注册表

批次建页完成后：

```bash
python3 wiki/scripts/build_registry.py docs/wiki/pages
```

确认 `pages.json` 包含新建页面。

---

### 7-5 Mislink 修复

收集 7-2 中各 agent 报告的 mislink，汇总到 `logs/grow/phase7/mislink-summary.md`：

按严重度分批修复：

| 严重度 | 定义 | 处理方式 |
|--------|------|---------|
| P0-严重 | 链接指向完全错误的实体 | 立即修复，逐条确认 |
| P1-消歧 | 别名指向错误页面（同名多义） | 批量修复，批量验证 |
| P2-建议 | 链接不够精确（如指向国家而非政权） | 可选修复，记录但不阻塞 |

用 ADM5 串行驱动修复：

```
objects: mislink-summary.md 中的条目（按严重度排序）
action:  对条目 {target} 定位页面中的 [[错误链接]] 替换为 [[正确链接]]
间隔:    每页 5 秒
```

全部修复完成后：

```bash
python3 wiki/scripts/build_registry.py docs/wiki/pages
```

#### 7-5-B 断链清零（别名归页 + 缺页补建）

SCN29 新页面中的 wikilink 可能指向尚未建页的实体（包括本 Phase 同批次新页之间的交叉链接），需做一次断链清零。

**核心逻辑**：扫出全库所有断链 `[[X]]`（`X` 在 `pages.json` 中无对应页面），对每个断链目标名 `X`：

1. **别名归页**：在 `pages.json` 中搜索所有页面的 `label` 和 `aliases` 字段。若 `X` 是某已有页面的别名 → 将 `[[X]]` 修正为 `[[正确slug]]`
2. **缺页补建**：若 `X` 不是任何页面的别名 → 为新页面创建词条（type 从上下文推断或用默认 person），然后 `[[X]]` 自然有目标

```python
import json, pathlib, re

pages = json.load(open('docs/wiki/pages.json'))['pages']

# 建立别名→slug 映射
alias_map = {}
for slug, info in pages.items():
    alias_map[info.get('label', slug)] = slug
    for a in info.get('aliases', []):
        alias_map[a] = slug

# 扫描全库所有 md 文件，提取断链
BROKEN_LINK_RE = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')
broken_links = set()

for md_file in sorted(pathlib.Path('docs/wiki/pages').rglob('*.md')):
    for m in BROKEN_LINK_RE.finditer(md_file.read_text()):
        target = m.group(1).strip()
        if target and target not in pages and target not in alias_map:
            broken_links.add(target)

print(f'断链总数（无对应页面）: {len(broken_links)}')

# 分类处理
to_redirect = []   # 别名归页
to_create = []     # 缺页补建
for target in sorted(broken_links):
    if target in alias_map:
        to_redirect.append((target, alias_map[target]))
    else:
        to_create.append(target)

print(f'可归页（别名匹配）: {len(to_redirect)}')
for old, slug in to_redirect:
    print(f'  [[{old}]] → [[{slug}]]')

print(f'\n需建新页: {len(to_create)}')
for target in to_create:
    print(f'  [[{target}]] → 新建页面')
```

#### 7-5-C 执行归页与补建

**别名归页**：用 ADM5 串行驱动替换：

```
objects: to_redirect 列表中的条目 [(old_name, target_slug)]
action:  在 docs/wiki/pages/ 全库搜索 [[old_name]] 并替换为 [[target_slug]]
间隔:    每页 3 秒
```

**缺页补建**：从 `to_create` 中按优先级逐一补建（参考 7-4 的 NEW1 规则）：

```bash
# 对每个断链目标名，根据上下文判断 type，用 add_page.py 创建
for target in "${to_create[@]}"; do
    # 推断 type（从链接上下文的章节、相邻词条类型等判断）
    python3 wiki/scripts/add_page.py "$target" - --summary "add: $target (Phase 7 断链清零补建)" << 'EOF'
---
id: $target
type: person      # 默认 person，实际执行时按上下文调整
label: $target
aliases: []
tags: []
description: 断链清零补建页面
---
EOF
done
```

执行完成后重建注册表 + backlinks：

```bash
python3 wiki/scripts/build_registry.py docs/wiki/pages
python3 "$MEMEX_ROOT/wiki/scripts/build_backlinks.py" --stats 2>/dev/null \
  || echo "无 build_backlinks.py，跳过"
```

- [ ] 全库断链已清零（`broken_links` 归零）
- [ ] 别名归页已全部执行（`to_redirect` 替换完成）
- [ ] 缺页补建已全部执行（`to_create` 已建页）
- [ ] 注册表和 backlinks 已重建

### 7-6 发现回顾与评估

撰写 `logs/grow/phase7/discovery-summary.md`：

```markdown
# Phase 7 SCN29 残差发现汇总

## 扫描覆盖
- 扫描 chapter 数：N / N（全量）
- 处理 PN 总数：N
- 总耗时：N 轮 / N 分钟

## 发现统计
| 类型 | 数量 |
|------|------|
| 缺页面候选（去重前）| N |
| 缺页面候选（去重后）| N |
| SCN6 过滤后 | N |
| 实际建页 | N |
| Mislink 发现 | N |
| 其中 P0 严重 | N |

## 分类分析
| 机械方法盲区类型 | 本次发现数 | 占比 | 典型案例 |
|----------------|----------|------|---------|
| 单字名（需消歧）| N | % | 秦/齐/赵… |
| 官职称谓 | N | % | 雍门司马… |
| 别名消歧 | N | % | — |
| 事件/战役 | N | % | — |
| 跨段指代 | N | % | — |
| 其他 | N | % | — |

## 对机械发现的补充评估
（分析 SCN7/SCN28/SCN12 等在此次残差发现中被纠正的遗漏模式，
作为后续改进机械发现的依据）
```

---

### 7-7 终局写入

#### 7-7-A 写入 Wiki 总结

在 wiki 的 `local/memory/` 下撰写 `grow_phase7_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase7_completed: {{YYYY-MM-DD}}
chapters_scanned: N / N
pn_processed: N
entities_discovered: N
pages_created: N
mislinks_fixed: N
scn29_method: workflow-parallel
---

# Phase 7 残差发现终局总结

## 执行摘要
## 发现详情
## 分类分析
## 对机械发现方法的改进建议
## 最终建议
```

#### 7-7-B State 写入

```python
import json
s = json.load(open('local/state/grow_state.json'))
s['grow_phase'] = 'mature'
s['phase7'] = {
    'completed': 'YYYY-MM-DD',
    'chapters_scanned': N,
    'pn_processed': N,
    'pages_created': N,
    'mislinks_fixed': N
}
s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
# 同步更新但 butler.json（Phase 7-9 在 mature 状态下运行，不改变 butler.json）
b = json.load(open('local/config/butler.json'))
b['grow_phase'] = 'mature'
json.dump(b, open('local/config/butler.json', 'w'), ensure_ascii=False, indent=2)
print('Phase 7 状态固化完成')
```

#### 7-7-C 最终 git commit

```bash
git add logs/grow/phase7/
git add local/memory/grow_phase7_summary.md
git add local/state/grow_state.json
git add docs/wiki/pages.json
bash wiki/scripts/skill_commit.sh "phase7: SCN29 残差发现终局完成（N 章 N PN，建页 N，修 mislink N）"
```

---

### 7-X 退出条件

- [ ] Phase 6 mature 退出条件全部满足（前置条件中确认）
- [ ] 所有 chapter 页面均已执行 SCN29 PN 反思（`logs/gene-express/` 中存在对应日志）
- [ ] 反思日志格式合规，每 PN 一条记录
- [ ] 缺页面建议已经 SCN6 质量门过滤
- [ ] `logs/grow/phase7/approved-candidates.md` 存在
- [ ] 所有通过质量门的候选已执行 NEW1 建页（或注明因素材不足跳过）
- [ ] `page-creation-log.md` 包含所有新建页面记录
- [ ] 注册表已重建，`pages.json` 包含新建页面
- [ ] Mislink 按严重度已全部修复（P0/P1 必修复，P2 可选）
- [ ] 断链列表已清零（7-5-B），Wikify + backlinks 重建已完成
- [ ] `logs/grow/phase7/discovery-summary.md` 存在，含分类分析
- [ ] `local/memory/grow_phase7_summary.md` 存在，结论明确
- [ ] state 中 `grow_phase = mature`，`phase7` 字段已写入
- [ ] 已执行最终 git commit

---

### 与 SCN29 gene 的关系

Phase 7 是 SCN29 的最大实战场景。SCN29 定义单次 PN 反思的微操作规程，Phase 7 定义 SCN29 在 wiki 成熟期的组织调度框架。两者关系：

| 维度 | SCN29 gene | Phase 7 |
|------|-----------|---------|
| 颗粒度 | 单 PN 微操作 | 全 chapter 宏观调度 |
| 执行体 | 单 agent | Workflow × N agent |
| 输出 | 单日志文件 | 合并候选 + 去重 + 建页 + mislink 修复 |
| 适用范围 | 任意 SCN29 场景 | 仅 post-mature 终局扫描 |
| 必读陷阱 | SCN29 §已知陷阱清单 | 同左，Phase 7 执行前须熟读 |

参考 SCN29 的已知陷阱清单（见 `skills/gene/SCN29-pn-reflect-discover.md §已知陷阱清单`），其中最关键的陷阱及其在 Workflow 并行场景下的应对：

| # | 陷阱 | 并行场景风险 | 应对 |
|---|------|------------|------|
| 1 | 擅自批处理 | 单个 agent 直觉"好像没漏"而跳过多 PN | 每 agent prompt 首行强制声明：严格按 PN 逐段处理 |
| 2 | 速度过快 | 无停顿导致遗漏 | SCN29 gene 要求的 5 秒停顿由 agent 自行控制 |
| 3 | 单字名遗漏 | 跨消歧上下文丢失 | 每 agent 读取完整 chapter 后处理，非增量流式 |
| 4 | 官职归为人物 | 各 agent 判断标准不一致 | 统一 prompt 指令：「实体名是官衔即为官职类型」 |

---

## Phase 8 — 残余质量重组与终局核验（Residual Quality Refactor）

> **定位**：Phase 6 已完成全库体检、Phase 7 已完成残差发现。此时 wiki 内容已基本完整，但页面经过多轮 enrich 后，**其中长度在前 20% 的页面**存在严重的前后不一致、内容重复、叙事结构断裂问题。RFT2（节级重组）无法处理段落内部的问题，需 RFT9 做段落级叙事深度重组。
>
> 重组完成后，用 EXIT-GATE 对修改页面做五门检查，再用 QUO23（行内 PN 断言核验）+ QUO24（引文 PN 准确度核验）对**全库所有页面**做最终 PN 收网。这是 wiki 进入永久 maintenance 前的最后一个质量门。
>
> **三阶段流水线**：① 长页面 RFT9 重组（Workflow 并行） → ② EXIT-GATE 复核 → ③ 全库 QUO23 × QUO24 终局核验
>
> **并行度**：阶段①利用 Workflow 按 page 分片并行；阶段②为每个修改页面独立 EXIT-GATE；阶段③ QUO23 和 QUO24 为两个独立 Workflow 并行。

---

### 8-0 前置条件

启动本 Phase 前确认：

- [ ] Phase 7 已完全退出（或经评估跳过 Phase 7，wiki 已在 maintenance 模式）
- [ ] `docs/wiki/pages.json` 存在且包含所有当前页面
- [ ] `data/pn-source.json` 存在（QUO23 和 QUO24 均依赖此文件）
- [ ] RFT9 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" RFT9
  ```
- [ ] `check_size_loss.py` 存在（RFT9 后置检查依赖）
  ```bash
  ls wiki/scripts/butler/check_size_loss.py 2>/dev/null || echo "无此脚本，改用 wc 比对"
  ```
- [ ] QUO23 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" QUO23
  ```
- [ ] QUO24 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" QUO24
  ```

若以上任一不满足，不得进入 Phase 8。

---

### 8-1 长页面识别

#### 8-1-A 长度排序

测量 `docs/wiki/pages/` 下所有词条页面的字节数，按降序排列，取前 20%：

```bash
# 排除 chapter 页面（只处理词条页面）
find docs/wiki/pages -name "*.md" -not -path "*/chapter-*" | sort > /tmp/phase8-all-pages.txt
TOTAL=$(wc -l < /tmp/phase8-all-pages.txt)
TOP20=$(( (TOTAL + 4) / 5 ))  # 向上取整 20%
echo "词条总页数：$TOTAL，前 20% 阈值：$TOP20 页"

# 按字节数降序排列
for f in $(cat /tmp/phase8-all-pages.txt); do
  echo "$(wc -c < "$f") $f"
done | sort -rn > /tmp/phase8-page-lengths.txt

# 取前 20%
head -n "$TOP20" /tmp/phase8-page-lengths.txt > /tmp/phase8-top20.txt

# 确认阈值
THRESHOLD=$(tail -1 /tmp/phase8-top20.txt | awk '{print $1}')
echo "前 20% 最低字节数：$THRESHOLD"
echo "待重组页面数：$(wc -l < /tmp/phase8-top20.txt)"
```

#### 8-1-B 检查 enrich 轮次

对前 20% 页面，逐一检查其 `revision_history` 或 `quality` 字段，确认 enrich 轮次：

```python
import json, re
from pathlib import Path

pages = json.load(open('docs/wiki/pages.json'))['pages']
top20 = [line.strip().split(' ', 1)[1] for line in open('/tmp/phase8-top20.txt')]

enrich_count = {}
for path in top20:
    slug = Path(path).stem
    p = pages.get(slug, {})
    # 从 revision_history 或 CHANGELOG 推算 enrich 次数
    enrich_n = p.get('enrich_count', 0)
    quality = p.get('quality', 'stub')
    enrich_count[slug] = {'enrich_n': enrich_n, 'quality': quality}

# 输出 enrich >= 3 的页面（多轮 enrich 是高危标记）
print("enrich >= 3 的长页面:")
for slug, info in sorted(enrich_count.items(), key=lambda x: -x[1]['enrich_n']):
    if info['enrich_n'] >= 3:
        print(f"  {slug}: {info['enrich_n']} 次 enrich, quality={info['quality']}")
```

#### 8-1-C 确定目标列表

写入 `logs/grow/phase8/refactor-pages.md`：

```markdown
# Phase 8 RFT9 重组目标

| # | slug | 字节数 | enrich 次数 | quality | 诊断症状 |
|---|------|--------|-----------|---------|---------|
| 1 | xxx  | 15,432 | 5 | standard | 同事件多节重复、时间线断裂 |
| 2 | yyy  | 12,800 | 4 | standard | 同类信息散落多处 |
| ... | ... | ... | ... | ... | ... |
```

> 诊断症状在 8-2 执行时由 agent 填入，此处留空。

---

### 8-2 Workflow 并行 RFT9 逻辑重组

**核心执行单元**：用 Workflow 为每个长页面分配独立 agent，每个 agent 对一个页面完整执行 RFT9 五步规程。

#### 8-2-A Workflow 设计

**快捷执行**（一步调用，无需阅读伪代码）：

```
Workflow({scriptPath: "$MEMEX_ROOT/ref/workflows/phase8-rft9-parallel.js"})
```

**手动模式**（如需定制参数）：

```javascript
const refactorPages = readPageList('/tmp/phase8-top20.txt')
const results = await parallel(refactorPages.map(page => () =>
  agent(`对页面「${page.slug}」执行 RFT9 段落/叙事逻辑深度重组。

## 工作规范（RFT9 铁律）
- ✅ 全部内容必须保留（合并去重例外）
- ✅ 允许调整段落顺序
- ✅ 允许合并表述同一事物的分散段落
- ✅ 允许补不超过 2 句的简短过渡句衔接逻辑断层
- ❌ 不得新增与页面无关的内容
- ❌ 不得以重组为名顺带 enrich（如需 enrich 拆为独立动作）

## 执行步骤
1. **诊断段落结构问题**
   - 扫描全文，标记重复叙事段落
   - 识别分散在各节的同类信息
   - 标注时间线断裂点
2. **识别重复和分散信息**
   - 对每处重复做"保留哪个版本"的决策（保留引用更完整的位置）
   - 对分散同类信息归类合并
3. **设计新段落次序**
   - 按叙事逻辑重组段落顺序
   - 逻辑断层处补过渡句（≤2 句）
4. **执行重组**
   - 合并去重后写入页面
   - 保留全部非重复内容
5. **验证无内容损失**
   - 用 wiki/scripts/butler/check_size_loss.py 或 wc 比对重组前后的字节数
   - 字节数减少 ≥20% → 标记为 CRITICAL 回滚

## 输出要求
- 重组完成后，直接写入页面文件
- 在 logs/grow/phase8/rft9-{slug}.md 记录诊断报告：

### 诊断
- 重复段落：N 处
- 同类信息分散：N 处
- 时间线断裂：N 处
- 其他问题：...

### 重组方案
- 新段落顺序说明
- 合并记录（保留的版本）
- 过渡句（如有）

### 验证
- 重组前字节数：N
- 重组后字节数：N
- 内容损失检查：PASS/FAIL
`, {label: `RFT9:${page.slug}`, phase: 'RFT9 重组', schema: RFT9_SCHEMA}))
))
```

#### 8-2-B 执行步骤

1. 读取 `/tmp/phase8-top20.txt` 中的页面 slug 列表
2. 用 Workflow 的 `parallel()` 启动 N 个 agent（N ≤ min(20, CPU 核数 - 2)）
3. 每个 agent 独立执行 RFT9 五步：
   - 读取页面原文（含 frontmatter）
   - 诊断段落结构问题
   - 设计重组方案 → 执行重组 → 写入文件
   - 验证无内容损失 → 写入诊断日志
4. 所有 agent 完成后，收集全部 `rft9-*.md` 日志

#### 8-2-C 失败处理

若某页面 agent 报告内容损失（CRITICAL），则：

```bash
git checkout -- docs/wiki/pages/*/${slug}.md
echo "注意：${slug} 重组回滚，标记为 FAIL 待人工处理"
```

记录到 `logs/grow/phase8/rft9-failures.md`。

---

### 8-3 EXIT-GATE 复核

对 8-2 中所有成功重组的页面，逐页执行 EXIT-GATE 五门检查。

#### 8-3-A Workflow 并行 EXIT-GATE

```javascript
const modifiedPages = getModifiedPages()  // 从 rft9-*.md 日志中提取已修改页面
const exitResults = await parallel(modifiedPages.map(page => () =>
  agent(`对页面「${page.slug}」执行 EXIT-GATE 五门质量检查。

## G1 — 内容完整性
- 字节数减少 ≥20% 此前阶段已检查，此处仅做二次确认
- 关键节是否存在（按模板 schema 检查）
- 若有异常直接标记 FAIL

## G2 — 格式与质量（E1-E7）
| E# | 检查项 | 通过条件 |
|----|--------|---------|
| E1 | frontmatter 结构完整 | 所有必填字段存在 |
| E2 | quality 达到目标 | 不低于重组前的 quality 级别 |
| E3 | 必填字段非空 | title、description 等不为空 |
| E4 | 标题无 wikilink | 无 [[...]] 在 ## 标题行 |
| E5 | PN 引用合法性 | inline PN 格式正确 |
| E6 | 行文规范 | 无 AI 链式表达，段落合理 |
| E7 | blockquote 有 PN | 所有 > 行后有引注（NNN-PPP） |

> 注：本阶段 EXIT-GATE 只检查 RFT9 重组页面，E8（RCH2 仅追加约束）和
> E9（QRY2 后置 wikilink 覆盖率）不适用，故省略。若抽检页面兼有 RCH2/QRY2
> 历史，在 G5 中做补充确认。

## G3 — 写作质量
- PN 支撑叙事段落（关键断言有引用）
- 无冗余重复（RFT9 已验证，此处抽检）
- 无主观评价词汇
- 无 AI 链式破折号表达

## G4 — 记录完整性（本阶段简化）
- 确认重组日志已写入 logs/grow/phase8/
- pages.json 无须更新（RFT9 不改 frontmatter type）

## G5 — 系统集成（抽检模式）
- 在 logs/grow/phase8/exit-gate.md 对应行标记：

| {slug} | G1 | G2 | G3 | G4 | G5 | 结论 |
|--------|----|----|----|----|----|------|
`, {label: `EXIT-GATE:${page.slug}`, phase: 'EXIT-GATE 复核'}))
))
```

#### 8-3-B 汇总

写入 `logs/grow/phase8/exit-gate.md`：

```markdown
# Phase 8 EXIT-GATE 汇总

| slug | G1 | G2 | G3 | G4 | G5 | 结论 |
|------|-----|-----|-----|-----|-----|------|
| xxx | PASS | PASS | PASS | PASS | PASS | ✅ |
| yyy | PASS | PASS | WARN | PASS | PASS | ✅ |
| zzz | FAIL | - | - | - | - | ❌ 回滚 |

## 回滚明细
- zzz：G1 失败，关键节丢失 → 已回滚，待人工处理
```

---

### 8-4 QUO23 全库行内 PN 断言核验

**目标**：对全库所有页面执行行内 PN 断言语义核验（Phase 6 6-F 的后续补扫）。Phase 8 的 RFT9 可能改变了段落顺序和叙事结构，QUO23 重新确认所有 PN 断言仍指向正确的原文段落。

#### 8-4-A Workflow 并行 QUO23 扫描

按本章（chapter）分片并行扫描，每 chapter 一个 agent：

```javascript
const chapters = getChapterList()  // 所有 chapter slug
const quo23Results = await parallel(chapters.map(ch => () =>
  agent(`对 chapter「${ch.slug}」下的所有页面执行 QUO23 行内 PN 断言核验。

## 规程
1. 对 ${ch.slug} chapter 目录下每页：
   - 读取页面正文，提取所有行内 PN 断言（排除 blockquote 行）
   - 对每个断言，在 pn-source.json 中找到对应段落，计算关键词覆盖率
   - 分类：ok / wrong_pn / no_citation_needed / not_in_corpus
2. 输出 logs/grow/phase8/quo23-${ch.slug}.md：

| slug | 类型 | 当前 PN | 断言摘要 | 建议 | 覆盖率 |
|------|------|---------|---------|------|--------|

## 阈值
- min_coverage = 0.3（CJK）/ 0.4（Latin）
- partial_threshold = 0.1
`, {label: `QUO23:${ch.slug}`, phase: 'QUO23 全库扫描'}))
))
```

#### 8-4-B 问题修复

汇总所有 chapter 的问题，写入 `logs/grow/phase8/quo23-issues.md`，逐条修复：

| 类型 | 修复方式 | 批量性 |
|------|---------|--------|
| `wrong_pn` | 替换为建议的 PN | 批量自动修复 |
| `no_citation_needed` | 删去 PN 括号 | 批量自动修复 |
| `not_in_corpus` | 人工确认（删除/保留/[来源待考]） | 逐条确认 |

用 ADM5 串行驱动修复：

```
objects: quo23-issues.md 中的条目
action:  对条目 {target} 定位页面中的 PN，按类型执行对应修复
间隔:    每页 5 秒
```

#### 8-4-C 验证

只对实际编辑过的页面重新运行 QUO23 核验，确认 `wrong_pn` 和 `no_citation_needed` 归零。

产出：`logs/grow/phase8/quo23-report.json`、`logs/grow/phase8/quo23-fix-summary.md`

---

### 8-5 QUO24 全库引文 PN 准确度核验

**目标**：对全库所有页面的 blockquote（引文块）做 PN 准确性审计——这是 QUO23（行内断言）的互补核验。

#### 8-5-A Workflow 并行 QUO24 扫描

与 8-4 并行执行（独立 Workflow），同样按 chapter 分片：

```javascript
const chapters = getChapterList()
const quo24Results = await parallel(chapters.map(ch => () =>
  agent(`对 chapter「${ch.slug}」下的所有页面执行 QUO24 引文 PN 准确度审计。

## 规程
1. 对 ${ch.slug} chapter 目录下每页：
   - 扫描所有含 PN 引注的 blockquote（> ...（NNN-PPP））
   - 逐条验证 PN 在 pn-source.json 中存在
   - 引文文字与原文段落的字符相似度 ≥ 85%
2. 每页输出 issue 列表：

| slug | 类型 | PN | 相似度 | wiki 引文 | corpus 原文 |
|------|------|----|--------|----------|------------|

## 类型
- pn_not_found：PN 编号在 pn-source.json 不存在
- text_mismatch：引文相似度 < 85%

## 阈值
- min_similarity = 0.85（字符重叠）
`, {label: `QUO24:${ch.slug}`, phase: 'QUO24 全库扫描'}))
))
```

#### 8-5-B 问题修复

汇总写入 `logs/grow/phase8/quo24-issues.md`，按类型处理：

| 类型 | 修复方式 | 说明 |
|------|---------|------|
| `pn_not_found` | 删除 blockquote 的 PN，或搜索正确 PN | 人工确认后修复 |
| `text_mismatch` | 替换引文文字或修正 PN 编号 | 以 corpus 为准 |

可用 QUO6（单页 PN 核验+自动修正）或 FIX9（三层审计含归因）辅助修复。

#### 8-5-C 验证

对修复页面重新运行 QUO24 核验，确认问题归零。

产出：`logs/grow/phase8/quo24-report.json`、`logs/grow/phase8/quo24-fix-summary.md`

---

### 8-6 终局总结

#### 8-6-A 撰写总结

写入 `logs/grow/phase8/phase8-summary.md`：

```markdown
# Phase 8 残余质量重组终局总结

## 长页面重组
- 候选重组页面（前 20%）：N 页
- 成功重组：N 页
- 失败回滚：N 页（原因：...）
- 合计减少重复段落：N 处
- 合并分散同类信息：N 处
- 修复时间线断裂：N 处
- 补充过渡句：N 句

## EXIT-GATE 结果
- 全部 PASS：N 页
- 含 WARN 通过：N 页
- FAIL 回滚：N 页

## QUO23 行内 PN 核验
- 扫描页面数：N
- 问题总数：N
  - wrong_pn 修复：N
  - no_citation_needed 修除：N
  - not_in_corpus 人工处置：N

## QUO24 引文 PN 核验
- 扫描页面数：N（含 PN blockquote 的页面）
- 问题总数：N
  - pn_not_found 修复：N
  - text_mismatch 修复：N
```

写入 `local/memory/grow_phase8_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase8_completed: {{YYYY-MM-DD}}
pages_refactored: N
quo23_issues_fixed: N
quo24_issues_fixed: N
exit_gate_pass: N / N
---

# Phase 8 残余质量重组终局总结

## 执行摘要
## RFT9 重组详情
## EXIT-GATE 结果
## QUO23 行内 PN 核验
## QUO24 引文 PN 核验
## 最终质量评估
## 建议进入永久 maintenance 的结论
```

#### 8-6-B State 写入

```python
import json
s = json.load(open('local/state/grow_state.json'))
s['grow_phase'] = 'mature'
s['phase8'] = {
    'completed': 'YYYY-MM-DD',
    'pages_refactored': N,
    'quo23_issues_fixed': N,
    'quo24_issues_fixed': N,
    'exit_gate_pass': N,
    'exit_gate_total': N
}
s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
# 同步更新 butler.json（Phase 7-9 在 mature 状态下运行，保持标识一致）
b = json.load(open('local/config/butler.json'))
b['grow_phase'] = 'mature'
json.dump(b, open('local/config/butler.json', 'w'), ensure_ascii=False, indent=2)
print('Phase 8 状态固化完成')
```

#### 8-6-C 最终 git commit

```bash
git add logs/grow/phase8/
git add local/memory/grow_phase8_summary.md
git add local/state/grow_state.json
bash wiki/scripts/skill_commit.sh "phase8: 残余质量重组终局（RFT9 N 页重组 + QUO23/24 全库核验）"
```

---

### 8-X 退出条件

- [ ] Phase 8 前置条件全部满足
- [ ] 全部 candidate 长页面已执行 RFT9 重组（或注明回滚待人工处理）
- [ ] `logs/grow/phase8/` 下存在每页的 RFT9 诊断日志
- [ ] 字节数减少 ≥20% 的页面已回滚（`rft9-failures.md` 记录）
- [ ] 修改页面均通过 EXIT-GATE（或回滚）（`exit-gate.md` 记录）
- [ ] QUO23 全库扫描完成（`quo23-report.json` 存在）
- [ ] QUO23 的 `wrong_pn` 和 `no_citation_needed` 已归零
- [ ] QUO23 的 `not_in_corpus` 已人工处置
- [ ] QUO24 全库扫描完成（`quo24-report.json` 存在）
- [ ] QUO24 的 `pn_not_found` 和 `text_mismatch` 已修复归零（或注明跳过）
- [ ] `logs/grow/phase8/phase8-summary.md` 存在且完整
- [ ] `local/memory/grow_phase8_summary.md` 存在且完整
- [ ] state 中 `grow_phase = mature`，`phase8` 字段已写入
- [ ] 已执行最终 git commit

---

### 与 Phase 6 的关系

| 维度 | Phase 6 | Phase 8 |
|------|---------|---------|
| 触发条件 | Phase 5 完成 | Phase 7 完成（或直接跳过 Phase 7）|
| 主要动作 | 全库体检 + 洞察文章 + 精选页面 | 长页面 RFT9 + QUO23/24 终局核验 |
| PN 核验 | 仅 QUO23（行内断言） | QUO23 × QUO24（双轨核验） |
| 重组 | 无（Phase 6 无重组基因） | RFT9 段落级深度重组 |
| Workflow 并行 | 无（ADM5 串行） | 三阶段均 Workflow 并行 |
| 产出 | insight 文章 + 旗舰页面 | RFT9 重组页 + PN 归零 |
| 退出状态 | maintenance | maintenance（Phase 8 后不再有 GROW Phase）|

---

### 已知风险

1. **RFT9 内容损失**：最严重的风险。`wiki/scripts/butler/check_size_loss.py` 和字节数比对是防御，但脚本可能未覆盖所有度量（如仅字节数而忽略语义完整性）。建议对前 5 页先人工抽检一页，确认流程正确后再批量执行。
2. **QUO23/QUO24 假阳性**：相似度算法（字符重叠）对文言文/短文本可能产生误判。min_coverage 和 min_similarity 阈值建议按 wiki 语言调整。
3. **并发读写冲突**：Workflow 中多个 agent 可能同时写同一页面，需确保 agent 任务互斥（Phase 8 已按章/按页分片，不重叠）。

---

## Phase 9 — 语义聚合与洞察终章（Semantic Aggregation & Insight Finale）

> **定位**：Phase 8 完成所有页面的重组和质量核验后，wiki 的内容和格式均已成熟为「可信基座」。此时 wiki 已拥有足够的同类型词条、规整的 frontmatter 字段、干净的数据（PN 归零）。但页面之间仍是孤立的——缺少跨词条的宏观视图，缺少从语料到洞察的跨层连接。
>
> Phase 9 是 GROW 的最后一次扩增，旨在建立 wiki 的**知识网络层**。不再建普通词条，而是建三种新类型的页面：
>
> | 页面类型 | type 字段 | 目的 | 主力 gene |
> |---------|----------|------|----------|
> | **聚合页**（Semantic Query）| `list` | 跨词条的动态索引/统计/排行/时间线 | QRY2 |
> | **洞察页**（Insight Article）| `insight` | 有论点的分析性综述，基于 SCN26 发现的跨实体关联 | SCN26 → 内联 LLM（按"论点→证据→结论"框架撰写）|
> | **技能级页面**（Skill-level Meta）| `skill` | 对 wiki 本身建设模式的回顾与模式抽象 | 内联代理 |
>
> **四条主线**：① 全元数据治理（为聚合页铺路）→ ② 聚合页系统建设（多类型 query 页面）→ ③ 洞察页建设（跨实体分析性综述）→ ④ 技能级元页面建设（建设模式回顾）。
>
> **并行度**：主线①为串行批量治理；主线②③④利用 Workflow 并行建设，互不阻塞。

---

### 9-0 前置条件

启动本 Phase 前确认：

- [ ] Phase 8 已完全退出（或经评估跳过 Phase 8）
- [ ] `docs/wiki/pages.json` 存在且包含所有当前页面
- [ ] `data/pn-source.json` 存在
- [ ] QRY2 + QRY3 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" QRY2
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" QRY3
  ```
- [ ] FLD9 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" FLD9
  ```
- [ ] SCN26 gene 文件存在：
  ```bash
  bash "\${MEMEX_ROOT:?}/wiki/scripts/gene_lookup.sh" SCN26
  ```
- [ ] `lint_query_blocks.py` 存在：
  ```bash
  ls wiki/scripts/lint_query_blocks.py
  ```
- [ ] 词条数量足够支持语义聚合（建议 ≥ 50 词条，否则聚合视图价值不大）：
  ```python
  python3 -c "
  import json
  d = json.load(open('docs/wiki/pages.json'))
  entry_types = {v.get('type') for v in d['pages'].values()}
  entries = sum(1 for v in d['pages'].values() if v.get('type') not in ('chapter', 'list', 'insight', 'skill'))
  print(f'词条类页面数：{entries}')
  print(f'已有聚合/洞察/技能页数：{sum(1 for v in d['pages'].values() if v.get('type') in (\"list\", \"insight\", \"skill\"))}')
  "
  ```

若以上任一不满足，不得进入 Phase 9。

---

### 9-A 元数据治理（Metadata Governance）

**目标**：在建设聚合页之前，系统地治理所有词条的 frontmatter 元数据字段，确保 query 块依赖的过滤字段（`era`、`nationality`、`affiliation`、`field`、`born`、`died`、`tags`等）覆盖率 ≥ 50%。

#### 9-A-1 字段覆盖率盘点

```python
import json
from collections import Counter

d = json.load(open('docs/wiki/pages.json'))
pages = d['pages']

# 排除 chapter 等非词条类型
entries = {k: v for k, v in pages.items()
           if v.get('type') not in ('chapter', 'list', 'insight', 'skill')}

# 统计各字段覆盖率
KEY_FIELDS = ['type', 'era', 'nationality', 'affiliation', 'field',
              'born', 'died', 'tags', 'aliases', 'description', 'region', 'dynasty']

coverage = {}
for field in KEY_FIELDS:
    filled = sum(1 for v in entries.values() if v.get(field))
    coverage[field] = {
        'filled': filled,
        'total': len(entries),
        'rate': filled / len(entries) if entries else 0
    }
    print(f'{field:15s} {filled:4d}/{len(entries):3d} ({filled/len(entries)*100:5.1f}%)')

# 识别覆盖率 < 50% 的字段（上述 KEY_FIELDS 中性字段，非通用型跳过）
below_50 = {k: v for k, v in coverage.items() if v['rate'] < 0.50 and k != 'dynasty'}
print(f'\n覆盖率 < 50% 的字段（需 FLD9 治理）：{list(below_50.keys())}')
```

写入 `logs/grow/phase9/field-coverage-baseline.md`。

#### 9-A-2 分类目执行 FLD9 批量回填

对覆盖率 < 50% 且语义值可从正文推断的字段（如 `era`、`nationality`、`affiliation`、`field`、`region`），按字段分批次执行 FLD9 治理：

```
执行链：每批次 1 个字段 → FLD9 批量回填 → 重新计算覆盖率
```

```bash
# 按字段逐个执行，不并行（frontmatter 写锁防冲突）
for field in era nationality affiliation field region; do
    echo "== 治理字段: $field =="
    echo "== 治理字段: $field =="
    # FLD9 批量回填函数定义见 skills/gene/FLD9-query-field-normalize.md
    # 此处为内联实现骨架，实际执行时参考该 gene 的 batch_fill_field 代码
    python3 << 'PYEOF'
    import json, pathlib
    pages_dir = 'docs/wiki/pages'
    pages_json_path = 'docs/wiki/pages.json'
    target_field = '$field'
    report = {'filled': 0, 'skipped': 0, 'total_missing': 0}
    d = json.load(open(pages_json_path))
    for slug, info in d['pages'].items():
        if info.get('type') in ('chapter','skill','list','insight'): continue
        if info.get(target_field): continue
        report['total_missing'] += 1
        content = (pathlib.Path(pages_dir) / f'{slug}.md').read_text()
        # 从正文推断字段值（参考 FLD9 gene 的 infer_field_from_content）
        inferred = None
        # 简化推断逻辑：按字段类型做关键词匹配，实际按 wiki 领域覆盖
        if inferred:
            report['filled'] += 1
        else:
            report['skipped'] += 1
    print(f'已填: {report["filled"]}, 跳过: {report["skipped"]}, 缺失: {report["total_missing"]}')
    PYEOF
当标准 KEY_FIELDS 不足以支持 wiki 领域特有的语义查询时，引入自定义 frontmatter 字段：

| 字段 | 适用领域 | 示例值 | 推断来源 |
|------|---------|-------|---------|
| `dynasty` | 中国史 | `西汉`、`东汉`、`唐` | 正文年代、官职称呼 |
| `era` | 通用 | `1950s`、`2000s`、`战国` | 生卒年、主要活动期 |
| `region` | 地理 | `中原`、`江南`、`关中` | 籍贯、活动范围 |
| `fate` | 人物 | `善终`、`被诛`、`战死` | 列传末尾的结局描述 |
| `event_type` | 事件 | `战役`、`政变`、`天象` | 类型归类 |

自定义字段需先确认其在 `pages.json` 中有 ≥ 10 条已填写记录（表明语料中存在此维度），再决定是否推广。

#### 9-A-4 验收

- [ ] 每个词条类 type 的 `description` 字段覆盖率 100%
- [ ] 核心过滤字段（按 wiki 选 3-5 个）覆盖率 ≥ 50%
- [ ] 前端 query 块中将要使用的所有过滤字段均已治理
- [ ] 所有字段值有正文依据（无可疑空白填写）

完成后进入 9-B。

---

### 9-B 聚合页系统建设（Semantic Query Pages）

**目标**：基于治理后的元数据，用 QRY2 系统性地建设 4–8 类聚合页（type=list），使 wiki 具有完整的跨词条宏观视图。

#### 9-B-1 聚合页候选设计

以下为通用候选，各 wiki 按领域选取并补充自定义候选：

| # | 聚合主题 | 类型索引 | 过滤条件 | 排序/分组 | 用途 |
|---|---------|---------|---------|----------|------|
| 1 | 全量词条索引 | 全部 | 无 | `sort: label` | 字母/拼音索引 |
| 2 | 人物索引 | person | 无 | `sort: label` | 全部人物一览 |
| 3 | 事件时间线 | event | `era: NOT NULL` | `sort: era, fields: [label, era, description]` | 按年代排列事件 |
| 4 | 地理索引 | place | `region: NOT NULL` | `fields: [label, region]` | 按地域归类 |
| 5 | 组织/机构索引 | organization | `affiliation: NOT NULL` | `sort: label` | 机构层级展示 |
| 6 | 概念索引 | concept | `field: NOT NULL` | `group_by: field` | 按领域分组概念 |
| 7 | 引用最多 Top 50 | 全部 | 无 | `sort: total_refs, limit: 50` | 重要度排行 |
| 8 | 跨章最广 Top 50 | 全部 | 无 | `sort: total_chapters, limit: 50` | 影响面排行 |
| 9 | 质量排行 | 全部 | 无 | `sort: quality_score, limit: 50` | 质量标杆页 |
| 10 | 年代分布 | 全部（有 era） | `era: NOT NULL` | `group_by: era, fields: [era, count] display: table` | 年代统计分布 |
| 11 | 标签云索引 | 全部 | `tags: NOT NULL` | `group_by: tags` | 按标签多维度组织 |
| 12 | 待填充字段索引 | 全部 | `birthday: NULL` | — | 元数据治理缺口提醒 |

**显示模式**：`list`（默认，label 列表）和 `table`（含多列字段信息的表格）。

#### 9-B-2 Workflow 并行 QRY2 建设

```javascript
const candidates = getCandidateList()  // 从 9-B-1 选取
const queryResults = await parallel(candidates.map(c => () =>
  agent(`创建查询页面「${c.title}」（type=list）。

## 执行规程（QRY2）
1. 设计页面 frontmatter（type=list）
2. 写引言段（1-3 句说明本页用途）
3. 设计 ::: query 块参数：
   - type / type_any 过滤
   - 字段过滤（era / nationality / etc.）
   - sort / order / limit
   - display: table / list
   - fields 列定义（table 模式）
4. 如需要可在 H2 节中放多个 query 块
5. 通过 add_page.py 写入
6. 运行 QRY3 lint 无 error

## 字段覆盖要求
- 所有过滤字段覆盖率须已由 9-A 治理至 ≥ 50%
- 若某候选仍需某字段但覆盖面不足 -> 跳过并注明原因

## 输出
- 写入 docs/wiki/pages/{slug}.md
- 确认 QRY3 lint 无 error
- 确认查询结果非空
`, {label: `QRY2:${c.title}`, phase: 'QRY2 聚合页'}))
))
```

#### 9-B-3 验收

- [ ] 每类聚合页 QRY3 lint 无 error
- [ ] 每页至少一个 query 块渲染非空
- [ ] 每页 type=list，frontmatter 完整，引言段必写
- [ ] 页面主体无硬编码词条列表（全部来自 query 块）
- [ ] 页面质量档至少 basic

---

### 9-C 洞察页建设（Insight Articles）

**目标**：基于 SCN26 发现的跨实体关联假设，将其转化为 `type=insight` 的分析性综述文章。Phase 6-D 已建 ≥ 3 篇洞察文章，Phase 9-C 在此基础上深挖到 8-15 篇完整覆盖。

#### 9-C-1 SCN26 洞察发现

运行 SCN26 全库扫描（重激活 focus，用方法 A+B+C 组合）：

### 方法 A — 共现分析（手动执行）

在同类型历史人物的词条中，识别同 chapter 出现 ≥ 3 次但无 wikilink 互连的实体对。

### 方法 B — 时空重叠（手动分析）

筛选生卒年/活动期重叠但无关系记录的人物对，适合处理同代人物。

### 方法 C — 主动思考（agent 内置）

分散在各 agent 的页面阅读过程中，用以下 4 个问题自问：
1. 这个实体在哪些章节出现？跨章节全貌是什么？
2. 有没有两个实体功能相似值得比较？
3. 实体的接受者/影响者是否已被 wiki 表达？
4. 某段记载是否与其他章节矛盾？

将结果写入 `logs/grow/phase9/insight-discovery.md`，按 8 类洞察类型分类：

```markdown
# SCN26 全库洞察发现（Phase 9）

## COLLAB 共事关系
- 候选人：实体A x 实体B — 证据线索，优先级 P1

## CONFLICT 冲突关系
- 候选人：实体C x 实体D — ...

## LINEAGE 传承关系
...

（等共 8 类）
```

#### 9-C-2 洞察文章候选筛选

从 `insight-discovery.md` 筛选适合独立成文的分析性候选：

| 筛选标准 | 说明 |
|---------|------|
| 有足够语料支撑 | 合实体双方在语料中合计出现 ≥ 5 段 |
| 有明确论点可提炼 | 不只为"展示关系"，而是可论证的观点 |
| 不与其他洞察页高度重复 | 合并同类项，避免分裂 |
| 优先 P1 候选 | 有 ≥ 2 条独立证据线索的 |

目标：从候选池中精选 5-10 篇写成。

#### 9-C-3 Workflow 并行洞察页撰写

```javascript
const insightCandidates = getInsightCandidates()  // 从 9-C-2 筛选
const insightResults = await parallel(insightCandidates.slice(0, 10).map(c => () =>
  agent(`撰写洞察文章「${c.title}」（type=insight）。

## 核心要求
- 论点明确：有核心观点
- 证据充分：引用 pn-source.json 中的 PN 段落
- 结论有力：总结分析后给出判断

## 框架
1. 开头段：提出核心论点（1-2 句）
2. 论证段：3-5 个论据，每个需引用原文 PN
3. 对比/拓展段（可选）：与同类现象比较
4. 结论段：总结 + 开放性问题

## 风格
- 分析性文风，非列举性
- 避免 AI 链式表达
- PN 格式用全角 （NNN-PPP）

## 输出
- 通过 add_page.py 写入 docs/wiki/pages/insight-{slug}.md
- type=insight
- frontmatter.description 概括核心论点
- tags 标注对应的洞察类型（COLLAB/CONFLICT/etc.）
`, {label: `INSIGHT:${c.title}`, phase: '洞察页撰写'}))
))
```

#### 9-C-4 验收

- [ ] 洞察页总数 ≥ 5 篇（含 Phase 6-D 已建篇数）
- [ ] 每篇有明确论点（可从 description 读出）
- [ ] 每篇有 ≥ 2 个 PN 引用的原文段落支撑
- [ ] 每篇有结论段
- [ ] type=insight，tags 含对应洞察类型标签

---

### 9-D 技能级元页面建设（Skill-Level Meta Pages）

**目标**：在前三条主线建设过程中，观察、记录、提炼 wiki 在 GROW 全程积累的"知识"和"技能"层面模式，写入 `type=skill` 的元页面。这些页面不是对语料的再加工，而是对 wiki 自身的**建设模式回顾**。

#### 9-D-1 技能页候选类型

| # | 技能主题 | 内容 | 示例 |
|---|---------|------|------|
| 1 | 类型体系说明 | 本 wiki 的类型分类逻辑、各类型边界 | `skill-typology.md` |
| 2 | 命名约定 | slug 命名规则、消歧原则、别名映射表 | `skill-naming.md` |
| 3 | 元数据字典 | 所有 frontmatter 字段的语义、用法、示例值 | `skill-metadata.md` |
| 4 | 查询模板指南 | 各 `::: query` 模式的模板、参数说明 | `skill-query-templates.md` |
| 5 | 质量标杆 | 本 wiki 的质量评分标准、各 quality 档的示例页面 | `skill-quality-standards.md` |
| 6 | 建设过程反思 | GROW 各 Phase 的经验教训、gene 使用频率统计 | `skill-grow-retrospective.md` |
| 7 | 领域词表 | 本 wiki 特有的受控词汇（类型标记、分类标签等）| `skill-vocabulary.md` |

#### 9-D-2 建设方式

技能级页面的素材来自 Phase 1-9 的运行日志、各 gene 的执行记录、EXIT-GATE 的历史问题汇总。不同于 QRY2 和 SCN26，**技能页不需要专门的前置扫描**——信息已在 butler 和 gene 的日志中。

```javascript
const skillCandidates = [
  { title: '类型体系说明', slug: 'skill-typology' },
  { title: '命名约定', slug: 'skill-naming' },
  { title: '元数据字典', slug: 'skill-metadata' },
  { title: '质量标杆', slug: 'skill-quality-standards' },
  { title: '建设回顾', slug: 'skill-grow-retrospective' },
]

const skillResults = await parallel(skillCandidates.map(s => () =>
  agent(`创建技能级元页面「${s.title}」（${s.slug}，type=skill）。

## 定位
这类页面不面向 wiki 读者，而面向 wiki 维护者和未来建站者。记录本 wiki 在 GROW 全程的建设知识。

## 内容要求
- 从 GROW.spec.md、butler 日志、EXIT-GATE 历史中提取信息
- 以实用文档形式编写，结构清晰
- 不对语料本身做分析，只对 wiki 的建设模式做回顾
- type=skill，frontmatter 完整

## 输出
- 通过 add_page.py 写入 docs/wiki/pages/${s.slug}.md
`, {label: `SKILL:${s.title}`, phase: '元页面建设'}))
))
```

#### 9-D-3 验收

- [ ] 技能页 ≥ 3 篇
- [ ] 每篇 type=skill，frontmatter 完整
- [ ] 内容基于 wiki 运行日志，有统计/回顾性质
- [ ] 不对语料做事实性论断

---

### 9-E 终局写入

#### 9-E-1 撰写汇总

写入 `logs/grow/phase9/phase9-summary.md`：

```markdown
# Phase 9 语义聚合与洞察终章总结

## 元数据治理
- 治理前覆盖率（各字段）：...
- 治理后覆盖率（各字段）：...
- FLD9 执行批次：N 字段，累计回填 N 条

## 聚合页建设
- 新建 QRY2 聚合页：N 页
- 聚合页类型清单：...
- QRY3 lint：全部通过 / N 页有 WARNING

## 洞察页建设
- SCN26 发现候选：N 条（8 类分布：...）
- 成文洞察页：N 篇
- 洞察页清单：...

## 技能级元页面
- 新建技能页：N 篇（类型：...）
- 面向未来维护者的 wiki 建设知识库
```

写入 `local/memory/grow_phase9_summary.md`：

```markdown
---
wiki: {{wiki-name}}
phase9_completed: {{YYYY-MM-DD}}
fields_governed: [field1, field2, ...]
query_pages_created: N
insight_articles_created: N
skill_pages_created: N
---

# Phase 9 语义聚合与洞察终章总结

## 执行摘要
## 元数据治理详情
## 聚合页清单
## 洞察页清单
## 技能页清单
## 最终结论与进入永久 maintenance 的声明
```

#### 9-E-2 State 写入

```python
import json
s = json.load(open('local/state/grow_state.json'))
s['grow_phase'] = 'mature'
s['phase9'] = {
    'completed': 'YYYY-MM-DD',
    'fields_governed': ['era', 'nationality', 'affiliation'],
    'query_pages_created': N,
    'insight_pages_created': N,
    'skill_pages_created': N
}
s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)
# 同步更新 butler.json（Phase 7-9 在 mature 状态下运行，保持标识一致）
b = json.load(open('local/config/butler.json'))
b['grow_phase'] = 'mature'
json.dump(b, open('local/config/butler.json', 'w'), ensure_ascii=False, indent=2)
print('Phase 9 状态固化完成')
```

#### 9-E-3 最终 git commit

```bash
git add logs/grow/phase9/
git add local/memory/grow_phase9_summary.md
git add local/state/grow_state.json
# FLD9 可能修改了大量页面的 frontmatter
git add docs/wiki/pages/
git add docs/wiki/pages.json
bash wiki/scripts/skill_commit.sh "phase9: 语义聚合终章（元数据治理 N 字段 + QRY2 N 页 + insight N 篇 + skill N 页）"
```

---

### 9-X 退出条件

- [ ] Phase 9 前置条件全部满足
- [ ] 元数据治理完成：核心过滤字段覆盖率 ≥ 50%，逐字段有治理日志（9-A）
- [ ] 聚合页建设完成：QRY2 创建 ≥ 4 类聚合页，QRY3 lint 全部无 error（9-B）
- [ ] 聚合页渲染结果非空，覆盖面覆盖 wiki 主要类型（9-B）
- [ ] 洞察页建设完成：type=insight 页面 ≥ 5 篇（含 Phase 6-D），每篇有论点+PN 引用（9-C）
- [ ] 技能页建设完成：type=skill 页面 ≥ 3 篇（9-D）
- [ ] `logs/grow/phase9/field-coverage-baseline.md` 存在（9-A）
- [ ] `logs/grow/phase9/phase9-summary.md` 存在且完整（9-E）
- [ ] `local/memory/grow_phase9_summary.md` 存在且完整（9-E）
- [ ] state 中 `grow_phase = mature`，`phase9` 字段已写入（9-E）
- [ ] 已执行最终 git commit（9-E）

---

### 与前面的 Phase 的关系

| 依赖 | Phase 9 的前提 | 说明 |
|------|---------------|------|
| Phase 5 | QRY2 基因首次激活 | Phase 9 继承 Phase 5 的 QRY2 执行范式，但规模更大 |
| Phase 6-D | 首批洞察文章 ≥ 3 篇 | Phase 9-C 在此基础上深挖到 5-10 篇 |
| Phase 7 | SCN29 残差发现完成 | 确保所有实体已建页，聚合才有完整覆盖 |
| Phase 8 | 长页面重组+PN 归零 | 确保每篇洞察引用的 PN 精确无误 |

**Phase 9 与 Phase 5 的 QRY2 区别**：

| 维度 | Phase 5 QRY2 | Phase 9 聚合页 |
|------|-------------|---------------|
| 前提 | 字段覆盖率 ≥ 30% | 字段覆盖率 ≥ 50%（经 9-A 系统治理）|
| 配额 | 每窗 ≤ 2 页 | 无配额，一次性系统建设 4-8 页 |
| 执行 | butler 每轮 1 页 | Workflow 并行一次建完 |
| 范围 | 单一主题 | 覆盖所有主要类型和维度 |
| 后缀检查 | QRY3 lint | QRY3 lint + 渲染非空确认 |

---

### 三条主线的并行关系

```
[9-A] 元数据治理（串行，每批次一个字段）
       │
       ▼
[9-B] 聚合页系统建设 ──── Workflow parallel ──── 4-8 页同时建
[9-C] 洞察页撰写     ──── Workflow parallel ──── 5-10 篇同时写
[9-D] 技能级元页面   ──── Workflow parallel ──── 3-7 篇同时建

三条线完成后：
       │
       ▼
[9-E] 终局写入

9-B 不依赖 9-C，9-C 不依赖 9-B，9-D 不依赖 9-B/9-C。
9-B/C/D 均依赖 9-A（元数据治理为 query 块铺路）。
9-B/C 可先于 9-D 完成，按 Workflow 各自调度。
```

---

## Phase 10 — GROW 终局质检与总结（Final Quality Gate & Retrospective）

> **定位**：Phase 1-9 全部完成后，GROW 流程的**最后一个 Phase**。不再建任何页面、不做任何发现、不写任何新的聚合页或洞察页。Phase 10 只做四件事：
>
> 1. **全库质量清零** — 对所有页面做最终 EXIT-GATE 抽样 + 质量档梳理 + QUO23/24 尾留问题归零
> 2. **主页精选页调整** — 更新旗舰页面列表和主页布局，确保 Phase 9 新建的聚合页/洞察页在主页上有入口
> 3. **EVV6 总结** — 跨类型的 EVV6 元反思汇总，评估 GROW 全程积累的类型模板体系
> 4. **GROW 终局报告** — 撰写 `grow_summary.md`，完整记录 Phase 1-10 全周期
>
> 完成后：wiki 进入**永久 maintenance**，不再有 GROW Phase。

---

### 10-0 前置条件

- [ ] Phase 1-9 全部完成（或经评估跳过的 Phase 已确认跳过）
- [ ] Phase 9 退出条件全部满足
- [ ] `logs/grow/phase9/phase9-summary.md` 存在
- [ ] `docs/wiki/pages.json` 为最新
- [ ] 过去 30 轮内无未提交的变更（git status clean）

---

### 10-A 全库质量快照

**目标**：在最终质检前，先获取 wiki 的完整质量基线快照。

#### 10-A-1 质量分布统计

```bash
python3 wiki/scripts/compute_quality.py --report 2>/dev/null || python3 -c "
import json
from collections import Counter

d = json.load(open('docs/wiki/pages.json'))
pages = d['pages']

# 排除 chapter 和非词条
entries = {k: v for k, v in pages.items()
           if v.get('type') not in ('chapter', 'skill')}

total = len(entries)
quals = Counter()
types = Counter()
for v in entries.values():
    quals[v.get('quality', 'stub')] += 1
    types[v.get('type', '?')] += 1

print('总词条数:', total)
print()
print('质量分布:')
for q in ('premium', 'featured', 'standard', 'basic', 'stub'):
    n = quals.get(q, 0)
    print(f'  {q:10s} {n:4d}  ({n/total*100:5.1f}%)')
print()
print('类型分布:')
for t, n in sorted(types.items(), key=lambda x: -x[1]):
    print(f'  {t:15s} {n:4d}')
"
```

写入 `logs/grow/phase10/quality-baseline.md`。

#### 10-A-2 增量对比

对比 Phase 6、Phase 9、Phase 10 的质量分布变化：

| 质量档 | Phase 6 | Phase 9 | Phase 10 | 变化 |
|--------|---------|---------|----------|------|
| premium | N | N | N | ±N |
| featured | N | N | N | ±N |
| standard | N | N | N | ±N |
| basic | N | N | N | ±N |
| stub | N | N | N | ±N |

#### 10-A-3 元数据覆盖率终局盘点

对 Phase 9-A 治理后的字段做最终覆写率确认：

```python
import json
d = json.load(open('docs/wiki/pages.json'))
entries = {k: v for k, v in d['pages'].items()
           if v.get('type') not in ('chapter', 'skill')}

print('元数据覆盖率终局盘点:')
for field in ['era', 'nationality', 'affiliation', 'field',
              'born', 'died', 'tags', 'aliases', 'description',
              'region', 'dynasty']:
    filled = sum(1 for v in entries.values() if v.get(field))
    rate = filled / len(entries) * 100 if entries else 0
    flag = '✅' if rate >= 50 else '⚠️'
    print(f'  {flag} {field:15s} {filled:4d}/{len(entries)} ({rate:5.1f}%)')
```

---

### 10-B 最终 EXIT-GATE 质检

**目标**：对全库最重要的页面执行一次全面 EXIT-GATE（五门检查），不对全库逐页跑（Phase 6/8 的 QUO23 已完成全库核验），而是抽检关键页面 + 修复尾留问题。

#### 10-B-1 抽检对象

| 优先级 | 对象 | 数量 | 理由 |
|--------|------|------|------|
| P0 | 主页旗舰页面（flagship-pages.md） | 30 页 | 主页门面，质量必须最高 |
| P1 | Phase 9 新建聚合页 + 洞察页 | N 页 | 最新内容，异质风险最高 |
| P2 | Phase 8 RFT9 重组页面 | N 页 | 重组可能引入新问题 |
| P3 | quality=stub 的全部页面 | N 页 | 质量短板，决定是否升级或标记 |
| P4 | 各 type 随机抽样 10% | N 页 | 覆盖广度 |

#### 10-B-2 Workflow 并行 EXIT-GATE

```javascript
const targets = getExitGateTargets()  // 上述 P0-P4 列表
const exitResults = await parallel(targets.map(t => () =>
  agent(`对页面「${t.slug}」执行 EXIT-GATE 最终五门检查。

## [最终版] EXIT-GATE 五门检查

### G1 — 内容完整性
- frontmatter 所有必填字段非空
- 关键节是否存在（按 {t.type}-schema.md 模板）
- 字节数是否低于同类均值 50%（异常缩水）

### G2 — 格式与质量（E1-E9）
| E# | 检查项 | 适用对象 |
|----|--------|---------|
| E1 | frontmatter 结构完整 | 全部 |
| E2 | quality 不低于最低目标 | 全部 |
| E3 | 必填字段非空：title/description/tags | 全部 |
| E4 | 标题无 wikilink（## [[...]]） | 全部 |
| E5 | PN 引注格式正确（全角括号+三位数）| 全部 |
| E6 | 行文规范：无 AI 链式表达、段落合理 | 全部 |
| E7 | 所有 blockquote 引文有 PN 引注 | 含 blockquote 的页面 |
| E8 | 仅追加约束：旧 H2 节标题在新版中均有对应位置 | RCH2 深化过的页面 |
| E9 | QRY2 后置：无悬挂 wikilink，query 覆盖率 ≥ 80% | type=list 聚合页 |

### G3 — 写作质量
- 关键断言有 PN 引用
- 无重复叙事段落
- 无主观评价词汇
- 无 AI 链式破折号表达

### G4 — 记录完整性
- pages.json 中记录了正确的 type/quality/label
- 页面文件存在于正确的 bucket 目录

### G5 — 系统集成
- 主页有此页面的链接（仅 P0+insight 页检查）
- 相关聚合页可查询到本条目（仅 P0 检查）

## 输出格式
每页输出一条记录到 logs/grow/phase10/final-exit-gate.md：

| {t.slug} | G1 | G2 | G3 | G4 | G5 | 结论 | 问题描述 |
|----------|----|----|----|----|----|------|---------|
`, {label: `EXIT-GATE:${t.slug}`, phase: 'EXIT-GATE 终审'}))
))
```

#### 10-B-3 尾留修复

汇总 `final-exit-gate.md` 中 FAIL 条目：

| 严重度 | 定义 | 处理方式 |
|--------|------|---------|
| CRITICAL | G1/G2 FAIL 且影响面大 | 立即人工修复 |
| WARNING | G3/G4 WARN 但页面可用 | 批量修复 |
| INFO | G5 链接缺失 | 记录到主页调整候选（10-C） |

FAIL 页面由 LLM 逐页修复后，重新运行对应 EXIT-GATE 确认。

---

### 10-C 主页精选页面更新

**目标**：Review Phase 6 的 30 页旗舰列表，结合 Phase 7/8/9 的新增页面，调整精选页集，更新主页布局。

#### 10-C-1 旗舰页面评估

读取 `logs/grow/phase6/flagship-pages.md`（或 `logs/grow/phase6/flagship-qa.md`）的 30 页列表，逐一评估：

- 此页是否仍值得在主页展示？（是否已被更好的页面替代？）
- Phase 8 RFT9 是否改变了此页结构？
- Phase 9 新建的聚合页/洞察页是否应取代某些旗舰页？

根据评估结果，形成新的精选页列表（可少于/多于 30 页，通常 20-40 页）：

```markdown
# Phase 10 精选页面列表

| slug | type | quality | SCN14 分 | 来源 | 主页展示 |
|------|------|---------|---------|------|---------|
| person-xxx | person | featured | 92 | Phase 6 旗舰 | ✅ 保留 |
| query-xxx | list | standard | — | Phase 9 聚合页 | ✅ 新增 |
| insight-yyy | insight | standard | — | Phase 9 洞察 | ✅ 新增 |
| skill-zzz | skill | standard | — | Phase 9 技能页 | ❌ 不展示（面向维护者）|
```

#### 10-C-2 主页布局调整

更新 `docs/wiki/home.md`（或 `docs/wiki/index.md`）：

```markdown
# {{Wiki Name}} — 知识库

## 关于本 Wiki
{{简介}}

## 精选词条
（列出 10-20 个最精选的旗舰页链接，配简短 description）

## 按类型浏览
::: query type=person GROUP_BY quality ...
::: query type=event ...

## 聚合视图
- 聚合页链接列表
- 洞察文章链接列表

## 建设情况
- 总词条数：N
- 最后更新：YYYY-MM-DD
```

> 主页可以包含 `::: query` 块实现自动更新，也可用静态链接指向最重要的页面。

#### 10-C-3 验收

- [ ] 精选页面列表已更新（无需与 Phase 6 完全一致）
- [ ] 主页包含精选词条入口
- [ ] 主页包含按类型浏览入口（query 块或静态链接）
- [ ] 主页包含聚合页/洞察页的导航入口
- [ ] 主页美观可用，无断链

---

### 10-D 质量尾留清零

**目标**：对全库所有 open 的质量问题做最终清零。

#### 10-D-1 收集所有 open issues

扫描以下文件（如存在），提取所有未关闭的问题：

```bash
for f in \
  logs/grow/phase6/quo23-issues.md \
  logs/grow/phase6/quo23-fix-summary.md \
  logs/grow/phase6/chk6-issues.md \
  logs/grow/phase8/quo23-issues.md \
  logs/grow/phase8/quo24-issues.md \
  logs/grow/phase8/rft9-failures.md \
  logs/grow/phase10/final-exit-gate.md \
  logs/butler/housekeeping-issues.md; do
  if [ -f "$f" ]; then
    echo "=== $(basename $f) ==="
    grep -c "FAIL\|未处理\|open\|pending" "$f" 2>/dev/null || echo "0"
  fi
done
```

若仍有 open issues，记录到 `logs/grow/phase10/pending-issues.md` 并逐条确认处置。

#### 10-D-2 最终 QUO23/QUO24 抽检

对 Phase 8 标记为 FAIL 回滚的页面、以及 Phase 10 EXIT-GATE G3 有 WARNING 的页面，重新运行 QUO23 和 QUO24 确认 PN 归零：

```javascript
const problemPages = getProblemPages()
await parallel(problemPages.map(p => () =>
  agent(`对页面「${p.slug}」执行 QUO23 + QUO24 双轨核验。

## QUO23：行内 PN 断言核验
- 提取所有行内 PN（排除 blockquote）
- 关键词覆盖率计算，分类 ok/wrong_pn/no_citation_needed/not_in_corpus
- 修复 wrong_pn / no_citation_needed

## QUO24：引文 PN 准确度核验
- 扫描所有含 PN 的 blockquote
- PN 存在性检查 + 字符相似度 ≥ 85%
- 修复 pn_not_found / text_mismatch

输出问题列表到 logs/grow/phase10/final-quo-{p.slug}.md
`, {label: `FINAL-QUO:${p.slug}`, phase: '最终 PN 核验'}))
))
```

#### 10-D-3 质量档升级建议（可选）

对 quality=stub 但已有足够内容的页面，建议升级为 basic；对 quality=basic 但不低于 standard 标准的页面，标记为候选升级。

输出到 `logs/grow/phase10/quality-upgrade-suggestions.md`，不自动执行（留到 maintenance 阶段）。

---

### 10-E EVV6 全库元反思总结

**目标**：对 GROW 全程积累的类型模板体系做一次跨类型元反思总结——不是每个类型单独跑 EVV6（Phase 2.1-Z-0 已做过），而是汇总分析全部类型的模板演变轨迹。

#### 10-E-1 收集各类型的模板状态

从各类型的历史 EVV5/EVV6 日志中提取状态：

```bash
# 列出所有类型模板
ls local/template/*-schema.md 2>/dev/null | sed 's/.*\///; s/-schema.*//'
```

对每个类型，检查以下信息（写入 `logs/grow/phase10/type-template-summary.md`）：

```python
import json, pathlib

# 读取 pages.json 获取各 type 的质量分布
pages = json.load(open('docs/wiki/pages.json'))['pages']
types = {}
for slug, info in pages.items():
    t = info.get('type', '?')
    if t in ('chapter', 'skill'):
        continue
    if t not in types:
        types[t] = {'total': 0, 'quality': {'premium': 0, 'featured': 0, 'standard': 0, 'basic': 0, 'stub': 0}}
    types[t]['total'] += 1
    types[t]['quality'][info.get('quality', 'stub')] += 1

# 检查模板文件是否存在
template_dir = pathlib.Path('local/template')
print('| type | 词条数 | quality 分布 | 模板文件 | 模板状态 | EVV6 记录 |')
print('|------|--------|-------------|---------|---------|----------|')
for t, data in sorted(types.items(), key=lambda x: -x[1]['total']):
    q = data['quality']
    q_str = f"stub {q['stub']}/basic {q['basic']}/std {q['standard']}/feat {q['featured']}/prem {q['premium']}"
    has_template = '✅' if (template_dir / f'{t}-schema.md').exists() else '❌'
    print(f'| {t:12s} | {data["total"]:5d} | {q_str} | {has_template} | TBD | TBD |')
```

#### 10-E-2 模板全面性分析

评估现有模板体系是否覆盖了 wiki 中所有实际存在的类型：

- 缺少模板的类型（有词条但无 `{type}-schema.md`）→ 如果词条数 ≥ 5，模板缺失是一个风险
- 模板有但词条为 0 的类型 → 可能是废弃类型，考虑从 `pages.json` 中清理或保留定义
- 模板质量评估：是否有清晰的质量评分标准、写作约束、必填/可选节标注

每个类型的模板状态写入后，汇总为一个**模板体系健康矩阵**：

```markdown
# Template System Health Matrix

| type | pages | template | EVV5 done | EVV6 status | notes |
|------|-------|----------|-----------|-------------|-------|
| person | 120 | ✅ | ✅ 3 rounds | ✅ converged | solid |
| event | 45 | ✅ | ✅ 2 rounds | ✅ converged | solid |
| concept | 67 | ✅ | ✅ 3 rounds | ⚠️ partial | missing era field guideline |
| ... | ... | ... | ... | ... | ... |
```

#### 10-E-3 EVV6 总结陈述

基于以上分析，撰写 `local/memory/evv6_summary.md`：

```markdown
# EVV6 全库元反思总结

## 模板体系总览

- 总类型数：N
- 有模板的类型：N
- EVV6 收敛类型：N
- EVV6 部分收敛：N
- 无模板但有词条的类型：N

## 收敛评估

| 类型 | EVV6 状态 | 最终模板变更次数 | 模板可用性 |
|------|-----------|----------------|-----------|
| person | ✅ 收敛 | 3 | 可直接用于 butler |
| event | ✅ 收敛 | 2 | 可直接用于 butler |

## 遗留问题

- 需改进的模板：...
- 缺失模板的类型：...（词条数 N）

## 整体评估

GROW 全程积累的模板体系总体 {收敛/基本可用/仍需要关注}。
```

---

### 10-F GROW 终局报告（grow_summary）

**目标**：撰写 GROW 全周期完整总结报告——GROW 流程输出的最终文档，记录 Phase 1-10 每阶段的执行情况和核心发现。

#### 10-F-1 逐阶段回顾

从各 Phase 的 summary 文件中提取关键数据：

```python
# 读取各 phase 的 summary 文件
import json, pathlib

reports = {}

# Phase 2 总结（广度扩张）
if (pathlib.Path('local/memory/grow_phase2_summary.md').exists()):
    reports['phase2'] = '存在'
# Phase 3 总结（深度扩张）
if (pathlib.Path('local/memory/grow_phase3_summary.md').exists()):
    reports['phase3'] = '存在'
# Phase 4 总结
if (pathlib.Path('local/memory/grow_phase4_summary.md').exists()):
    reports['phase4'] = '存在'
# Phase 5 总结
if (pathlib.Path('local/memory/grow_phase5_summary.md').exists()):
    reports['phase5'] = '存在'
# Phase 6 总结
if (pathlib.Path('local/memory/grow_phase6_summary.md').exists()):
    reports['phase6'] = '存在'
# Phase 7 总结（如有）
if (pathlib.Path('local/memory/grow_phase7_summary.md').exists()):
    reports['phase7'] = '存在'
# Phase 8 总结
if (pathlib.Path('local/memory/grow_phase8_summary.md').exists()):
    reports['phase8'] = '存在'
# Phase 9 总结
if (pathlib.Path('local/memory/grow_phase9_summary.md').exists()):
    reports['phase9'] = '存在'

print(f'已找到 {len(reports)} 个 Phase 总结文件：')
for k in sorted(reports.keys()):
    print(f'  - Phase {k}')
```

#### 10-F-2 关键指标聚合

统计 GROW 全程的累计数据：

| 指标 | Phase 0 | 当前 | 变化 |
|------|---------|------|------|
| 词条总数 | N | N | +N |
| 类型数 | N | N | +N |
| stub 比率 | N% | N% | ±N% |
| featured+ 比率 | N% | N% | ±N% |
| wikilink 总数 | N | N | +N |
| 模板文件数 | N | N | +N |
| 使用过的 gene 数 | — | N | — |
| butler 运行总轮数 | — | N | — |

#### 10-F-3 GROW 全程 RFC 汇总

**目标**：列出 Phase 1-10 期间提交到 memex 的全部 RFC，作为 GROW 流程"向上反馈"的完整记录。RFC 是 wiki 在建设过程中发现 memex 框架本身需要演进的产物，是 grow_summary 必备节。

逐项收集：

```bash
# 1. 列出本 wiki 所有 RFC 文件（按编号排序）
WIKI=$(basename "$(pwd)")
ls ref/rfc/rfc-${WIKI}-*.md 2>/dev/null | sort

# 2. 提取每个 RFC 的关键字段（编号 / Status / Issue / 标题）
for f in ref/rfc/rfc-${WIKI}-*.md; do
  [ -f "$f" ] || continue
  echo "=== $f ==="
  head -10 "$f" | grep -E "^# RFC-|^- \*\*Status\*\*|^- \*\*Issue\*\*"
done

# 3. 关联 GROW 阶段：用 git log 看每个 RFC 文件的首次 commit 日期，
#    与 phase{N}_start_date / phase{N}_end_date 对照判断属于哪个 Phase
for f in ref/rfc/rfc-${WIKI}-*.md; do
  [ -f "$f" ] || continue
  d=$(git log --reverse --format=%ai -- "$f" 2>/dev/null | head -1 | awk '{print $1}')
  printf "%-50s %s\n" "$(basename "$f")" "$d"
done
```

按 Phase 归类，填入 10-F-4 模板的 "RFC 清单（GROW 全程）" 节。重点标注：
- **触发 Phase**（按提交日期落到哪个 Phase 区间）
- **状态**（implemented / proposed / rejected / deferred）
- **目标 memex 文件**（看 RFC frontmatter 的 Target 字段）
- **一句话动机**（从 Problem 节首句提取）

> **目的**：让维护者一眼看到 GROW 流程为 memex 框架贡献了哪些演进，
> 哪些已落地、哪些仍 proposed。也是评估"该 wiki 是否在演进过程中遇到
> 普遍性问题"的依据——若同一 RFC 主题被多 wiki 提出，应推动 memex 优先处理。

#### 10-F-4 撰写终局报告

写入 `local/memory/grow_summary.md`：

```markdown
# GROW 终局报告 — {{Wiki Name}}

> 本文档是 GROW 流程的最终产出，记录 Phase 1-10 全周期执行情况。
> 完成此报告后，wiki 进入永久 maintenance 模式。

---

## 基本信息

| 字段 | 内容 |
|------|------|
| Wiki 名称 | {{Wiki Name}} |
| GROW 启动日期 | {{YYYY-MM-DD}} |
| GROW 完成日期 | {{YYYY-MM-DD}} |
| 历时 | {{N}} 天 / {{N}} 轮 |
| MEMEX_ROOT | {{path}} |

---

## Phase 执行摘要

| Phase | 名称 | 状态 | 主要产出 | 用时 |
|-------|------|------|---------|------|
| 0 | 基线摸底 | ✅ | grow_baseline.md | N 轮 |
| 1 | 种子层 | ✅ | N 个类型 Pilot | N 轮 |
| 2 | 广度扩张 | ✅ | N 词条扩展 | N 轮 |
| 3 | 深度扩张 | ✅ | N 词条深度 | N 轮 |
| 4 | 全库体检 | ✅ | N 个问题修复 | N 轮 |
| 5 | 深化与洞察 | ✅ | N 页精选 + N 洞察 | N 轮 |
| 6 | 洞察落地 | ✅ | 30 旗舰 + N insight | N 轮 |
| 7 | 残差发现 | ✅/跳过 | N 实体补建 | N 轮 |
| 8 | 质量重组 | ✅ | N 页 RFT9 + PN 归零 | N 轮 |
| 9 | 语义聚合 | ✅ | N 聚合页 + N 洞察 | N 轮 |
| 10 | 终局质检 | ✅ | 本报告 | N 轮 |

---

## 关键指标

### 页面指标
- 词条总数：{{N}}
- 类型分布：{{type1: N, type2: N, ...}}
- 质量分布：
  - premium: N（N%）
  - featured: N（N%）
  - standard: N（N%）
  - basic: N（N%）
  - stub: N（N%）
- featured+ 比率：N%（搜索热度前 5%，无硬性目标）
- stub 比率：N%（目标：<5%）

### 模板体系
- 类型模板数：N
- EVV6 收敛类型：N
- 有词条无模板类型：N

### 语义网络
- wikilink 总数：N
- 聚合页数（type=list）：N
- 洞察页数（type=insight）：N
- 技能页数（type=skill）：N

### PN 质量
- QUO23 最终 wrong_pn 归零：✅
- QUO23 最终 no_citation_needed 归零：✅
- QUO24 最终 pn_not_found 归零：✅
- QUO24 最终 text_mismatch 归零：✅

---

## RFC 清单（GROW 全程）

> Phase 1-10 期间从本 wiki 提交到 memex 的所有 RFC（含未关闭项）。
> 按编号升序。Phase 字段标注首次 commit 时所属的 GROW 阶段。

| 编号 | slug | Status | 触发 Phase | 目标文件 | 一句话动机 |
|------|------|--------|-----------|---------|-----------|
| {{RFC-wiki-NNNN}} | {{slug}} | implemented / partial-implemented / proposed / rejected / deferred | {{Phase N}} | {{file}} | {{Problem 节首句}} |

**统计**：

| 状态 | 数量 |
|------|------|
| implemented | {{N}} |
| partial-implemented | {{N}} |
| proposed（待处理）| {{N}} |
| deferred | {{N}} |
| rejected | {{N}} |
| **合计** | **{{N}}** |

**触发 Phase 分布**：

| Phase | RFC 数 | 主要主题 |
|-------|--------|---------|
| 1-2 | {{N}} | {{类型模板 / 字段约定 / ...}} |
| 3-4 | {{N}} | {{lint / 质检规则 / ...}} |
| 5-6 | {{N}} | {{insight / 旗舰页 / ...}} |
| 7-9 | {{N}} | {{聚合页 / 残差发现 / ...}} |
| 10 | {{N}} | {{终局质检 / ...}} |

**重要 RFC 高亮**（implemented 且影响多 wiki / 改架构的）：

- {{RFC-N}}：{{一句话价值描述}}

---

## 经验与反思

### 最成功的实践
1. {经验1}
2. {经验2}

### 主要教训
1. {教训1}
2. {教训2}

### 建议留给维护者的注意事项
1. {建议1}
2. {建议2}

---

## 最终结论

**{{Wiki Name}}** 从 {{Phase 0 启动日期}} 开始 GROW 流程，
经过 {{N}} 个 Phase、{{N}} 轮 butler 迭代，于 {{YYYY-MM-DD}} 完成全部建设目标。

Wiki 当前处于成熟状态，具备：
- 完整的类型模板体系
- 高质量的词条内容池
- 可动态更新的语义聚合视图
- 跨实体的关联洞察
- 覆盖全库的 PN 精确核验

即日起转入永久 maintenance 模式。

> *GROW 流程到此结束。感谢所有参与建设的过程。*
```

---

### 10-G 永久 Maintenance 移交

#### 10-G-1 State 固化

```python
import json
s = json.load(open('local/state/grow_state.json'))
s['grow_phase'] = 'mature'
s['grow_completed'] = True
s['phase10'] = {
    'completed': 'YYYY-MM-DD',
    'last_round': N,
    'total_rounds': N,
    'exit_gate_pass_rate': 'N/N',
    'final_quality_premium_featured': 'N%',
    'final_quality_stub': 'N%'
}
s['phase10_grow_summary'] = {
    'phases_completed': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'phases_skipped': [],
    'total_pages': N,
    'total_types': N,
    'grow_start_date': 'YYYY-MM-DD',
    'grow_end_date': 'YYYY-MM-DD',
    # RFC 全程统计（来自 10-F-3 汇总）
    'rfc_total': N,
    'rfc_implemented': N,
    'rfc_proposed_open': N,
    'rfc_deferred': N,
    'rfc_rejected': N,
}
s['last_updated_round'] = s['counters']['current_round']
json.dump(s, open('local/state/grow_state.json', 'w'), ensure_ascii=False, indent=2)

# butler 模式切换
b = json.load(open('local/config/butler.json'))
b['grow_phase'] = 'mature'
b['mode'] = 'maintenance'
b['grow_completed'] = True
json.dump(b, open('local/config/butler.json', 'w'), ensure_ascii=False, indent=2)

print('=' * 50)
print(f'  GROW 流程已全部完成')
print(f'  wiki 已进入永久 maintenance 模式')
print(f'  总轮次: N')
print(f'  完成日期: YYYY-MM-DD')
print('=' * 50)
```

#### 10-G-2 最终 git commit

```bash
git add logs/grow/phase10/
git add local/memory/grow_summary.md
git add local/memory/evv6_summary.md
git add local/state/grow_state.json
git add local/config/butler.json
# 主页调整
git add docs/wiki/home.md
git add docs/wiki/pages.json
# 修改过的页面
git add docs/wiki/pages/
bash wiki/scripts/skill_commit.sh "phase10: GROW 终局完成（wiki 转入永久 maintenance）"
echo "GROW 流程已全部完成。不建议再执行 GROW 相关变动。"
```

#### 10-G-3 Maintenance 模式下 butler 的职责变更

进入 permanent maintenance 后，butler 的运行模式应调整为：

| 原 GROW 职责 | Maintenance 职责 |
|-------------|----------------|
| 建新词条（NEW1） | ❌ 停止（除非有紧急遗漏）|
| 类型扩张（SCN27） | ❌ 停止 |
| 聚合页建设（QRY2） | ❌ 停止，已有的 query 块自动更新 |
| 全库扫描（SCN28/SCN29） | ❌ 停止 |
| RFT 重组 | ❌ 停止 |
| EVV 类型反思 | ❌ 停止 |
| — | — |
| 链接巡检（BLK3/BLK4） | ✅ 保留（周期性 wikify）|
| 格式巡检（CHK6/LNT14） | ✅ 保留（按需执行）|
| PN 核验（QUO6/QUO7） | ✅ 保留（增量修复）|
| 质量抽检 | ✅ 保留（每 N 轮一次）|
| ADM4 提交 | ✅ 保留（继续定期 commit）|
| 小幅度 fix | ✅ 保留（单页问题）|

---

### 10-X 退出条件

- [ ] Phase 10 前置条件全部满足（10-0）
- [ ] 全库质量快照已生成（`quality-baseline.md` 存在，10-A）
- [ ] 元数据覆盖率终局已盘点（10-A-3）
- [ ] EXIT-GATE 抽检覆盖 P0-P4 所有页面（final-exit-gate.md 存在，10-B）
- [ ] EXIT-GATE FAIL 条目已修复或确认跳过（10-B-3）
- [ ] 主页精选页面已更新（10-C）
- [ ] 主页布局已调整，包含各类型入口（10-C）
- [ ] 所有 open issues 已处置（10-D-1）
- [ ] QUO23/24 最终核验已执行，问题归零（10-D-2）
- [ ] EVV6 全库元反思总结已撰写（`evv6_summary.md` 存在，10-E）
- [ ] GROW 终局报告已撰写（`grow_summary.md` 存在，10-F）
- [ ] state 中 `grow_phase = mature`，`grow_completed = True`（10-G）
- [ ] butler 模式已切换为 maintenance（10-G）
- [ ] 已执行最终 git commit（10-G）
- [ ] 本 wiki 的 GROW 流程声明结束（10-G）

---

> **至此 GROW 流程全部完成。** Phase 1-10 的每一步都在本文档中有详细规范。执行各 Phase 时，找到对应节按步骤操作即可。
>
> 各 Phase 的独立产出位于：
> - Phase 总结报告：`local/memory/grow_phase*.md`
> - 各 Phase 日志：`logs/grow/phase*/`
> - 基因表达日志：`logs/gene-express/`
> - 最终总结：`local/memory/grow_summary.md`
