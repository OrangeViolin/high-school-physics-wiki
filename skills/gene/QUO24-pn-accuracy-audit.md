---
id: QUO24-pn-accuracy-audit
group: QUO
wu: 30
diff_limit: 每轮≤50个词条
sources: []
scope: general
applicable: true
origin: ai-history wiki 审计词条"本书引用"节的PN引文是否准确对应corpus原文，验证段落编号对齐和引文文字匹配；2026-05 实践；泛化为全页扫描任意 blockquote
tags: [detect, audit, pn, citation, hallucination, scan]
born: 2026-05-12
---

# QUO24 pn-accuracy-audit — PN 引文准确性审计

**定义**：扫描 wiki 词条中**所有含 PN 引注的 blockquote**，逐条验证 PN 是否在 `data/pn-source.json` 中存在，以及引文文字与对应段落的相似度，检测引文文字错位、段落编号漂移等问题。

不限定特定节名（"本书引用"等），适用于任何在 blockquote 中使用 `（NNN-PPP）` 格式引注的 wiki。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 审计维度

| 维度 | 检查内容 | 阈值 |
|------|---------|------|
| `pn_exists` | PN 编号在 pn-source.json 中存在 | — |
| `text_match` | 引文文字与原文段落吻合 | ≥85% 字符重叠 |
| `topic_relevant` | 段落包含词条主题关键词 | 可选，按需开启 |
| `no_drift` | PN 编号未因语料修订而位移 | — |

## 审计实现

```python
import difflib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_pages, get_data_dir, strip_frontmatter
from pn_patterns import PN_CITE_RE

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)

# pn-source.json：{"NNN-PPP": "段落干净文本"}（PRE20 构建）
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)

# 匹配含 PN 的 blockquote 行（行内 PN 或段尾 PN 均可）
# 覆盖两种格式：
#   > 引文…（NNN-PPP）
#   > （NNN-PPP）
BQ_LINE_RE = re.compile(r'^>\s*(.*)（(\d{3,4})-(\d{3,4})）\s*$', re.MULTILINE)


def lookup_pn(ch: str, pp: str) -> tuple[str | None, str | None]:
    """在 pn-source.json 中查找 PN，兼容 3/4 位格式。
    返回 (matched_key, text) 或 (None, None)。
    """
    candidates = [
        f'{ch}-{pp}',
        f'{int(ch):03d}-{int(pp):03d}',
        f'{int(ch):04d}-{int(pp):03d}',
        f'{int(ch):03d}-{int(pp):04d}',
    ]
    for key in dict.fromkeys(candidates):  # 去重保序
        if key in pn_source:
            return key, pn_source[key]
    return None, None


def compute_text_similarity(text_a: str, text_b: str) -> float:
    """字符级相似度，去标点和空格，兼容 CJK 与非 CJK。"""
    clean = lambda t: re.sub(r'[\s\W]', '', t, flags=re.UNICODE)
    a, b = clean(text_a), clean(text_b)
    if not a or not b:
        return 0.0
    return difflib.SequenceMatcher(None, a, b).ratio()


def audit_pn_citations(
    slug: str,
    wiki_content: str,
    min_similarity: float = 0.85,
) -> list[dict]:
    """扫描页面全文所有含 PN 的 blockquote，返回问题列表。"""
    body = strip_frontmatter(wiki_content)
    issues = []

    for m in BQ_LINE_RE.finditer(body):
        quote_text = m.group(1).strip()   # PN 前的引文文字（可能为空）
        ch, pp = m.group(2), m.group(3)

        matched_key, corpus_text = lookup_pn(ch, pp)

        # 检查1：PN 存在性
        if matched_key is None:
            issues.append({
                'type': 'pn_not_found',
                'pn': f'{ch}-{pp}',
                'quote': quote_text[:60],
                'message': f'PN {ch}-{pp} 在 pn-source.json 中不存在',
            })
            continue

        # 检查2：引文文字相似度（纯 PN 行无引文内容时跳过）
        if quote_text:
            similarity = compute_text_similarity(quote_text, corpus_text)
            if similarity < min_similarity:
                issues.append({
                    'type': 'text_mismatch',
                    'pn': matched_key,
                    'similarity': round(similarity, 3),
                    'wiki_quote': quote_text[:60] + '…',
                    'corpus_text': corpus_text[:60] + '…',
                    'message': f'引文相似度 {similarity:.1%}，低于阈值 {min_similarity:.0%}',
                })

    return issues
```

## 批量审计

```python
def bulk_pn_audit(
    slugs: list[str] | None = None,
    min_similarity: float = 0.85,
) -> dict:
    """
    批量审计所有含 PN 引注的词条。
    slugs 为 None 时自动扫描全库含 PN 引注的页面。
    """
    from pn_patterns import RE_PN_FULL

    report = {'audited': 0, 'pages_with_issues': 0, 'total_issues': 0, 'issues': {}}

    def iter_targets():
        if slugs:
            for s in slugs:
                p = PAGES_DIR / f'{s}.md'
                if p.exists():
                    yield s, p.read_text(encoding='utf-8')
        else:
            for p in sorted(PAGES_DIR.rglob('*.md')):
                content = p.read_text(encoding='utf-8')
                if RE_PN_FULL.search(content):  # 有 PN 引注才处理
                    yield p.stem, content

    for slug, content in iter_targets():
        report['audited'] += 1
        issues = audit_pn_citations(slug, content, min_similarity)
        if issues:
            report['pages_with_issues'] += 1
            report['total_issues'] += len(issues)
            report['issues'][slug] = issues

    return report
```

## 调用示例

```bash
# 单页审计
python3 -c "
from skills.gene.quo24_impl import audit_pn_citations
from pathlib import Path
path = next(Path('docs/wiki/pages').rglob('韩王信.md'), None)
if path:
    content = path.read_text()
    for issue in audit_pn_citations('韩王信', content):
    print(issue)
"

# 全库批量审计
python3 -c "
from skills.gene.quo24_impl import bulk_pn_audit
import json
report = bulk_pn_audit()
print(f\"审计 {report['audited']} 页，{report['pages_with_issues']} 页有问题，共 {report['total_issues']} 处\")
print(json.dumps(report['issues'], ensure_ascii=False, indent=2))
"
```

## 输出示例

```json
{
  "韩王信": [
    {
      "type": "pn_not_found",
      "pn": "008-042",
      "quote": "汉王以为然，乃以韩信为大将军",
      "message": "PN 008-042 在 pn-source.json 中不存在"
    },
    {
      "type": "text_mismatch",
      "pn": "008-039",
      "similarity": 0.61,
      "wiki_quote": "信拜礼毕，上坐…",
      "corpus_text": "汉王拜信为大将军，问以计策…",
      "message": "引文相似度 61%，低于阈值 85%"
    }
  ]
}
```

## 与其他 gene 的分工

| Gene | 检查层次 | 修复能力 |
|------|---------|---------|
| **QUO7** pn-format-lint | PN 格式合规（括号/位数/顿号） | ✅ 自动修复 |
| **QUO6** pn-verify | 单页 PN 核验 + 高置信度自动修正 | ✅ 自动修复 |
| **QUO24**（本文）| 全库批量相似度审计，发现偏移和漂移 | ❌ 只报告 |
| **FIX9** quote-attribution-audit | 三层审计含归因，执行修复 | ✅ 自动修复 |

典型工作流：QUO24 扫描发现问题 → QUO6/FIX9 逐页修复。

## WU 说明

30 WU（pn-source.json 加载 3 WU + 全页 blockquote 扫描 5 WU + 相似度计算 10 WU + 报告生成 5 WU + 批量驱动 7 WU）。