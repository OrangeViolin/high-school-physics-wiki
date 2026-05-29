---
id: SCN29-pn-reflect-discover
group: SCN
wu: 50
scope: general
applicable: true
born: 2026-05-22
tags: [discover, scan, pn, reflect, entity, semantic]
promoted_from: tongjian LOCAL-pn-reflect
sources: [tongjian]
---

# SCN29 pn-reflect-discover — PN 颗粒度反思发现

**定义**：以段落（PN）为最小处理单元，逐段阅读原始语料，用语义理解和历史常识判断哪些实体值得建链或建页，输出标准反思日志。是机械匹配（SCN28-wanted-discover）的语义补充——覆盖单字名、官职名、别名消歧、跨段指代等机械匹配的系统性盲区。

由 tongjian wiki 的 13,467 段 PN 实战经验（288,228 行输出，8,007 待建实体，977 mislink）提炼升格为 memex 通用 gene（RFC-tongjian-0005）。

---

## 与相关基因的关系

| | SCN28-wanted-discover | SCN29-pn-reflect-discover |
|---|---|---|
| 方法 | 字符串匹配（pages.json + 红链统计） | 语义阅读（逐 PN 常识判断，保留原文标注） |
| 发现范围 | 已注册实体的 broken link | 未标注实体（应建词条）+ 已标注实体（mislink 检查）|
| 单字名（秦/齐/赵）| ❌ len<2 过滤 | ✅ 自然发现 |
| 别名/简称消歧 | ❌ 匹配到错误页面 | ✅ 上下文消歧 |
| 官职名 | ❌ 不在注册表 | ✅ 视为独立实体 |
| 事件/战役 | ❌ 无对应页面 | ✅ 常识判断值得建链 |
| 成本 | 低（40 WU/轮） | 高（50 WU/PN） |

**推荐组合**：SCN28 每 11 轮自动执行（高频、低成本）；SCN29 在首次全量扫描或定期覆盖扫描时执行（低频、高召回）。

---

## 适用场景

- **新建 wiki 首次全量扫描**：chapter 页面建立后，在批量 wikify 之前执行，建立初始实体候选池
- **定期覆盖扫描**：每 N 卷（或每 N 轮）对尚未 SCN29 处理的 chapter 页面补充扫描
- **深度发现**：SCN28 连续多轮候选 < 5 条时，切换 SCN29 挖掘语义层实体

---

## 工作规范（核心约束）

| 规则 | 内容 |
|------|------|
| **颗粒度** | 严格按 PN（段落编号）逐个处理，禁止跨 PN 合并 |
| **输入** | 保留 wikilink 标注的原文（`[[foo]]` 原样保留） |
| **方法** | 用历史常识/领域知识判断哪些实体值得建链，不依赖 pages.json |
| **禁止** | 不读 pages.json，不预处理去除 wikilink，不批量/合并 PN，不预判"肯定没页面"而跳过 |
| **节奏** | 每 PN 处理后至少停顿 5 秒（防止疲劳遗漏，实测效果显著） |
| **发现范围** | 人物/官职/事件/战役/地点/概念/国家/典籍/太岁纪年术语 |

---

## 执行步骤

### Phase 1 — 读取目标 PN

选取本轮处理的 chapter 页面，直接读取原文（**保留 wikilink 标注**，不做任何预处理）：
```python
import os, sys
sys.path.insert(0, os.path.join(os.environ['MEMEX_ROOT'], 'wiki/scripts'))
from page_utils import get_pages, find_page_file
page_path = find_page_file('<chapter-slug>', get_pages())
text = page_path.read_text()
print(text[:500])  # 预览确认
```

### Phase 2 — 逐 PN 语义反思

对每个 PN 逐段执行：
1. 阅读原文（含 `[[wikilink]]` 标注），不参考 pages.json
2. 对**未标注**的词：识别是否值得建链/建页
3. 对**已标注**的 `[[X]]`：判断链接指向是否正确（mislink 检查）
4. 对未标注候选实体，逐一判断：
   - 是否单字名（需消歧，仍可建链）
   - 是否官职名（视为独立实体，非人物）
   - 是否事件/战役（需常识判断重要性）
   - 是否别名（需上下文确认指向）
5. 停顿 5 秒，再处理下一 PN

### Phase 3 — 写入反思日志

每个 PN 输出标准格式记录：

```markdown
## NNN-PPP 反思 — YYYY-MM-DD

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


### 原文
（保留 wikilink 标注的原文，[[foo]] 原样记录）

### 应链未链
- 实体名（备注，如消歧信息）

### 缺页面建议
- 实体名（类型，理由）

### 备注
上下文说明、消歧判断依据
```

日志写入 `logs/gene-express/YYYY-MM-DD-R<N>-SCN29-<chapter-slug>.md`（每轮一个文件，路径由 `get_logs()` 获取）。

### Phase 4 — Batch 汇总（可选）

每卷或每 N 个 PN 处理完后，可选输出汇总表：

```markdown
### 缺页面建议汇总

| 实体 | 类型 | 理由 | 出现PN |
|------|------|------|--------|

### 关键事件时序表

| 时间 | 事件 | PN |
|------|------|----|

### Mislink 记录

| PN | 原文 | 当前链接 | 应为 | 严重度 |
|----|------|---------|------|--------|
```

### Phase 5 — 候选入队

将 Phase 3 发现的「缺页面建议」经 SCN6 质量门过滤后写入 queue.md：

```markdown
- [ ] P1 create | 实体名 | type | SCN29 PN反思，出现N次
- [ ] P2 stub   | 实体名 | type | SCN29 PN反思，首现 NNN-PPP
```

---

## 已知陷阱清单（必读）

执行 SCN29 前必须熟悉以下陷阱，均来自 tongjian 完整试错过程：

| # | 陷阱 | 表现 | 纠正 |
|---|------|------|------|
| 1 | **擅自批处理** | 观察到缺链量减少后，改为批量扫描 | 严格禁止，必须逐 PN |
| 2 | **速度过快** | 走马观花遗漏肉眼可见实体 | 每 PN 停顿 5 秒 |
| 3 | **单字名遗漏** | 秦/齐/赵等不建链 | 单字也可以建链，需消歧 |
| 4 | **官职归为人物** | 「雍门司马」→ 人物 | 实体名是官衔即为官职类型 |
| 5 | **事件只从建议中找** | 忽略 Batch 汇总表和时序表 | 多源交叉验证 |
| 6 | **`[^#]*` 贪婪匹配** | 正则吞噬整个表格 | 用 `[^\n]*` 替代 |
| 7 | **Format A/B 共存** | 表格格式有变体，只支持一种 | 同时支持两种格式 |

---

## 后置检查

- [ ] 处理的 PN 数量与目标一致
- [ ] 反思日志格式合规，每 PN 一条记录
- [ ] 「缺页面建议」已经 SCN6 质量门过滤
- [ ] queue.md 有新增条目，无重复，已有页面未重复入队
- [ ] Mislink 记录已单独整理（如有）

---

## 相关

- [SCN28-wanted-discover](SCN28-wanted-discover.md) — 字符串匹配发现（SCN29 的互补方法）
- [SCN6-source-quality-gate](SCN6-source-quality-gate.md) — 候选质量门
- [SCN1-discover](SCN1-discover.md) — 抽象发现流程（SCN29 可作为其实现之一）
- RFC-tongjian-0005 — 升格来源 RFC