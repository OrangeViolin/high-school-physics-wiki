---
id: PRE20-build-pn-source
group: PRE
wu: 3
diff_limit: 只执行构建，不修改页面文件
scope: general
applicable: true
tags: [pn, index, build, boot]
born: 2026-05-19
sources: [memex]
---

# PRE20 build-pn-source — 构建 PN 统一检索源

**定义**：在 PRE7（PN 编号全量标注）完成后，将所有章节页的 PN 标注合并输出为 `data/pn-source.json`，作为所有 PN 检索的**唯一权威来源**。

**前置条件**：`docs/wiki/pages/ch/` 中所有 chapter/preface 页面的 `[NNN-PPP]` 标注已完成（PRE7 输出）。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


---

## 输出格式

```json
{
  "P03-001": "This book is about artificial intelligence...",
  "001-001": "In which we consider the nature and prospects of AI...",
  "024-056": "Part-of-speech tags (with an example word for each tag)..."
}
```

- **key**：PN 字符串（如 `024-097`），章节顺序排列
- **value**：剥离 wikilink / frontmatter / HTML 注释后的纯文本段落，包含 image block 的 caption 和 alt 文本、table block 的行内容

---

## 执行

```bash
WIKI_ROOT=$PWD python3 "$MEMEX_ROOT/wiki/scripts/build_pn_source.py"
# 输出：✓ N PN entries → data/pn-source.json
```

**验证**：

```bash
python3 -c "
import json
d = json.load(open('data/pn-source.json'))
print(f'{len(d)} PN entries')
# 抽样核查
print(list(d.items())[0])
"
```

---

## 幂等性

可重复执行，内容由 wiki 章节页决定。每次 PRE7 完成后应重新构建以保持同步。

---

## 下游依赖

`data/pn-source.json` 建立后，以下工具均从此文件查 PN，不再扫描 wiki 页面：

| 工具 | 用途 |
|------|------|
| `butler/ln2pn.py` | 语料行号 → PN（前缀匹配） |
| `butler/corpus_search.py` | 关键词搜索 → PN + 段落片段 |
| `butler/pn_verify.py` | 引文 PN 核验 |
| `build_page_map.py` | epub 页码 → PN 映射 |
| `CHK8`（V3/V5） | 引文内容匹配与主题词相关性核验 |
| `QUO10` | 跨章 PN-引文语义一致性核验 |

---

## BIRTH.spec.md 集成

在 BIRTH.spec.md Phase 4-H 定义（PRE7 之后、butler 启动之前）：

```
Phase 4-H: 构建 PN 检索源
  前置条件：Phase 4-G（PN 编号完成）
  执行：python3 "$MEMEX_ROOT/wiki/scripts/build_pn_source.py"
  产出：data/pn-source.json（不进 git）
  幂等：可重复执行
```

---

## WU 说明

3 WU（脚本执行 1 WU + 条目数核查 1 WU + 抽样验证 1 WU）。