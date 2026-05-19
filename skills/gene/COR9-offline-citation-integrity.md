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
---

# COR9 offline-citation-integrity — 离线引文真实性检测

**定义**：对 wiki 页面中所有用引号 `"…"` 或 blockquote `>` 包裹的文字，逐条在**干净原文文件**（去除标注符号的语料）中做字符串验证，输出无法命中的疑似幻觉引文（`FABRICATED_QUOTE`），并对 critical 级自动替换为占位符。

这是 anti-hallucination 的最基础防线：PN 号可以编造、正确的措辞可以被改写，但字符串是否存在于原文是可机器验证的。

## 验证目标文件

**必须用干净原文，不能用标注文件：**
- ✅ `corpus/archive/original_text/NNN_*.txt` — 纯文本，无标注符号，可直接 grep
- ❌ `chapter_md/NNN_*.tagged.md` — 含 `〖〗⟦⟧〘〙` 等符号，引文直接 grep 会失败

## 执行步骤

### Step 1：提取页面所有引文

```bash
python3 wiki/scripts/butler/check_citations.py docs/wiki/pages/<slug>.md
```

脚本提取：
- `"…"` 全角引号包裹的文字（≥10 字）
- `> …` blockquote 每行文字（≥10 字）

### Step 2：逐条 grep 验证

```bash
# 对每条引文，在所有干净原文中搜索
grep -rl "引文片段前15字" corpus/archive/original_text/
```

判定：
- ✅ 命中 → 通过
- ❌ 未命中 → 标记 `FABRICATED_QUOTE`，写入 `wiki/logs/butler/citation_issues.jsonl`

### Step 3：严重等级分类

| 级别 | 条件 | 处理 |
|------|------|------|
| `critical` | 直接引文（blockquote）完全不在原文 | 自动替换为占位符 + 降质量标签 |
| `warning` | 行文转述引用（全角引号）未命中 | 标记，写队列，不自动修复 |
| `info` | 引文存在但 PN 格式不规范 | 写队列 |

### Step 4：自动修复 critical 级

```bash
python3 wiki/scripts/butler/check_citations.py --fix-critical docs/wiki/pages/<slug>.md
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
  "action": "delete_and_replace",
  "status": "open"
}
```

## 后置检查

- critical 级已全部处理（替换为占位符或人工确认保留）
- `citation_issues.jsonl` 已更新
- quality 标签已重算（被删引文的页面可能降级）
- 本轮 diff ≤ 30 行
