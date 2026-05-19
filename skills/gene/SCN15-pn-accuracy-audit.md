---
id: SCN15-pn-accuracy-audit
group: SCN
wu: 30
diff_limit: 每轮≤50个词条
sources: [shiji-kb]
scope: general
applicable: true
origin: ai-history wiki 审计词条"本书引用"节的PN引文是否准确对应corpus原文，验证段落编号对齐和引文文字匹配；2026-05 实践
tags: [detect, audit, pn, citation, hallucination]
---

# SCN15 pn-accuracy-audit — PN 引文准确性审计

**定义**：核查 wiki 词条"本书引用"节中 `（NNN-PPP）` 标注的 PN 引文，是否与 `data/pn-source.json` 中对应段落实际内容一致，检测引文文字错位、段落编号漂移等问题。

## 审计维度

```python
PN_AUDIT_DIMENSIONS = {
    'pn_exists': '该 PN 编号在 pn-source.json 中存在',
    'text_match': '引文文字与 pn-source.json 原文吻合（≥85% 字符重叠）',
    'person_relevant': '该段落与词条主题确实相关',
    'no_drift': 'PN 编号未发生漂移（corpus 修改后编号位移）',
}
```

## 审计实现

```python
import difflib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_data_dir

WIKI_ROOT = get_wiki_root()

# pn-source.json 是权威 PN 文本索引，格式：{"NNN-PPP": "段落干净文本"}
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)

def audit_pn_citations(
    slug: str,
    wiki_content: str,
    min_similarity: float = 0.85
) -> list[dict]:
    """审计单个词条的 PN 引文准确性，返回问题列表。"""
    issues = []

    quotes_section = re.search(
        r'## 本书引用\n\n(.*?)(?=\n##|\Z)', wiki_content, re.DOTALL
    )
    if not quotes_section:
        return [{'type': 'missing_section', 'message': '缺少"本书引用"节'}]

    quotes_text = quotes_section.group(1)

    QUOTE_PATTERN = re.compile(
        r'>\s*(.+?)\n>\s*（(\d{3,4})-(\d{3,4})）',
        re.DOTALL
    )

    for m in QUOTE_PATTERN.finditer(quotes_text):
        quote_text = m.group(1).strip()
        pn_key = f'{int(m.group(2)):03d}-{int(m.group(3)):03d}'

        # 检查1：PN 是否存在于 pn-source.json
        if pn_key not in pn_source:
            issues.append({
                'type': 'pn_not_found',
                'pn': pn_key,
                'message': f'PN {pn_key} 在 pn-source.json 中不存在'
            })
            continue

        # 检查2：引文文字相似度
        corpus_text = pn_source[pn_key]
        similarity = compute_text_similarity(quote_text, corpus_text)

        if similarity < min_similarity:
            issues.append({
                'type': 'text_mismatch',
                'pn': pn_key,
                'similarity': round(similarity, 3),
                'wiki_quote': quote_text[:60] + '...',
                'corpus_text': corpus_text[:60] + '...',
                'message': f'引文相似度 {similarity:.1%}，低于阈值 {min_similarity:.0%}'
            })

    return issues


def compute_text_similarity(text_a: str, text_b: str) -> float:
    """计算两段文字的字符级相似度（忽略标点和空格）"""
    clean_a = re.sub(r'[^一-鿿\w]', '', text_a)
    clean_b = re.sub(r'[^一-鿿\w]', '', text_b)
    return difflib.SequenceMatcher(None, clean_a, clean_b).ratio()
```

## 批量审计

```python
def bulk_pn_audit(
    pages_dir: str, pages_json: dict,
    slugs: list = None
) -> dict:
    """批量审计 PN 引文准确性（直接使用全局 pn_source，无需传入语料路径）。"""
    report = {'audited': 0, 'pages_with_issues': 0, 'issues': {}}

    target_slugs = slugs or [
        s for s, info in pages_json.items()
        if '## 本书引用' in (read_page(s, pages_dir) or '')
    ]

    for slug in target_slugs:
        content = read_page(slug, pages_dir)
        if not content:
            continue

        report['audited'] += 1
        issues = audit_pn_citations(slug, content)

        if issues:
            report['pages_with_issues'] += 1
            report['issues'][slug] = issues

    return report
```

## WU 说明

30 WU（pn-source.json 加载 3 WU + 引文提取 5 WU + 文本相似度计算 10 WU + 报告生成 5 WU + 批量驱动 7 WU）。
