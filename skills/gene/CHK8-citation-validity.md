---
id: CHK8-citation-validity
group: CHK
wu: 25
diff_limit: 仅报告，不修改文件
scope: general
applicable: true
tags: [citation, pn, quote, validity, detect, audit, gate, hallucination]
born: 2026-05-19
sources: [memex]
---

# CHK8 citation-validity — 引用合法性核验

**定义**：对 wiki 页面中的 blockquote 引文和 PN 引注执行五维合法性检查：PN 格式、章节存在性、引文内容匹配、句子完整性、主题词相关性。

**调用形式**：由 EVV5 Step 2.5 批量调用，或独立使用。

**依赖**：
- `data/pn-source.json`（由 `build_pn_source.py` 生成，PN 权威来源）
- `pn_patterns.py`、`page_utils.py`（均在 `$MEMEX_ROOT/wiki/scripts/`）

**原则**：只报告，不修改文件。

---

## V1 PN 格式合规

委托 CHK6 N1 执行，不重复实现。在 EVV5 批次检查中，对每页运行：

```bash
python3 wiki/scripts/butler/pn_format_lint.py <页面slug>
```

---

## V2 引用章节存在性

**规则**：页面中每个 PN 引注（NNN-PPP）的锚点 `[NNN-PPP]` 必须真实存在于对应章节页中。PN 编号正确但锚点不存在，说明该段尚未标注或编号错填。

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


```python
import re, sys, pathlib, yaml
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_pages, iter_pages
from pn_patterns import PN_CITE_RE, PN_ANCHOR_RE

wiki_root = get_wiki_root()
pages_dir = get_pages(wiki_root)

# 构建所有章节页 PN 锚点集合
chapter_pns: set[str] = set()
for f in iter_pages(pages_dir):
    content = f.read_text(encoding='utf-8')
    if 'type: chapter' not in content[:300]:
        continue
    for m in PN_ANCHOR_RE.finditer(content):
        chapter_pns.add(f'{m.group(1)}-{m.group(2)}')

target = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
issues = []
for m in PN_CITE_RE.finditer(target):
    pn = f'{m.group(1)}-{m.group(2)}'
    if pn not in chapter_pns:
        ln = target[:m.start()].count('\n') + 1
        issues.append(f'  - line {ln}: PN（{pn}）在章节页中不存在')
print('\n'.join(issues) if issues else 'OK')
```

---

## V3 引文内容与 PN 匹配

**规则**：blockquote 引文的实质内容词应与所标 PN 对应的章节段落文本有词汇交集（≥2 个非功能词）。交集过少说明引注 PN 可能填错或引文来源有误。

```python
import re, sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_data_dir
from pn_patterns import PN_CITE_RE

wiki_root = get_wiki_root()
pn_source_path = get_data_dir(wiki_root) / 'pn-source.json'
pn_text = json.loads(pn_source_path.read_text(encoding='utf-8')) if pn_source_path.exists() else {}
target_text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
body = target_text.split('---', 2)[-1]
lines = body.splitlines()

STOPWORDS = set('的了在是和与或也都不这那有一个他她它们我你')

def words(s: str) -> set[str]:
    return set(re.findall(r'[\w]{2,}', s)) - STOPWORDS

issues = []
i = 0
while i < len(lines):
    if not lines[i].startswith('>'):
        i += 1
        continue
    bq_start = i + 1
    bq_lines = []
    while i < len(lines) and lines[i].startswith('>'):
        bq_lines.append(lines[i][1:].strip())
        i += 1
    bq_text = ' '.join(bq_lines)
    pn_matches = list(PN_CITE_RE.finditer(bq_text))
    if not pn_matches:
        continue
    pn = f'{pn_matches[-1].group(1)}-{pn_matches[-1].group(2)}'
    if pn not in pn_text:
        continue
    bq_clean = re.sub(r'[（(]\d{3,4}-\d{3,4}[）)]', '', bq_text)
    overlap = words(bq_clean) & words(pn_text[pn])
    if len(overlap) < 2:
        issues.append(
            f'  - line {bq_start}: PN（{pn}）引文与原文词汇交集仅 {len(overlap)} 词，'
            f'疑似错引（交集：{sorted(overlap)[:3]}）'
        )
print('\n'.join(issues) if issues else 'OK')
```

---

## V4 引文句子完整性

**规则**：blockquote 不应在句子中间截断。首行不得以小写字母（英文）或逗号/顿号/分号（中英文）开头；末行（排除纯 PN 行）必须以句终标点（`。！？.!?""」』`）结束。

```python
import re, sys, pathlib

target = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
body = target.split('---', 2)[-1]
lines = body.splitlines()

PN_ONLY = re.compile(r'^[（(]\d{3,4}-\d{3,4}[）)]\s*$')
SENT_END = re.compile(r'[。！？.!?""」』]\s*$')

issues = []
i = 0
while i < len(lines):
    if not lines[i].startswith('>'):
        i += 1
        continue
    bq_start = i + 1
    bq_lines = []
    while i < len(lines) and lines[i].startswith('>'):
        bq_lines.append(lines[i][1:].strip())
        i += 1
    content = [l for l in bq_lines if not PN_ONLY.match(l)]
    if not content:
        continue
    first, last = content[0], content[-1]
    if re.match(r'^[a-z]', first):
        issues.append(f'  - line {bq_start}: 引文首行以小写字母开头，疑似句中截断: {first[:50]!r}')
    if re.match(r'^[，、；：,;]', first):
        issues.append(f'  - line {bq_start}: 引文首行以标点开头，疑似句中截断: {first[:50]!r}')
    last_clean = re.sub(r'[（(]\d{3,4}-\d{3,4}[）)]\s*$', '', last).strip()
    if last_clean and not SENT_END.search(last_clean):
        issues.append(f'  - line {bq_start}: 引文末行无句终标点，疑似截断: {last_clean[-50:]!r}')
print('\n'.join(issues) if issues else 'OK')
```

---

## V5 引用段落包含主题词

**规则**：PN 所指向的章节段落，应含有本页面的 `label` 或至少一个 `aliases`。若完全不含，说明该 PN 可能引用了与主题无关的段落。

```python
import re, sys, pathlib, json, yaml
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / 'wiki/scripts'))
from page_utils import get_wiki_root, get_data_dir
from pn_patterns import PN_CITE_RE

target_text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
parts = target_text.split('---', 2)
if len(parts) < 3:
    print('OK'); exit()
try:
    fm = yaml.safe_load(parts[1]) or {}
except Exception:
    print('OK'); exit()

label = fm.get('label', '')
aliases = fm.get('aliases') or []
topics = [t for t in ([label] + aliases) if t]
if not topics:
    print('OK'); exit()

wiki_root = get_wiki_root()
pn_source_path = get_data_dir(wiki_root) / 'pn-source.json'
pn_text = json.loads(pn_source_path.read_text(encoding='utf-8')) if pn_source_path.exists() else {}
body = parts[2]
issues = []
for m in PN_CITE_RE.finditer(body):
    pn = f'{m.group(1)}-{m.group(2)}'
    if pn not in pn_text:
        continue
    ref = pn_text[pn]
    if not any(t in ref for t in topics):
        ln = target_text[:target_text.index(m.group())].count('\n') + 1
        issues.append(
            f'  - line {ln}: PN（{pn}）段落不含主题词（{topics[0]}），建议核查引用相关性'
        )
print('\n'.join(issues) if issues else 'OK')
```

---

## 输出格式

```
citation-validity: <文件路径>

✓ V1 PN 格式合规     （0 问题）
✗ V2 章节存在性      （1 问题）
  - line 23: PN（003-099）在章节页中不存在
✓ V3 引文内容匹配    （0 问题）
✗ V4 句子完整性      （1 问题）
  - line 45: 引文末行无句终标点，疑似截断: '…and he concluded'
✓ V5 主题词相关性    （0 问题）

总计：2 项需修复，3 项通过
```

---

## 与现有工具的关系

| 工具 | 职责 |
|------|------|
| CHK6 N1 | PN 引注格式合规（V1 委托此处） |
| CHK6 C1 | 破折号滥用检测 |
| CHK6 C6 | blockquote 有无 PN 标注、PN 与引文是否同行 |
| CHK8（本基因） | 引用合法性深度核验：存在性、内容匹配、完整性、主题词 |
| pn_format_lint.py | 全库 PN 格式批量扫描 |

## WU 说明

25 WU（V2 存在性 5 / V3 内容匹配 8 / V4 完整性 5 / V5 主题词 5 / 报告整合 2）。