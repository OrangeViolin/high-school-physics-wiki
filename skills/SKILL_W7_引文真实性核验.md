---
name: skill-butler-7
description: 人工智能简史 Wiki 引文真实性核验——核验流程、corpus_search验证、PN一致性检查
---

# SKILL W7: 引文真实性核验

> **核心问题**：每个 wiki 引文是真实来自《人工智能简史》原文，还是 AI 编造/改写的？
> **原则**：宁可无引文，不留假引文。一个错误的 blockquote 比没有 blockquote 危害更大。

---

## 一、触发条件

| 场景 | 优先级 |
|------|--------|
| 新建/富化页面含 blockquote 时，本轮必须执行引文核验 | P0（强制） |
| H-P1 任务中发现引文疑问 | P0 |
| housekeeping-scan（HKP62）发现未核验页面 | P1 |
| 每 11 轮对近期修改页面做批量扫描 | P2 |

**强制规则**：Butler 写入 blockquote 后，在同一轮次（或下一轮次）必须完成该 blockquote 的核验，不得跳过。

---

## 二、三步核验流程

### 步骤 1 · corpus_search 搜索

取引文前 10 个字作为检索词：

```bash
python3 wiki/scripts/butler/corpus_search.py "引文前10字" --max 10
```

**判断标准**：

| 结果 | 判断 | 处理 |
|------|------|------|
| 首条命中，内容与引文完全一致 | ✅ VERIFIED | 记录命中 PN，做步骤3核验 |
| 有命中，但内容有细微差异（截断/改写） | ⚠️ NEAR_MATCH | 进入步骤2修复 |
| 有命中，但内容与引文明显不符 | ⚠️ NEAR_MATCH | 进入步骤2修复 |
| 无命中，但页面标注了 PN | ❓ UNVERIFIED | 进入步骤2（用PN定位） |
| 无命中，且无 PN | ❌ FABRICATED | 标记删除，不调用步骤2 |

### 步骤 2 · 修复（仅当步骤1非 VERIFIED）

**情况 A（NEAR_MATCH）**：

1. 取 corpus_search 返回的最佳命中段落（完整原文）
2. 对比 wiki 中的引文，找出差异点
3. 用原文字面替换 wiki 引文（保留 PN）

```bash
# 查看 corpus_search 返回的完整原文段落
python3 wiki/scripts/butler/corpus_search.py "关键词" --max 3
# 取输出中的完整段落文字，替换 wiki 中的引文
```

**情况 B（UNVERIFIED，有 PN）**：

1. 在 pn-source.json 中直接查 PN 对应的原文段落
2. 判断引文是否来自该段落：
   - 是 → ✅ VERIFIED（内容可能有删减，用原文替换）
   - 否 → ❌ FABRICATED（PN 指向错误，或引文为编造）

```bash
# 查 PN 对应原文（pn-source.json 直接查）
python3 -c "
import json; d=json.load(open('data/pn-source.json'))
print(d.get('005-023', 'NOT FOUND'))
"
```

**情况 C（FABRICATED）**：

- 不调用任何修复工具
- 直接在页面中将 blockquote 改为"（待考证）"
- 写入 citation_issues.jsonl

### 步骤 3 · PN 一致性核验

在引文内容验证通过后，核验 PN 是否指向正确段落：

```bash
# corpus_search 直接返回 PN，对比页面中标注的 PN 即可
python3 wiki/scripts/butler/corpus_search.py "引文关键词" --max 3
# 输出：[PN=005-023] ...  ← 此 PN 与页面标注对比
```

| 对比结果 | 处理 |
|----------|------|
| cited PN = actual PN | ✅ 完全正确 |
| cited PN ≠ actual PN，但段落内容一致 | ⚠️ WRONG_PN，更新 PN |
| cited PN 偏移 ±2 段 | ⚠️ 常见错误，更新 PN |
| cited PN 指向完全不同的章节 | ❌ 严重错误，标记 P0 修复 |

---

## 三、常见问题类型

### Q1 — 引文内容不一致

**特征**：blockquote 内容经过改写、补充语气词、省略关键词

**识别方法**：corpus_search 返回的原文与 wiki 引文存在文字差异

**修复规则**：用原文字面替换，保留 PN。不修改引文前的导入语。

```markdown
# 修复前（改写版）
> 麦卡锡提出，人工智能是一门让机器具有智能的学科。
>
> （001-015）

# 修复后（原文字面）
> （此处填入corpus原文的精确字面）
>
> （001-015）
```

### Q2 — PN 段落号偏移

**特征**：PN 的 PPP 部分与实际相差 1–3，常见于手动编号错误

**识别方法**：corpus_search 命中的 PN 与页面标注的 PN 不符

**修复规则**：更新 PN，不修改引文内容。

### Q3 — PN 指向错误章节

**特征**：NNN 章号指向不相关的章节

**修复规则**：重新 corpus_search，找到正确章节，更新整个 PN。

### Q4 — 引文与话题不相关

**特征**：引文内容与页面主题关联性弱（"借题发挥"式引文）

**处理规则**：即使内容真实，也在 housekeeping_queue 中标记 RCH1 enrich 任务，建议替换为更相关的引文。不自动删除。

### Q5 — 无法定位的引文

**特征**：corpus_search 无命中，也无 PN

**处理规则**：改为"（待考证）"，写入 citation_issues.jsonl，加入 housekeeping_queue 中等待人工确认。

---

## 四、修复规则汇总

| 问题类型 | 修复动作 | 是否修改引文内容 | 是否修改 PN |
|----------|----------|------------------|-------------|
| NEAR_MATCH（内容不一致） | 用原文字面替换 | **是**（用原文覆盖） | 视情况 |
| WRONG_PN（PN偏移） | 更新 PN | 否 | **是** |
| WRONG_CHAPTER（章号错误） | 重新定位，更新 PN | 否 | **是** |
| FABRICATED（无法验证） | 改为"（待考证）" | **是**（删除 blockquote） | 删除 |
| UNRELATED（不相关） | 写 RCH1 任务，不自动删除 | 否 | 否 |

---

## 五、持久化记录

### citation_issues.jsonl

```bash
echo '{
  "ts": "2026-05-08T...",
  "page": "页面名",
  "issue_type": "FABRICATED_QUOTE|NEAR_MATCH|WRONG_PN|WRONG_CHAPTER",
  "severity": "critical|warning",
  "content": "引文前40字...",
  "cited_pn": "005-023",
  "actual_pn": "005-021",
  "action": "replace_quote|fix_pn|mark_uncertain|human_review",
  "status": "open|fixed|false_positive"
}' >> wiki/logs/butler/citation_issues.jsonl
```

### verify_state.json

记录已核验的页面，避免重复扫描：

```json
{
  "last_scan": "2026-05-08",
  "verified_pages": ["艾伦·图灵", "达特茅斯会议", "感知机"],
  "pending_pages": ["马文·明斯基", "联结主义"]
}
```

---

## 六、执行记录（actions.jsonl）

W7 运行后写入：

```json
{
  "ts": "2026-05-08T...",
  "mode": "observe",
  "action": "verify-citations",
  "target": "艾伦·图灵.md",
  "rationale": "W7 引文真实性核验",
  "issues_found": 1,
  "issues_fixed": 1,
  "verdict": "accept",
  "commit": null
}
```

---

## 七、错误处理

| 场景 | 处理 |
|------|------|
| corpus_search.py 执行失败 | 标记 UNVERIFIED（warning），写入 failures.jsonl，继续下一条 |
| 页面文件不存在 | 写 failures.jsonl，跳过 |
| ln2pn.py 不存在 | 只做内容核验（步骤1-2），PN 核验标注"（待精确化）" |
| 引文超过 80 字 | 先核验内容，在 housekeeping_queue 加 RCH1 任务建议截短 |

---

## 八、非目标

- 不验证语言风格或文学质量
- 不评判引文是否"恰当"（只管是否真实）
- 不处理已有 `status: fixed / rejected / skipped` 的 issues
- 不核验正文散文中的间接引述（只核验 blockquote）

---

## 相关

- [W6 原文标注规范](SKILL_W6_Butler原文标注规范.md) — 引注格式与 Wikification
- [W10 内务整理](SKILL_W10_Butler内务整理.md) — HKP7 fix-pn-mismatch 任务
- `wiki/scripts/butler/corpus_search.py` — 原文检索工具
- `wiki/scripts/butler/ln2pn.py` — 行号转PN工具
- `wiki/logs/butler/citation_issues.jsonl` — 问题日志
- `wiki/logs/butler/verify_state.json` — 扫描进度
