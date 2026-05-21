---
id: CHK10-content-truthfulness-sampling
group: CHK
wu: 15
diff_limit: 每次≤100句核验
sources: []
scope: general
applicable: true
tags: []
born: 2026-05-21
---

# CHK10 content-truthfulness-sampling — 维基内容真实性随机抽样核验

**定义**：从 wiki 页面池中随机抽取句子，通过 LLM 辅助 + 人工复审评估页面内容的事实性偏差率。是 QUO23（PN 断言覆盖核验）的互补手段，专门检测无 PN 锚点的自由句子和引文归因叙述。

> **与 QUO23 的分工**：
>
> | | QUO23 | CHK7 |
> |--|-------|-------|
> | 检查对象 | 行内 PN 断言 | 任意正文句子（含无 PN 的） |
> | 判断依据 | pn_source.json 关键词覆盖 | 外部知识 / LLM 事实性评估 |
> | 覆盖范围 | 有 PN 的断言 | 全部正文句子 |
> | 输出 | 关键词覆盖率、severity | 事实性评分、4 类分类标签 |
> | 自动化程度 | 全自动 | 半自动（需人工复审） |

## 前置条件

- wiki 页面已通过 PRE7（PN 全量标注）
- 页面 Markdown 文件可批量读取
- 有外部参考来源可供核对（原书 / 维基百科 / 学术数据库）

## 采样策略

```python
import random, re, pathlib, json

# 类型权重：非人物页权重更高（概念/事件/组织页事实密度更大）
TYPE_WEIGHTS = {
    'concept':      3,
    'event':        3,
    'organization': 3,
    'person':       1,
    'chapter':      2,
}

def weighted_sample_pages(pages: dict, n_sentences: int = 100) -> list[dict]:
    """
    从页面池中按类型加权随机采样，目标采集 n_sentences 个有效句子。
    pages: {slug: {type, label, ...}} 来自 pages.json
    返回 [(slug, sentence, pn_hint)] 列表
    """
    pool = [(slug, meta) for slug, meta in pages.items()
            if meta.get('type') in TYPE_WEIGHTS]
    weights = [TYPE_WEIGHTS.get(m.get('type', ''), 1) for _, m in pool]
    
    results = []
    seen_slugs = set()
    attempts = 0
    while len(results) < n_sentences and attempts < n_sentences * 5:
        attempts += 1
        slug, meta = random.choices(pool, weights=weights, k=1)[0]
        sentences = extract_sentences_from_page(slug)
        if sentences:
            s = random.choice(sentences)
            results.append({'slug': slug, 'label': meta.get('label', slug),
                            'type': meta.get('type', ''), 'sentence': s['text'],
                            'pn_hint': s.get('pn')})
    return results
```

## 句子提取算法

```python
import re

PN_PATTERN     = re.compile(r'\[PN\d+\]')
WIKILINK_PATTERN = re.compile(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]')
MD_CLEAN       = re.compile(r'[*_`#>~\[\]]')
SENTENCE_END   = re.compile(r'[。！？]')

def extract_sentences_from_page(slug: str, pages_dir: str = 'docs/wiki/pages') -> list[dict]:
    """
    从页面 Markdown 提取可核验句子列表
    每个句子附带最近一个 PN 标记（作为上下文提示）
    """
    path = pathlib.Path(pages_dir) / f'{slug}.md'
    if not path.exists():
        return []
    
    text = path.read_text(encoding='utf-8')
    
    # 去 frontmatter
    text = re.sub(r'^---\n.*?\n---\n', '', text, flags=re.DOTALL)
    
    sentences = []
    last_pn = None
    
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        # 跳过标题、列表、代码块、模板
        if re.match(r'^#{1,6} |^[•\-\*] |\d+\. |^```|^:::', line):
            continue
        
        # 提取行内最近 PN
        pns = PN_PATTERN.findall(line)
        if pns:
            last_pn = pns[-1]
        
        # 清理 markdown 标记
        clean = WIKILINK_PATTERN.sub(r'\1', line)
        clean = PN_PATTERN.sub('', clean)
        clean = MD_CLEAN.sub('', clean).strip()
        
        # 按句末标点分句
        for sent in SENTENCE_END.split(clean):
            sent = sent.strip()
            if len(sent) < 30:   # 过短跳过
                continue
            if sent.isdigit():   # 纯数字跳过
                continue
            sentences.append({'text': sent, 'pn': last_pn})
    
    return sentences
```

## 评估分类体系

对每个采样句子，按以下 4 类之一标注：

| 标签 | 说明 | 处理方式 |
|------|------|---------|
| `correct` | 事实准确，与来源一致 | 无需处理 |
| `minor_inaccuracy` | 轻微偏差（措辞模糊、过度概括、年份偏差 ±1 年等） | 记录，优先级 P2 修复 |
| `hallucination` | 明显错误（张冠李戴、书外知识编造、归因错误） | 立即修复，P1 |
| `fragment` | 句子不完整，无法独立核验（列表尾句、引文片段等） | 排除出统计 |

**hallucination 率** = (minor_inaccuracy + hallucination) / (total - fragment) × 100%

## 执行流程

### 步骤一：采样

```bash
# 在 wiki 目录下运行
python3 - <<'EOF'
# 读取 pages.json，按类型权重采样 100 句
import json
data = json.load(open('docs/wiki/pages.json'))
pages = data['pages']
samples = weighted_sample_pages(pages, n_sentences=100)
print(json.dumps(samples, ensure_ascii=False, indent=2))
EOF
```

### 步骤二：逐句评估

对每个采样句子，依次执行：
1. **LLM 初判**：提示词包含句子原文 + 来源页面类型 + PN 提示，要求输出分类标签和置信度
2. **人工复审**：置信度 < 0.8 或标签为 `hallucination` 的句子，必须查阅原书/外部来源核实
3. **记录**：将最终标签、核查依据、修复建议写入评估表

LLM 评估 Prompt 框架：

```
你是一名知识核验专家。以下句子来自《[书名]》的 wiki 知识库（页面类型：{type}）。
请判断该句子是否与书中内容及基本事实相符：

句子：{sentence}
上下文提示（最近 PN）：{pn_hint}

请输出 JSON：
{
  "label": "correct|minor_inaccuracy|hallucination|fragment",
  "confidence": 0.0-1.0,
  "reason": "一句话说明"
}
```

### 步骤三：生成报告

```markdown
## CHK10 真实性抽样报告：{wiki}

执行日期：YYYY-MM-DD
采样规模：N 句（有效 M 句，fragment N-M 句）

### 总体指标

| 标签 | 数量 | 占比 |
|------|------|------|
| correct | N | N% |
| minor_inaccuracy | N | N% |
| hallucination | N | N% |
| fragment（已排除） | N | — |

**hallucination 率**：X%（minor_inaccuracy + hallucination / 有效句子）

### 按页面类型分布

| 类型 | 采样数 | 偏差率 |
|------|--------|--------|
| concept | N | X% |
| event | N | X% |
| ...

### 高风险页面

| 页面 slug | 偏差数 | 典型问题 |
|-----------|--------|---------|
| ...

### 待修复清单（P1 hallucination）

| 页面 | 句子 | 问题描述 | 修复建议 |
|------|------|---------|---------|
| ...
```

## 日志约定

报告保存至 `logs/chk10/chk10-{wiki}-{YYYYMMDD}.md`。

## WU 说明

15 WU / 100 句（自动采样 2 WU + 逐句评估 10 WU + 报告撰写 3 WU）。逐句评估需人工参与，实际耗时取决于偏差率和复审深度。
