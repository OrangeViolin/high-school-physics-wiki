---
id: QUO23-inline-pn-assertion-verify
group: QUO
wu: 35
diff_limit: 每轮≤50个词条扫描，只报告，不修改页面
sources: []
scope: general
applicable: true
tags: [detect, audit, pn, citation, hallucination, scan]
born: 2026-05-19
---

# QUO23 inline-pn-assertion-verify — 行内 PN 断言语义核验

**定义**：提取 wiki 正文中**行内 PN 引注**（非 blockquote 中的 `（NNN-PPP）`），取其前文断言句，与 `pn-source.json` 中对应段落做关键词覆盖验证，检测"断言与 PN 原文无关"的错误引注。

## 与 QUO24 的本质区别

| | QUO24 pn-accuracy-audit | QUO23 inline-pn-assertion-verify |
|--|------------------------|----------------------------------|
| 检查对象 | blockquote 引文（原话引用） | 正文断言句（作者概括） |
| 期望关系 | 引文 ≈ 原文（高字符相似度） | 断言 ⊆ 原文语义（关键词覆盖） |
| 匹配方法 | `difflib` 字符级相似度 | 关键词在原文中的命中率 |
| 典型错误 | 引文文字被改写 | PN 引注了不相关段落 |

## 典型模式

```
正确：韩信在汉二年被拜为大将军（008-039）
      → 008-039 原文："王拜信为大将军"  ✅ 含"大将军"

错误：韩信曾谏言楚汉议和（008-039）
      → 008-039 原文："王拜信为大将军"  ❌ 无"议和"相关词
```

## 行内 PN 提取

正文中的行内 PN 与 blockquote 中的 PN 需区分：

```python
import re, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_pages, get_data_dir, strip_frontmatter
from pn_patterns import PN_CITE_RE

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)

# 行内 PN：不以 > 开头的行中出现的 （NNN-PPP）
INLINE_PN_LINE_RE = re.compile(
    r'^(?!>)(.{4,120}?)（(\d{3,4})-(\d{3,4})）',
    re.MULTILINE
)

def extract_inline_pn_assertions(content: str) -> list[dict]:
    """提取正文中的行内 PN 断言（排除 blockquote 行和 frontmatter）。"""
    body = strip_frontmatter(content)
    results = []
    for m in INLINE_PN_LINE_RE.finditer(body):
        assertion = m.group(1).strip()
        ch, pp = m.group(2), m.group(3)
        # 过滤：断言过短（可能是标题或列表符号残留）
        if len(assertion) < 6:
            continue
        # 取断言的最后一个句子（句号/逗号前截断，保留最近的描述片段）
        last_sent = re.split(r'[。！？；，,;]', assertion)[-1].strip()
        if len(last_sent) < 4:
            last_sent = assertion[-20:]
        results.append({
            'assertion': last_sent,
            'full_context': assertion[-60:],
            'ch': ch, 'pp': pp,
            'pn': f'{ch}-{pp}',
        })
    return results
```

## 关键词覆盖验证

断言是作者对原文的概括，不能用字符串相似度，用**关键词命中率**代替：

```python
def extract_keywords(text: str, min_len: int = 2) -> list[str]:
    """提取文本中的中文实词（去停用词）。"""
    STOPWORDS = {'的', '了', '在', '是', '被', '于', '以', '与', '而', '其',
                 '有', '为', '将', '则', '此', '之', '又', '亦', '乃', '即'}
    words = re.findall(r'[一-鿿]{' + str(min_len) + r',}', text)
    return [w for w in words if w not in STOPWORDS]

def keyword_coverage(assertion: str, corpus_text: str) -> tuple[float, list[str], list[str]]:
    """
    计算断言关键词在原文段落中的覆盖率。
    返回 (coverage_ratio, hit_keywords, miss_keywords)
    """
    keywords = extract_keywords(assertion, min_len=2)
    if not keywords:
        return 1.0, [], []
    hits = [kw for kw in keywords if kw in corpus_text]
    misses = [kw for kw in keywords if kw not in corpus_text]
    return len(hits) / len(keywords), hits, misses

def lookup_pn(ch: str, pp: str) -> tuple[str | None, str | None]:
    """兼容 3/4 位格式查找 PN。"""
    for key in dict.fromkeys([
        f'{ch}-{pp}',
        f'{int(ch):03d}-{int(pp):03d}',
        f'{int(ch):04d}-{int(pp):03d}',
    ]):
        if key in pn_source:
            return key, pn_source[key]
    return None, None
```

## 审计主函数

```python
def verify_inline_pn_assertions(
    slug: str,
    content: str,
    min_coverage: float = 0.5,   # 关键词覆盖率阈值
) -> list[dict]:
    """
    审计单个页面的行内 PN 断言。
    min_coverage：断言关键词至少有多少比例出现在原文段落中。
    """
    issues = []
    for item in extract_inline_pn_assertions(content):
        matched_key, corpus_text = lookup_pn(item['ch'], item['pp'])

        if matched_key is None:
            issues.append({
                'type': 'pn_not_found',
                'pn': item['pn'],
                'assertion': item['assertion'],
                'message': f"PN {item['pn']} 在 pn-source.json 中不存在",
            })
            continue

        coverage, hits, misses = keyword_coverage(item['assertion'], corpus_text)
        if coverage < min_coverage:
            issues.append({
                'type': 'assertion_pn_mismatch',
                'pn': matched_key,
                'assertion': item['assertion'],
                'context': item['full_context'],
                'coverage': round(coverage, 2),
                'hit_keywords': hits,
                'miss_keywords': misses,
                'corpus_excerpt': corpus_text[:80] + '…',
                'message': (
                    f"断言关键词覆盖率 {coverage:.0%}（{len(hits)}/{len(hits)+len(misses)}），"
                    f"未命中：{'、'.join(misses[:5])}"
                ),
            })
    return issues
```

## 批量扫描

```python
def bulk_verify(
    slugs: list[str] | None = None,
    min_coverage: float = 0.5,
) -> dict:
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
                if RE_PN_FULL.search(content):
                    yield p.stem, content

    for slug, content in iter_targets():
        report['audited'] += 1
        issues = verify_inline_pn_assertions(slug, content, min_coverage)
        if issues:
            report['pages_with_issues'] += 1
            report['total_issues'] += len(issues)
            report['issues'][slug] = issues

    return report
```

## 输出示例

```json
{
  "韩王信": [
    {
      "type": "assertion_pn_mismatch",
      "pn": "008-039",
      "assertion": "韩信曾谏言楚汉议和",
      "context": "…韩信曾谏言楚汉议和（008-039）",
      "coverage": 0.33,
      "hit_keywords": ["韩信"],
      "miss_keywords": ["谏言", "议和"],
      "corpus_excerpt": "王拜信为大将军，问以计策…",
      "message": "断言关键词覆盖率 33%（1/3），未命中：谏言、议和"
    }
  ]
}
```

## 覆盖率阈值说明

| 阈值 | 适用场景 |
|------|---------|
| `0.5`（默认） | 通用扫描，覆盖率 < 50% 视为疑似错误引注 |
| `0.3` | 宽松模式，仅报告明显不相关的 PN |
| `0.7` | 严格模式，适合旗舰词条深度审计 |

关键词全为停用词（如"他在这里"）时，跳过验证（`coverage=1.0`）。

## 与其他 gene 的关系

```
QUO22（发现断言密度不足，补 PN）
    ↓ 补完之后
QUO23（验证补的 PN 是否与断言语义一致）← 本 gene
    ↓ 发现不一致
FIX9（三层审计，搜索正确 PN，修复）
```

## WU 说明

35 WU（pn-source.json 加载 3 WU + 行内 PN 提取 7 WU + 关键词覆盖计算 10 WU + 报告生成 5 WU + 批量驱动 10 WU）。
