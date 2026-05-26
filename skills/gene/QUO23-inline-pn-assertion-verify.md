---
id: QUO23-inline-pn-assertion-verify
group: QUO
wu: 50
diff_limit: 每轮≤50个词条扫描，只报告，不修改页面
sources: [aima]
scope: general
applicable: true
tags: [detect, audit, pn, citation, hallucination, scan]
born: 2026-05-19
---

# QUO23 inline-pn-assertion-verify — 行内 PN 断言语义核验

**定义**：提取 wiki 正文中**行内 PN 引注**（非 blockquote 中的 `（NNN-PPP）`），取其前文断言句，与 `pn-source.json` 中对应段落做关键词覆盖验证，将结果分为四类：PN 准确、PN 有误但全书存在更好的 PN、概括性陈述无需精确引注（去掉 PN）、断言内容不在书中。

## 与 QUO24 的本质区别

| | QUO24 pn-accuracy-audit | QUO23 inline-pn-assertion-verify |
|--|------------------------|----------------------------------|
| 检查对象 | blockquote 引文（原话引用） | 正文断言句（作者概括） |
| 期望关系 | 引文 ≈ 原文（高字符相似度） | 断言 ⊆ 原文语义（关键词覆盖） |
| 匹配方法 | `difflib` 字符级相似度 | 关键词在原文中的命中率 |
| 典型错误 | 引文文字被改写 | PN 引注了不相关段落 |

## 四类结果

| 类型 | 全库最佳覆盖率 | 含义 | 处置 |
|------|--------------|------|------|
| `ok` | ≥ `min_coverage`（当前 PN） | PN 准确，断言关键词在对应段落中覆盖率达标 | 不报告，正常通过 |
| `wrong_pn` | ≥ `min_coverage`（其他 PN） | 当前 PN 不对，但全书有更好的 PN | 报告，附 `suggested_pn`，可交 FIX9 修复 |
| `no_citation_needed` | `[partial_threshold, min_coverage)` | 内容来自书中但过于概括，无精确对应段落，不需要 PN | 报告，建议直接删去 PN，保留陈述 |
| `not_in_corpus` | < `partial_threshold` | 全书几乎无对应内容，断言疑为书外知识 | 报告，建议加外部知识标注或删句 |

默认阈值：`min_coverage=0.3`，`partial_threshold=0.1`。

## 典型模式

```
① ok：
  韩信在汉二年被拜为大将军（008-039）
  → 008-039 原文："王拜信为大将军"  ✅ "大将军" 命中，通过

② wrong_pn：
  韩信谏言刘邦明修栈道（008-041）
  → 008-041 覆盖率 0%；全库搜索发现 008-035 覆盖率 80%
  ✗ PN 偏移，建议改为（008-035）

③ no_citation_needed：
  韩信作战风格以奇兵见长（008-039）
  → 008-039 覆盖率 0%；全库最高覆盖率 30%（"韩信""作战"有零散命中但无精确段落）
  ✓ 内容有书内依据，但过于概括，无法精确引注 → 删去 PN，保留陈述

④ not_in_corpus：
  韩信曾与张良密谋议和（008-039）
  → 008-039 覆盖率 0%；全库最高覆盖率 10%（仅"韩信"命中）
  ✗ "议和""张良""密谋"全库无匹配，断言疑为书外内容

# 英文语料（aima）示例
④ ok（英文，半角括号）：
  Turing proposed the imitation game as a test for machine intelligence (003-012)
  → 003-012 原文："Turing proposed what he called the imitation game"
  ✅ imitation, game, machine, intelligence 均命中（词边界匹配）

⑤ wrong_pn（英文，半角括号）：
  McCarthy coined the term artificial intelligence at the 1956 Dartmouth workshop (002-005)
  → 002-005 覆盖率 20%；全库搜索发现 002-018 覆盖率 100%
  ✗ PN 偏移，建议改为 (002-018)
```

## 行内 PN 提取

正文中的行内 PN 与 blockquote 中的 PN 需区分：

```python
import re, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_pages, get_data_dir, strip_frontmatter, find_page_file
from pn_patterns import PN_CITE_RE

WIKI_ROOT = get_wiki_root()
PAGES_DIR = get_pages(WIKI_ROOT)
pn_source: dict[str, str] = json.loads(
    (get_data_dir(WIKI_ROOT) / 'pn-source.json').read_text(encoding='utf-8')
)

# 行内 PN：不以 > 开头的行中出现的 （NNN-PPP） 或 (NNN-PPP)
# 全角括号用于中文 wiki，半角括号用于英文 wiki（aima）
# 注：半角模式要求括号内必须是 NNN-PPP 纯数字格式，不会误匹配 (2024) 或 (see above)
INLINE_PN_LINE_RE = re.compile(
    r'^(?!>)(.{4,120}?)[（(](\d{3,4})-(\d{3,4})[）)]',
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

断言是作者对原文的概括，不能用字符串相似度，用**关键词命中率**代替。支持中文和英文两种语料：

```python
_STOPWORDS_CJK = {
    '的', '了', '在', '是', '被', '于', '以', '与', '而', '其',
    '有', '为', '将', '则', '此', '之', '又', '亦', '乃', '即',
}
_STOPWORDS_EN = {
    'the', 'a', 'an', 'in', 'on', 'at', 'to', 'of', 'and', 'or',
    'is', 'was', 'are', 'were', 'be', 'been', 'by', 'for', 'with',
    'that', 'this', 'it', 'its', 'as', 'from', 'he', 'she', 'they',
    'his', 'her', 'their', 'not', 'but', 'also', 'which', 'who',
}

def detect_lang(text: str) -> str:
    """返回 'cjk' 或 'latin'，按主导字符类型判断。"""
    cjk = len(re.findall(r'[一-鿿]', text))
    latin = len(re.findall(r'[a-zA-Z]', text))
    return 'cjk' if cjk >= latin else 'latin'

def extract_keywords(text: str, min_len: int = 2) -> list[str]:
    """提取实词，自动适配中文/英文。"""
    if detect_lang(text) == 'cjk':
        words = re.findall(r'[一-鿿]{' + str(min_len) + r',}', text)
        return [w for w in words if w not in _STOPWORDS_CJK]
    else:
        words = re.findall(r'[a-zA-Z]{' + str(min_len) + r',}', text.lower())
        return [w for w in words if w not in _STOPWORDS_EN]

def keyword_coverage(assertion: str, corpus_text: str) -> tuple[float, list[str], list[str]]:
    """
    计算断言关键词在原文段落中的覆盖率。
    英文用词边界匹配（避免 'war' 命中 'award'）；中文用子串匹配。
    返回 (coverage_ratio, hit_keywords, miss_keywords)
    """
    keywords = extract_keywords(assertion)
    if not keywords:
        return 1.0, [], []

    if detect_lang(assertion) == 'latin':
        corpus_lower = corpus_text.lower()
        hits = [kw for kw in keywords
                if re.search(r'\b' + re.escape(kw) + r'\b', corpus_lower)]
    else:
        hits = [kw for kw in keywords if kw in corpus_text]

    misses = [kw for kw in keywords if kw not in hits]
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

def find_best_pn(assertion: str, exclude_pn: str | None = None) -> tuple[str | None, float]:
    """
    全库搜索覆盖率最高的 PN。
    返回 (best_pn_key, best_coverage)；若全库最高覆盖率为 0 则返回 (None, 0.0)。
    """
    best_key, best_cov = None, 0.0
    for pn_key, text in pn_source.items():
        if pn_key == exclude_pn:
            continue
        cov, _, _ = keyword_coverage(assertion, text)
        if cov > best_cov:
            best_cov = cov
            best_key = pn_key
    return best_key, best_cov
```

## 审计主函数

```python
def verify_inline_pn_assertions(
    slug: str,
    content: str,
    min_coverage: float = 0.3,      # 覆盖率达标阈值（ok / wrong_pn 的分界）
    partial_threshold: float = 0.1,  # 部分覆盖阈值（no_citation_needed / not_in_corpus 的分界）
) -> list[dict]:
    # 从 wiki 配置读取覆盖值覆盖（如 local/config.md 设 QUO23_MIN_COVERAGE=0.4）
    try:
        cfg = Path('local/config.md')
        if cfg.exists():
            for line in cfg.read_text(encoding='utf-8').splitlines():
                if line.startswith('QUO23_MIN_COVERAGE='):
                    min_coverage = float(line.split('=', 1)[1].strip())
    except Exception:
        pass

    """
    审计单个页面的行内 PN 断言，返回四类问题。
    ok（通过）不计入返回列表。

    全库最佳覆盖率判定逻辑：
      ≥ min_coverage          → wrong_pn（有更好 PN）
      [partial_threshold, min_coverage) → no_citation_needed（内容在书中但过于概括，去掉 PN）
      < partial_threshold     → not_in_corpus（书外知识）
    """
    issues = []
    for item in extract_inline_pn_assertions(content):
        assertion = item['assertion']
        matched_key, corpus_text = lookup_pn(item['ch'], item['pp'])

        # PN 编号不存在时，直接全库搜索判定类型
        if matched_key is None:
            best_pn, best_cov = find_best_pn(assertion)
            issues.append(_classify(item, assertion, None, None, best_pn, best_cov,
                                    min_coverage, partial_threshold))
            continue

        coverage, hits, misses = keyword_coverage(assertion, corpus_text)

        # ① ok：当前 PN 覆盖率达标，跳过
        if coverage >= min_coverage:
            continue

        # 覆盖率不足：全库搜索判定剩余三类
        best_pn, best_cov = find_best_pn(assertion, exclude_pn=matched_key)
        issues.append(_classify(item, assertion, matched_key, corpus_text,
                                best_pn, best_cov, min_coverage, partial_threshold,
                                current_coverage=coverage, miss_keywords=misses))

    return issues


def _classify(
    item: dict, assertion: str,
    matched_key: str | None, corpus_text: str | None,
    best_pn: str | None, best_cov: float,
    min_coverage: float, partial_threshold: float,
    current_coverage: float | None = None,
    miss_keywords: list[str] | None = None,
) -> dict:
    """根据全库最佳覆盖率将问题分类为 wrong_pn / no_citation_needed / not_in_corpus。"""
    base = {
        'pn': matched_key or item['pn'],
        'assertion': assertion,
        'context': item['full_context'],
        'current_coverage': round(current_coverage, 2) if current_coverage is not None else None,
        'best_pn': best_pn,
        'best_coverage': round(best_cov, 2),
        'miss_keywords': miss_keywords or [],
    }

    if best_cov >= min_coverage:
        # ② wrong_pn：全书有更好的 PN
        return {**base, 'type': 'wrong_pn', 'suggested_pn': best_pn,
                'suggested_coverage': round(best_cov, 2),
                'current_excerpt': (corpus_text[:80] + '…') if corpus_text else None,
                'message': (
                    f"当前 PN 覆盖率 {current_coverage:.0%}，"
                    f"建议改为 {best_pn}（覆盖率 {best_cov:.0%}）"
                    if current_coverage is not None else
                    f"PN {item['pn']} 不存在；全库最佳匹配 {best_pn}（覆盖率 {best_cov:.0%}）"
                )}

    if best_cov >= partial_threshold:
        # ③ no_citation_needed：内容有书内依据但过于概括，无精确对应 PN
        return {**base, 'type': 'no_citation_needed',
                'message': (
                    f"全库最高覆盖率 {best_cov:.0%}（{partial_threshold:.0%}–{min_coverage:.0%} 区间），"
                    f"内容有书内依据但无精确对应段落，建议删去 PN 保留陈述"
                )}

    # ④ not_in_corpus：全书几乎无对应内容
    return {**base, 'type': 'not_in_corpus',
            'message': (
                f"全库最高覆盖率仅 {best_cov:.0%}（< {partial_threshold:.0%}），"
                f"断言内容疑为书外知识，建议加外部知识标注或删句"
            )}
```

## 批量扫描

```python
def bulk_verify(
    slugs: list[str] | None = None,
    min_coverage: float = 0.3,
    partial_threshold: float = 0.1,
) -> dict:
    from pn_patterns import RE_PN_FULL

    report = {'audited': 0, 'pages_with_issues': 0, 'total_issues': 0, 'issues': {}}

    def iter_targets():
        if slugs:
            for s in slugs:
                p = find_page_file(s, PAGES_DIR)
                if p is not None and p.exists():
                    yield s, p.read_text(encoding='utf-8')
        else:
            for p in sorted(PAGES_DIR.rglob('*.md')):
                content = p.read_text(encoding='utf-8')
                if RE_PN_FULL.search(content):
                    yield p.stem, content

    for slug, content in iter_targets():
        report['audited'] += 1
        issues = verify_inline_pn_assertions(slug, content, min_coverage, partial_threshold)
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
      "type": "wrong_pn",
      "pn": "008-041",
      "assertion": "韩信谏言刘邦明修栈道",
      "context": "…韩信谏言刘邦明修栈道（008-041）",
      "current_coverage": 0.0,
      "current_excerpt": "汉王大喜，遂拜信为大将军…",
      "suggested_pn": "008-035",
      "suggested_coverage": 0.8,
      "miss_keywords": ["谏言", "栈道"],
      "message": "当前 PN 覆盖率 0%，建议改为 008-035（覆盖率 80%）"
    },
    {
      "type": "no_citation_needed",
      "pn": "008-039",
      "assertion": "韩信作战风格以奇兵见长",
      "context": "…韩信作战风格以奇兵见长（008-039）",
      "current_coverage": 0.0,
      "best_pn": "008-052",
      "best_coverage": 0.3,
      "miss_keywords": ["奇兵", "风格"],
      "message": "全库最高覆盖率 30%（20%–50% 区间），内容有书内依据但无精确对应段落，建议删去 PN 保留陈述"
    },
    {
      "type": "not_in_corpus",
      "pn": "008-039",
      "assertion": "韩信曾与张良密谋议和",
      "context": "…韩信曾与张良密谋议和（008-039）",
      "current_coverage": 0.1,
      "best_pn": "008-039",
      "best_coverage": 0.1,
      "miss_keywords": ["张良", "密谋", "议和"],
      "message": "全库最高覆盖率仅 10%（< 20%），断言内容疑为书外知识，建议加外部知识标注或删句"
    }
  ]
}
```

## not_in_corpus 的处置建议

当断言被判定为 `not_in_corpus` 时，说明该陈述的关键词在全书均无对应原文支撑，属**书外知识**（可能来自其他史料、二手文献或 AI 生成）。

建议将该断言改为无 PN 引注的外部知识标注格式（具体措辞因 wiki 语言而异）：

| wiki 语言 | 推荐标注方式 |
|-----------|------------|
| 中文古籍 wiki | 删去 PN，改为脚注或加注"据《XXX》" |
| 英文 wiki（aima 等）| 删去 PN，保留陈述，末尾加 `(external)` 或 `[citation needed]` |
| 通用 wiki | 删去 PN，保留陈述，必要时加 `[来源待考]` |
| 严格引用模式 | 整句删除，避免无源断言混入 PN 体系 |

## 覆盖率阈值说明

两个阈值共同决定结果分类：

| 参数 | 默认值 | 说明 |
|------|--------|------|
| `min_coverage` | `0.3` | ok / wrong_pn 的分界；当前或全库最佳 PN 覆盖率达此值视为有精确引注 |
| `partial_threshold` | `0.1` | no_citation_needed / not_in_corpus 的分界；全库最佳覆盖率低于此值视为书外知识 |

常用组合：

| 场景 | min_coverage | partial_threshold |
|------|-------------|------------------|
| 通用扫描（默认） | 0.3 | 0.1 |
| 宽松（减少误报） | 0.2 | 0.05 |
| 严格（旗舰词条） | 0.5 | 0.2 |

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

50 WU（pn-source.json 加载 3 WU + 行内 PN 提取 7 WU + 当前 PN 覆盖计算 5 WU + 全库最佳 PN 搜索 20 WU + 报告生成 5 WU + 批量驱动 10 WU）。全库搜索（`find_best_pn`）是主要耗时步骤，每条断言遍历全量 pn-source；词条数多时建议限制每轮扫描页数。
