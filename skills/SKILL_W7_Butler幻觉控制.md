---
name: skill-butler-7
description: Butler 幻觉控制框架——分层检测 AI 生成内容的虚假性；当前实现：H1 出处核验（PN/blockquote）；H2–H5 待扩展
---

# SKILL W7: 幻觉控制

> Butler 是编辑，不是创作者。本 skill 负责检测和纠正各类 AI 幻觉——从引文伪造到事实捏造。
> **原则**：宁可留白，不留假内容。

---

## 幻觉类型总览

| 层级 | 类型 | 说明 | 状态 |
|------|------|------|------|
| H1 | **出处核验（Provenance）** | blockquote 和 PN 引注是否来自真实语料 | ✅ 已实现（见下） |
| H2 | **事实一致性** | 正文散文中的具体断言是否与语料一致 | 🔲 待写 |
| H3 | **实体真实性** | 人名/机构/系统等是否真实存在于语料 | 🔲 待写 |
| H4 | **时间一致性** | 年份、先后顺序是否与语料一致 | 🔲 待写 |
| H5 | **结构性幻觉** | 页面结构声明（如"共三章"）是否与实际一致 | 🔲 待写 |

---

## H1 · 出处核验（Provenance）

> **核心问题**：每个 wiki 引文是真实来自语料库原文，还是 AI 编造/改写的？
> **原则**：宁可无引文，不留假引文。一个错误的 blockquote 比没有 blockquote 危害更大。

### H1.1 触发条件

| 场景 | 优先级 |
|------|--------|
| 新建/富化页面含 blockquote 时，本轮必须执行引文核验 | P0（强制） |
| P1 任务中发现引文疑问 | P0 |
| HKP62-housekeeping-scan 发现未核验页面 | P1 |
| 每 11 轮对近期修改页面做批量扫描 | P2 |

**强制规则**：Butler 写入 blockquote 后，在同一轮次（或下一轮次）必须完成该 blockquote 的核验，不得跳过。

### H1.2 三步核验流程

#### 步骤 1 · corpus_search 搜索

取引文前 10 个字作为检索词：

```bash
python3 wiki/scripts/butler/corpus_search.py "引文前10字" --max 10
```

| 结果 | 判断 | 处理 |
|------|------|------|
| 首条命中，内容与引文完全一致 | ✅ VERIFIED | 记录命中 PN，做步骤3核验 |
| 有命中，但内容有细微差异（截断/改写） | ⚠️ NEAR_MATCH | 进入步骤2修复 |
| 无命中，但页面标注了 PN | ❓ UNVERIFIED | 进入步骤2（用PN定位） |
| 无命中，且无 PN | ❌ FABRICATED | 标记删除，不调用步骤2 |

#### 步骤 2 · 修复（仅当步骤1非 VERIFIED）

**情况 A（NEAR_MATCH）**：

1. 取 corpus_search 返回的最佳命中段落（完整原文）
2. 对比 wiki 中的引文，找出差异点
3. 用原文字面替换 wiki 引文（保留 PN）

**情况 B（UNVERIFIED，有 PN）**：

```bash
# 查 PN 对应原文
python3 -c "
import json; d=json.load(open('data/pn-source.json'))
print(d.get('005-023', 'NOT FOUND'))
"
```

- 引文来自该段落 → ✅ VERIFIED（用原文字面替换）
- 引文不来自该段落 → ❌ FABRICATED（PN 指向错误或引文为编造）

**情况 C（FABRICATED）**：

- 直接将 blockquote 改为"（待考证）"
- 写入 `logs/butler/citation_issues.jsonl`

#### 步骤 3 · PN 一致性核验

```bash
python3 wiki/scripts/butler/corpus_search.py "引文关键词" --max 3
# 输出：[PN=005-023] ...  ← 与页面标注的 PN 对比
```

| 对比结果 | 处理 |
|----------|------|
| cited PN = actual PN | ✅ 完全正确 |
| cited PN ≠ actual PN，但段落内容一致 | ⚠️ WRONG_PN，更新 PN |
| cited PN 偏移 ±2 段 | ⚠️ 常见错误，更新 PN |
| cited PN 指向完全不同的章节 | ❌ 严重错误，标记 P0 修复 |

### H1.3 常见问题类型

| 类型 | 特征 | 修复 |
|------|------|------|
| NEAR_MATCH | blockquote 经过改写/截断 | 用原文字面替换，保留 PN |
| WRONG_PN | PPP 偏移 1–3 段 | 更新 PN，不改引文内容 |
| WRONG_CHAPTER | NNN 章号错误 | 重新 corpus_search，更新整个 PN |
| FABRICATED | corpus 无命中，也无 PN | 改为"（待考证）" |
| UNRELATED | 引文真实但与页面主题无关 | queue.md 加 RCH1 任务，不自动删除 |

### H1.4 持久化记录

**citation_issues.jsonl**（写入 `logs/butler/`）：

```json
{
  "ts": "2026-05-08T...",
  "page": "页面名",
  "issue_type": "FABRICATED_QUOTE|NEAR_MATCH|WRONG_PN|WRONG_CHAPTER",
  "severity": "critical|warning",
  "content": "引文前40字...",
  "cited_pn": "005-023",
  "actual_pn": "005-021",
  "action": "replace_quote|fix_pn|mark_uncertain|human_review",
  "status": "open|fixed|false_positive"
}
```

**verify_state.json**（写入 `logs/butler/`）：记录已核验页面，避免重复扫描。

### H1.5 错误处理

| 场景 | 处理 |
|------|------|
| corpus_search.py 执行失败 | 标记 UNVERIFIED（warning），继续下一条 |
| 页面文件不存在 | 写 failures.jsonl，跳过 |
| corpus_search.py 返回无 PN 结果 | 只做内容核验（步骤1-2），PN 核验标注"（待精确化）" |
| 引文超过 80 字 | 先核验内容，queue.md 加 RCH1 任务建议截短 |

---

## H2 · 事实一致性

> 🔲 **待写**：核验正文散文中具体断言（人名、时间、事件经过）是否与语料一致。

---

## H3 · 实体真实性

> 🔲 **待写**：核验页面中引用的人名/机构/系统等是否真实出现在语料中。

---

## H4 · 时间一致性

> 🔲 **待写**：核验年份、事件先后顺序是否与语料描述一致。

---

## H5 · 结构性幻觉

> 🔲 **待写**：核验页面中对 wiki 结构的声明（如词条数量、章节数）是否与实际一致。

---

## 非目标

- 不验证语言风格或文学质量
- 不评判引文是否"恰当"（只管是否真实）
- 不核验正文散文中的间接引述（H1 只核验 blockquote；间接引述归 H2）

---

## 相关

- [W6 标注规范](SKILL_W6_Butler标注规范.md) — 引注格式与 Wikification
- [W10 内务整理](SKILL_W10_Butler内务整理.md)
- `wiki/scripts/butler/corpus_search.py` — 原文检索工具（同时返回 PN）
- `logs/butler/citation_issues.jsonl` — 问题日志
