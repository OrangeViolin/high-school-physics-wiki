# 引文真实性核验

> 确保 Wiki 中的每一段引文都真实来自原文语料，而非 AI 编造或改写。
> 基于 honglou W7 增量核验和 W6 离线质检的实践提炼。

---

## 1. 核验流水线

采用三层流水线，增量执行：

```
L0: 缓存命中
  已验过的引文直接跳过（key = sha256(引文)[:16]）
  ↓ 未命中

L1: corpus_search 规则匹配
  score ≥ 0.90 → ✅ 通过，写缓存
  score 0.55–0.90 → 近似命中 → 进入 L2 修复
  score < 0.55 → 未命中 → 进入 L2
  ↓

L2: LLM 修复（≤8 次/轮）
  情况 A（近似命中）：取最佳匹配 + 上下文，LLM 提取正确原文引文
  情况 B（未命中 + 有 PN）：取对应段落验证
  情况 C（未命中 + 无 PN）：直接标记捏造
```

### 各层职责

| 层级 | 机制 | 成本 | 适用场景 |
|------|------|------|----------|
| L0 缓存 | SHA256 哈希查表 | 极低 | 重复引文、已验页面 |
| L1 规则匹配 | corpus_search 模糊匹配 | 低 | 精确/近似原文匹配 |
| L2 LLM 修复 | LLM 二审 + 提取 | 高（≤8 次/轮） | 模糊匹配、PN 错位 |

### PN 比对

引文存在且有 citing PN 时，额外比对 PN 是否指向正确段落：

```
cited PN = actual PN → ✅ 通过
cited PN ≠ actual PN → ⚠️ WRONG_PN（警告，修复 PN）
```

---

## 2. 触发时机

| 触发方式 | 说明 |
|----------|------|
| **增量触发** | 每累计 10 次 action 后，插入一次核验 |
| **批量扫描** | 新项目首次部署时全量扫描 |
| **空队列** | queue 无 P1/P2 任务时优先核验 |
| **手动** | 用户指定页面路径运行 |

---

## 3. 输出格式

### 问题记录

每次核验结果写入 `logs/butler/citation_issues.jsonl`：

```json
{
  "ts": "2026-04-23T10:00",
  "page": "贾宝玉",
  "issue_type": "FABRICATED_QUOTE|NEAR_MATCH|WRONG_PN|PASS",
  "severity": "critical|warning|info",
  "content": "引文原文",
  "pn_cited": "001-015",
  "pn_actual": "001-019",
  "action": "delete_and_replace|fix_pn|human_review",
  "status": "open|fixed|rejected"
}
```

| 严重级别 | 含义 | 处理方式 |
|----------|------|----------|
| critical | 引文完全无法在原文找到 | 自动修复或人工复核 |
| warning | 引文近似但不精确 / PN 错位 | 自动替换引文或修正 PN |
| info | 出处存在但标注不规范 | 可选修复 |

### 验证缓存

为避免重复核验同一段引文，使用 `logs/butler/quote_cache.json`：

```json
{
  "sha256[:16]": {
    "status": "ok|fabricated|llm_ok|llm_fail",
    "method": "rule|llm",
    "confidence": 0.95,
    "found_pn": "002-010",
    "checked_at": "2026-04-23T..."
  }
}
```

- `ok` / `llm_ok`：后续跳过
- `fabricated` / `llm_fail`：完全跳过，不再重试

---

## 4. 修复策略

| 问题类型 | 自动修复 | 说明 |
|----------|----------|------|
| NEAR_MATCH + context_ok | ✅ 自动替换 | 替换引文为原文正确字面，调用 record_revision |
| NEAR_MATCH + context 问题 | ⚠️ 生成建议 | 替换引文 + 附注上下文问题描述 |
| WRONG_PN | ✅ 自动修正 | 修正 PN 编号 |
| FABRICATED | ❌ 人工复核 | 标记删除候选，不自动删除 |

---

## 5. 批量扫描（离线质检）

增量核验的补充：批量全量扫描所有页面。

```bash
# 扫描单个页面
python3 wiki/scripts/butler/check_citations.py "$(find docs/wiki/pages -name "页面名.md" | head -1)"

# 扫描全部精品页
python3 wiki/scripts/butler/check_citations.py --featured

# 批量扫描并自动修复 critical 问题
python3 wiki/scripts/butler/check_citations.py --fix-critical
```

扫描逻辑：
1. 提取页面中所有全角引号 `"…"` 内文字和 `>` 引用块
2. 清洗标点空格，取核心片段（≥8 字）
3. 对原文语料做精确→标准化→滑动窗口三级模糊匹配
4. 未命中 → FABRICATED_QUOTE

---

## 6. 与现有体系的关系

| 组件 | 关系 |
|------|------|
| **prose-quality.md** | 散文格式规范，引文核验不检查语言风格 |
| **writing-principles.md** | 写作原则，核验确保引文有原文出处 |
| **Butler W4 评估** | 单页在线检查，核验是批量/增量实现 |
| **Butler W5 反思** | 核验发现的 critical 问题进入 W5 反思议程 |

---

## 参考来源

- honglou `skills/SKILL_W7_引文真实性核验.md`
- honglou `skills/SKILL_W6_Butler离线质检.md`
- `ref/spec/prose-quality.md`
- `ref/spec/writing-principles.md`
