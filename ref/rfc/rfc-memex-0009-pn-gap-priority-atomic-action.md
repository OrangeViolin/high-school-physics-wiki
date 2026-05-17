# RFC-memex-0009: 新增 MEA3-pn-gap-priority 原子动作

- **Source wiki**: memex
- **Target**: `skills/atomic/MEA3-pn-gap-priority.md`（新建）
- **Status**: implemented
- **Date**: 2026-05-17
- **Issue**: https://github.com/baojie/memex/issues/44

## Problem

MEA2 生成的 `pn_uncovered.csv` 列出了全书所有未被任何 wiki 页面引用的段落，但它只回答"哪些 PN 没有被覆盖"，不回答"这些缺口应该由哪个页面来填补"。实际操作时，butler 面对数千个未引用段落无从下手：

1. **缺乏定向指引**：butler 只能随机或按章节顺序选目标页面，大量 enrich 任务落在已充实的页面，真正有缺口的页面反而没被覆盖。
2. **新建与补充混淆**：部分未引用段落应补充到已有页面（`add_to_existing`），另一部分对应的实体根本还没有页面（`consider_new_page`）。两类缺口需要不同的处理流程，MEA2 不做区分。
3. **跨 wiki 可复用**：三体 wiki 已独立实现了 `analyze_gaps.py` 解决上述问题，且逻辑通用（关键词指纹匹配），但未被提炼为 memex 通用原子动作，其他 wiki 无法直接复用。

触发场景：三体 wiki butler 在 Phase 5 建设阶段，MEA2 显示全书仅 28.5% 的段落被引用，但 butler 无法判断 7,933 个未引用段落的处理优先级，导致 enrich 效率低下。

## Root cause

MEA 系列缺少"PN 缺口优先级分析"这一链路中间环节：

```
MEA2（有/无覆盖）→ [缺失] → butler enrich 队列
```

MEA2 与最终 enrich 动作之间缺乏桥梁，导致 butler 每轮 enrich 选题时需要人工介入或盲目选择。

## Proposed change

在 `skills/atomic/` 下新建 `MEA3-pn-gap-priority.md` 原子动作，封装从 `pn_uncovered.csv` 到 `pn_gap_priority.csv` 的智能缺口分配流程。

### 原子动作定义

```yaml
---
> **命名备注**：本 RFC 写作时使用旧术语「原子动作」，2026-05-17 起统一更名为「基因」，见 RFC-memex-0013。
id: MEA3-pn-gap-priority
group: MEA
wu: 20
sources: [three-body]
scope: general
applicable: true
origin: three-body wiki/scripts/analyze_gaps.py
---
```

### 核心算法

对每个未引用段落，用 TF-IDF 风格的关键词重叠得分匹配最佳已有页面：

```python
score = Σ(text_freq[w] × page_freq[w]) / Σ text_freq
```

页面指纹来源：`label + description + tags + aliases`（不读取页面正文，避免 I/O 瓶颈）。

得分分层：

| score | suggestion |
|-------|-----------|
| > 0.10 | `add_to_existing`（高置信，直接入 butler 队列）|
| 0.05–0.10 | `add_to_existing`（中置信，建议人工确认）|
| < 0.05 | `consider_new_page`（低置信，转 SCN1-discover 流程）|

### 输入/输出

- **输入**：`wiki/public/data/pn_uncovered.csv`（由 MEA2 生成）
- **输出**：`wiki/public/data/pn_gap_priority.csv`

CSV 列：`pn, book, chapter_page, text_preview, best_page, match_score, suggestion`

### MEA 系列关系

```
MEA1  →  全库质量快照（宏观）
MEA2  →  PN 覆盖映射（哪些 PN 被引用）
MEA3  →  PN 缺口分配（未引用 PN 归属哪个页面）← 本 RFC
```

MEA3 以 MEA2 为前置，两者合并构成完整的"PN 覆盖诊断 + 缺口指派"流水线。

## Implementation

**Review**: faithful
**Date**: 2026-05-17
**Commits**:
- baojie/memex@9713a9a0804dd732299cbaad13ab555a579ee378: implement RFC-memex-0009

---

## Alternatives considered

**方案 A：直接在 MEA2 中内嵌缺口分析**  
合并后单次运行更方便，但 MEA2 的 wu=8（轻量），缺口分析 wu=20（偏重），合并后每次 MEA2 运行都带来额外开销。分开更符合"单职责"原则，且允许只在需要时运行 MEA3。

**方案 B：用向量嵌入替代关键词匹配**  
精度更高，但需要外部模型依赖，不符合 memex "零依赖"原则。关键词匹配在实践中（三体 wiki）已验证足够精确，高置信缺口匹配准确率 >80%。

**方案 C：基于 LLM 判断归属**  
每次 MEA3 需要数千次 LLM 调用，成本不可控。关键词匹配是纯本地计算，可在毫秒内处理全书数千个缺口。
