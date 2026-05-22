---
id: SCN14-premium-quality-matrix
group: SCN
wu: 50
diff_limit: 每轮评估≤20页，升级≤3页
sources: [shiji-kb]
scope: general
applicable: true
origin: tongjian wiki 使用P1-P7七维评分矩阵识别旗舰候选页（standard→featured），含tongjian特有的P3臣光曰维度和P4跨卷视角维度；2026-05 实践
tags: [detect, audit, quality]
born: 2026-05-12
---

# SCN14 premium-quality-matrix — 旗舰页质量评分矩阵

**定义**：通过多维度评分矩阵系统性识别已达到 `featured`（精选）标准的词条，以及距标准最近的候选词条，驱动有针对性的质量冲刺升级（填补特定缺失维度而非全面重写）。

## 评分矩阵设计

每个维度 0/1 分，总分 ≥ 5 = featured（旗舰）级别。

### 通用维度（所有 wiki 项目适用）

| 维度 | 评分标准 | 检测方法 |
|------|---------|---------|
| P1 引文密度 | 正文 PN 引注 ≥ 10 条 | 计数 `（NNN-PPP）` 模式 |
| P2 章节完整 | h2 节数 ≥ 5 个 | 计数 `## ` 标题行 |
| P5 外部引文 | blockquote ≥ 5 条 | 计数 `> ` 行 |
| P6 类型必填 | 该 type 的所有必要节均存在 | 按 type 检查节名清单 |
| P7 配图 | 有 `![]()` 或 `::: image` 块 | 模式搜索 |

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


### 项目特有维度（tongjian）

| 维度 | 评分标准 | 说明 |
|------|---------|------|
| P3 臣光曰 | 含 `## 臣光曰` 或 `司马光评` 节 | 史学评论层 |
| P4 跨卷视角 | PN 引注跨越 ≥ 3 个卷号范围 | 多时期综合评述 |

### ai-history 可替换维度

| P3 替代 | 含 `## 学界评价` 或 `## 历史地位` 节 | — |
| P4 替代 | PN 引注跨越 ≥ 2 个章节 | — |

## 评分脚本

```python
import re, json, pathlib

def score_page(slug: str, content: str, page_type: str) -> dict:
    scores = {}
    
    # P1: PN密度
    pn_count = len(re.findall(r'（\d{3}-\d{3}）', content))
    scores['P1'] = 1 if pn_count >= 10 else 0
    
    # P2: 章节完整性
    h2_count = len(re.findall(r'^## ', content, re.MULTILINE))
    scores['P2'] = 1 if h2_count >= 5 else 0
    
    # P3: 臣光曰/学界评价
    scores['P3'] = 1 if re.search(r'## (臣光曰|学界评价|历史地位|史学评价)', content) else 0
    
    # P4: 跨卷视角
    vols = [int(m) for m in re.findall(r'（(\d{3})-\d{3}）', content)]
    scores['P4'] = 1 if (vols and max(vols) - min(vols) >= 3) else 0
    
    # P5: 引用块
    bq_count = len(re.findall(r'^> ', content, re.MULTILINE))
    scores['P5'] = 1 if bq_count >= 5 else 0
    
    # P6: 类型必填节
    required_sections = REQUIRED_SECTIONS.get(page_type, [])
    scores['P6'] = 1 if all(f'## {s}' in content for s in required_sections) else 0
    
    # P7: 配图
    scores['P7'] = 1 if re.search(r'!\[|::: image', content) else 0
    
    total = sum(scores.values())
    return {'slug': slug, 'total': total, 'scores': scores, 'is_featured': total >= 5}

import sys
sys.path.insert(0, str(pathlib.Path('wiki/scripts')))
from page_utils import find_page_file

pages_root = pathlib.Path('docs/wiki/pages')

def scan_all_pages(pages_json: dict) -> list:
    results = []
    for slug, info in pages_json.items():
        content_path = find_page_file(slug, pages_root)
        if content_path is None:
            continue
        content = content_path.read_text()
        result = score_page(slug, content, info.get('type', ''))
        result['missing'] = [k for k, v in result['scores'].items() if v == 0]
        results.append(result)
    return sorted(results, key=lambda x: x['total'], reverse=True)
```

## 升级策略（针对缺失维度精准补全）

```
缺 P1（PN不足）→ 用 corpus_search 补充引注
缺 P2（节数不足）→ 追加"相关词条""参考评价"等节
缺 P3（无评价节）→ 添加"## 学界评价"/"## 臣光曰"节
缺 P4（无跨卷）→ 增加其他时期的相关段落引注
缺 P5（引文少）→ 将行内引注升级为 blockquote
缺 P6（节缺失）→ 补全该 type 的必要节
缺 P7（无配图）→ IMG 系列动作
```

## WU 说明

50 WU（全库扫描+评分+报告）/ 100 WU（升级一页至 featured）。