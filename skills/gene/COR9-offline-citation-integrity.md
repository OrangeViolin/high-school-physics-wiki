---
id: COR9-offline-citation-integrity
group: COR
wu: 50
diff_limit: 每轮自动修复 ≤5 处（critical 级），diff ≤30行
sources: [shiji-kb]
scope: classical-chinese
applicable: true
priority: H-P1（每20轮）
tags: [detect, audit, citation, hallucination, gate]
born: 2026-05-18
---

# COR9 offline-citation-integrity — 离线引文真实性检测

**定义**：对 wiki 页面中所有用引号 `"…"` 或 blockquote `>` 包裹的文字，逐条在 `data/pn-source.json`（干净原文的权威索引）中做字符串验证，输出无法命中的疑似幻觉引文（`FABRICATED_QUOTE`），并对 critical 级自动替换为占位符。

这是 anti-hallucination 的最基础防线：PN 号可以编造、措辞可以被改写，但字符串是否存在于原文是可机器验证的。

## 验证数据源

**使用 `data/pn-source.json`**（由 `build_pn_source.py` 生成，PRE20 的产出）：

```python
# pn-source.json 结构：{"NNN-PPP": "段落干净文本", ...}
# 文本已由 build_pn_source.py 剥离 wikilink 和 frontmatter，可直接字符串匹配
pn_source = json.loads(Path("data/pn-source.json").read_text(encoding="utf-8"))
```

与旧方案（`grep corpus/archive/original_text/`）的对比：

| | 旧方案（grep 文件） | 新方案（pn-source.json） |
|--|-------------------|------------------------|
| 需要原始文件目录 | ✅ 是 | ❌ 否 |
| 命中时能返回 PN | ❌ 否 | ✅ 是（可顺带修正错误 PN） |
| 查询速度 | 慢（全目录扫描） | 快（内存哈希查找） |
| 文本是否干净 | 依赖人工维护 | 构建时自动剥离标注 |

> **前置条件**：`data/pn-source.json` 必须存在。若不存在，先运行 `python3 wiki/scripts/build_pn_source.py`（参见 PRE20）。

## 执行步骤

### Step 1：提取页面所有引文

```bash
python3 wiki/scripts/butler/check_citations.py $(find docs/wiki/pages -name "<slug>.md" | head -1)
```

脚本提取：
- `"…"` 全角引号包裹的文字（≥10 字）；非 CJK 文档同时提取 `"…"` 半角引号（≥20 字符）
- `> …` blockquote 每行文字（≥10 字）

### Step 2：在 pn-source.json 中逐条验证

```python
from pathlib import Path
import json

pn_source = json.loads(Path("data/pn-source.json").read_text(encoding="utf-8"))

def verify_citation(quote: str, min_chars: int = 10) -> dict:
    """在 pn-source.json 中验证引文是否存在于语料。
    命中时返回匹配的 PN（可用于修正错误 PN）。
    """
    fragment = quote[:min_chars]
    matches = [pn for pn, text in pn_source.items() if fragment in text]
    if matches:
        return {"status": "found", "matched_pns": matches}
    # 尝试更短片段（容忍标点差异）
    short = quote[:6]
    soft = [pn for pn, text in pn_source.items() if short in text]
    if soft:
        return {"status": "near_match", "matched_pns": soft}
    return {"status": "not_found", "matched_pns": []}
```

判定：
- ✅ `found` → 通过；若页面标注的 PN 与 `matched_pns` 不符，附加报告 PN 偏差（交由 QUO6 处理）
- ⚠️ `near_match` → 降级为 `warning`，可能是标点异体或版本差异
- ❌ `not_found` → 标记 `FABRICATED_QUOTE`，写入 `wiki/logs/butler/citation_issues.jsonl`

### Step 3：严重等级分类

| 级别 | 条件 | 处理 |
|------|------|------|
| `critical` | blockquote 直接引文完全 `not_found` | 自动替换为占位符 + 降质量标签 |
| `warning` | 全角引号转述引用未命中，或 `near_match` | 标记，写队列，不自动修复 |
| `info` | 引文存在但 PN 与 `matched_pns` 不符 | 写队列，交 QUO6/QUO10 处理 |

### Step 4：自动修复 critical 级

```bash
python3 wiki/scripts/butler/check_citations.py --fix-critical $(find docs/wiki/pages -name "<slug>.md" | head -1)
```

修复行为：
1. 删除无法溯源的 blockquote，替换为 `<!-- [COR9删除] 原引文（无法在原文中核实） -->`
2. 重新计算 quality 标签（可能降级）
3. 调用 `record_revision.py` 写修订历史

## 输出格式

`wiki/logs/butler/citation_issues.jsonl`：

```json
{
  "ts": "2026-05-18T10:00",
  "page": "韩王信",
  "issue_type": "FABRICATED_QUOTE",
  "severity": "critical",
  "content": "生为汉臣，死为汉鬼，岂有异哉",
  "grep_result": "not_found",
  "matched_pns": [],
  "action": "delete_and_replace",
  "status": "open"
}
```

命中但 PN 偏差的 `info` 级示例：

```json
{
  "ts": "2026-05-18T10:00",
  "page": "韩王信",
  "issue_type": "PN_MISMATCH",
  "severity": "info",
  "content": "汉王以为然，乃以韩信为大将军",
  "claimed_pn": "008-042",
  "matched_pns": ["008-039"],
  "action": "queue_for_quo6",
  "status": "open"
}
```

## 后置检查

- critical 级已全部处理（替换为占位符或人工确认保留）
- `citation_issues.jsonl` 已更新
- quality 标签已重算（被删引文的页面可能降级）
- info 级 PN 偏差已推入 QUO6 队列
- 本轮 diff ≤ 30 行
