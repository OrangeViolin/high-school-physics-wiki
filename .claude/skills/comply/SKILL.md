---
name: comply
description: 对任意 wiki 页面执行全量合规检查，四大类共 22 项：K（违宪违法，K1–K6）、G（逻辑错误，G1–G3）、T（过时检查，T1–T3）、C（内容风格，C1–C8 原有）。只报告，不修改文件。当用户说 /comply <文件路径> 时触发。
---

# /comply — Wiki 页面全量合规检查

## 用法

```
/comply wiki/public/pages/turing.md
/comply <任意 .md 文件路径>
```

## 概述

对 wiki 页面执行四大类共 22 项检查，**只报告，不修改文件**。

| 类别 | 检查项 | 依据 |
|------|--------|------|
| K 违宪违法 | K1–K6 | CONSTITUTION.md + LAW.md |
| G 逻辑错误 | G1–G3 | 内容自洽性 |
| T 过时检查 | T1–T3 | 时效性 |
| C 内容风格 | C1–C8 | CONSTITUTION §8–9 |

---

## 执行步骤

### Step 0 — 读取上下文

```python
import re, sys, pathlib

path = sys.argv[1]
txt = pathlib.Path(path).read_text()
parts = txt.split('---', 2)
fm_raw = parts[1] if len(parts) >= 3 else ''
body = parts[2] if len(parts) >= 3 else txt

# 读取 frontmatter 字段
def fm_get(key):
    m = re.search(rf'^{key}:\s*(.+)$', fm_raw, re.M)
    return m.group(1).strip() if m else ''

page_type = fm_get('type')
page_id = fm_get('id')
page_label = fm_get('label')
page_desc = fm_get('description')
```

同时：
1. 读取项目根目录 `CONSTITUTION.md`（提取 §4.5 单字禁链表、§5.1 必填字段列表）
2. 读取项目 `LAW.md`（提取允许的 `type` 列表、PN 范围映射）

---

## 第一类：K — 违宪违法检查（K1–K6）

### K1 单字禁链（CONSTITUTION §4.5）

规则：`[[X]]` 中 X 为单个汉字（或 ≤2 字的通用词）时，禁止链接。

```python
single_wikilinks = re.findall(r'\[\[(.{1,2})\]\]', body)
issues = []
for w in single_wikilinks:
    if len(w.replace(' ', '')) <= 2:
        issues.append(f'  - 单字/双字禁链: [[{w}]]')
print('\n'.join(issues) if issues else 'OK')
```

### K2 frontmatter 必填字段缺失（CONSTITUTION §5.1）

规则：`id`、`type`、`label`、`description` 为必填字段，任一缺失即违规。

```python
required = ['id', 'type', 'label', 'description']
missing = [f for f in required if not fm_get(f)]
print('\n'.join(f'  - 缺少必填字段: {f}' for f in missing) if missing else 'OK')
```

### K3 YAML 特殊字符未转义（CONSTITUTION §5.3）

规则：frontmatter 字段值含 `: ` 或未配对引号时必须加引号包裹。

```python
issues = []
for i, line in enumerate(fm_raw.splitlines(), 1):
    if ':' in line and not line.strip().startswith('#'):
        key, _, val = line.partition(':')
        val = val.strip()
        if val and ': ' in val and not (val.startswith('"') or val.startswith("'")):
            issues.append(f'  - frontmatter line {i}: 含 `: ` 未加引号: {line.strip()!r}')
        if val.count('"') % 2 != 0 or val.count("'") % 2 != 0:
            issues.append(f'  - frontmatter line {i}: 引号未配对: {line.strip()!r}')
print('\n'.join(issues) if issues else 'OK')
```

### K4 页面类型不在 LAW.md 允许列表（LAW.md §页面类型）

读取 `LAW.md` 中的 `type` 枚举表（通常以 Markdown 表格形式列出），检查 `page_type` 是否合法。

```python
# 读取 LAW.md，提取 type 列
law_path = pathlib.Path(path).parents[
    next(i for i, p in enumerate(pathlib.Path(path).parents) if (p / 'LAW.md').exists())
] / 'LAW.md'
law_txt = law_path.read_text() if law_path.exists() else ''
allowed_types = re.findall(r'^\|\s*`?(\w+)`?\s*\|', law_txt, re.M)
allowed_types = [t for t in allowed_types if t not in ('type', 'Type', '---')]

if allowed_types and page_type and page_type not in allowed_types:
    print(f'  - type "{page_type}" 不在 LAW.md 允许列表: {allowed_types}')
else:
    print('OK')
```

### K5 PN 引注超出 LAW.md 声明范围（LAW.md §PN 映射）

读取 `LAW.md` 中的 PN 范围映射（章节号 → PN 区间），检查正文中的每个 PN 是否落在声明范围内。

```python
# 从 LAW.md 提取 PN 范围，格式如 "001–099 | 第一章"
pn_ranges = []
for m in re.finditer(r'(\d{3,4})[–\-~](\d{3,4})', law_txt):
    pn_ranges.append((int(m.group(1)), int(m.group(2))))

cited_pns = re.findall(r'[（(](\d{3,4})-(\d{3})[）)]', body)
issues = []
if pn_ranges:
    for chap, para in cited_pns:
        chap_n = int(chap)
        in_range = any(lo <= chap_n <= hi for lo, hi in pn_ranges)
        if not in_range:
            issues.append(f'  - PN ({chap}-{para}) 超出 LAW.md 声明范围')
print('\n'.join(issues) if issues else 'OK')
```

### K6 corpus 路径引用（CONSTITUTION §1.4）

规则：wiki 页面内容中不得出现 `corpus/` 路径引用（原文应以 PN 引注，不得直链 corpus 文件）。

```python
corpus_refs = re.findall(r'corpus/[^\s\)】」]+', body)
print('\n'.join(f'  - 不得直引 corpus 路径: {r!r}' for r in corpus_refs) if corpus_refs else 'OK')
```

---

## 第二类：G — 逻辑错误检查（G1–G3）

### G1 年份悖论

检测同页出现的生卒年、起止年是否逆序，以及年份之间的不可能关系。

```python
# 模式：生于X年…卒于Y年 / X年–Y年 / X至Y年
issues = []
# 检测生卒年倒置
birth_death = re.findall(r'生于\s*([12][0-9]{3})年.*?[（(]?([12][0-9]{3})–([12][0-9]{3})[）)]?', body, re.S)
for b, s, e in birth_death:
    if int(s) > int(e):
        issues.append(f'  - 年份悖论：起止年倒置 {s}–{e}')
    if int(b) > int(s):
        issues.append(f'  - 年份悖论：出生年 {b} 晚于起始年 {s}')
# 检测 X–Y 格式中 X > Y
for m in re.finditer(r'\b([12][0-9]{3})[–\-]([12][0-9]{3})\b', body):
    y1, y2 = int(m.group(1)), int(m.group(2))
    if y1 > y2:
        ln = body[:m.start()].count('\n') + 1
        issues.append(f'  - line {ln}: 年份区间倒置: {m.group()}')
print('\n'.join(issues) if issues else 'OK')
```

### G2 同页自相矛盾断言（LLM 语义检查）

逐段阅读正文，检测是否存在互相否定的实质性断言。重点关注：
- 同一人物/事件的不同日期陈述
- 同一命题的肯定与否定并存
- 数据或度量值的前后不一致

**执行方式**：将正文按节分组，逐节与其他节对比，输出可疑矛盾对。置信度 low 的不报告，只报告 medium/high。若正文少于 200 字，跳过本项（篇幅不足以产生内部矛盾）。

输出格式：
```
  - 疑似矛盾：
      节A（line X）: "…"
      节B（line Y）: "…"
      理由: [简短说明]
```

### G3 PN 引注指向空白区间

若某 PN `(NNN-PPP)` 中的 NNN 章在 LAW.md 中已声明，但 PPP 段号明显超出该章合理范围（如段号 > 500），标记为可疑。

```python
# 粗筛：段号异常大（> 500 通常是笔误）
issues = []
for chap, para in re.findall(r'[（(](\d{3,4})-(\d{3})[）)]', body):
    if int(para) > 500:
        issues.append(f'  - PN ({chap}-{para}): 段号 {para} 异常大，疑似笔误')
print('\n'.join(issues) if issues else 'OK')
```

---

## 第三类：T — 过时检查（T1–T3）

### T1 相对时间引用无年份锚定

规则：「目前」「近年来」「当前」「最近」「今年」「去年」等词若未附具体年份，内容会随时间失效。

```python
REL_TIME = re.compile(
    r'(目前|近年(来)?|当前|近期|最近|今年|去年|前年|近几年|近十年|当下|如今)'
    r'(?![^\n。]*[12][0-9]{3}年)'   # 同句内没有具体年份
)
issues = []
for i, line in enumerate(body.splitlines(), 1):
    if REL_TIME.search(line) and not line.strip().startswith(('>', '#', '|')):
        m = REL_TIME.search(line)
        issues.append(f'  - line {i}: 相对时间词「{m.group(1)}」无年份锚定，建议加"（YYYY年）": {line.strip()[:70]!r}')
print('\n'.join(issues) if issues else 'OK')
```

### T2 预测性语句已过期

规则：含「将于 YYYY 年」「预计 YYYY 年」的预测，若 YYYY ≤ 当前年（2026），标记为"预测期已过，应改为陈述句或补充结果"。

```python
CURRENT_YEAR = 2026
PREDICT = re.compile(r'(将于|预计|计划于|有望于|即将在)\s*([12][0-9]{3})\s*年')
issues = []
for i, line in enumerate(body.splitlines(), 1):
    for m in PREDICT.finditer(line):
        yr = int(m.group(2))
        if yr <= CURRENT_YEAR:
            issues.append(f'  - line {i}: 预测年份 {yr} 已过，应更新为结果陈述: {line.strip()[:70]!r}')
print('\n'.join(issues) if issues else 'OK')
```

### T3 版本号锁定引用

规则：「最新版」「当前版本」若同行有具体版本号（`v1.x`、`Python 3.x` 等），内容随版本迭代而过时。

```python
VERSION_LOCK = re.compile(
    r'(最新(版本?)|当前版本|现行版本|目前版本)'
    r'.*?'
    r'(v?\d+\.\d+(\.\d+)?|第\s*\d+\s*版)',
    re.S
)
INLINE_VERSION = re.compile(
    r'(最新(版本?)|当前版本)[^。\n]{0,30}(v?\d+\.\d+|第\s*\d+\s*版)'
)
issues = []
for i, line in enumerate(body.splitlines(), 1):
    if INLINE_VERSION.search(line):
        issues.append(f'  - line {i}: 版本号锁定引用，随版本迭代可能过时: {line.strip()[:70]!r}')
print('\n'.join(issues) if issues else 'OK')
```

---

## 第四类：C — 内容风格检查（C1–C8，原有）

### C1 破折号滥用（CONSTITUTION §8.1）

规则：`——` 只允许三种用法（强调插入语、声音延长、话题突转），禁止作句间连接符，禁止同行两个以上 `——` 串联。

```python
issues = []
for i, line in enumerate(body.splitlines(), 1):
    dashes = [m.start() for m in re.finditer('——', line)]
    if len(dashes) >= 2:
        issues.append(f'  - line {i}: 同行 {len(dashes)} 个破折号，疑似链式文风: {line.strip()[:80]!r}')
    for m in re.finditer(r'[^\s「」『』…。，、]——[^\s「」『』…]', line):
        ctx = line[max(0,m.start()-10):m.end()+10]
        issues.append(f'  - line {i}: 破折号疑似句间连接符: {ctx.strip()!r}')
        break
print('\n'.join(issues) if issues else 'OK')
```

### C2 巨型段落（CONSTITUTION §8.2）

规则：段落超过 6 句必须拆分。

```python
issues = []
for i, para in enumerate(re.split(r'\n{2,}', body)):
    s = para.strip()
    if not s or s.startswith(('>', '```', '|', ':::', '#')):
        continue
    n = len(re.findall(r'[。！？.!?]', s))
    if n > 6:
        issues.append(f'  - 段落{i+1}: 约 {n} 句，超 6 句建议拆分: {s[:60]!r}…')
print('\n'.join(issues) if issues else 'OK')
```

### C3 AI 链式表达（CONSTITUTION §8.1）

规则：禁止「深远影响」单独收尾、「不仅…而且…还…」串联、「具有重要意义」等空洞套话。

```python
PATTERNS = [
    (r'对.{2,10}产生了(深远|重要|深刻|重大|积极|广泛)的?(影响|意义|作用)', '空洞评价短语'),
    (r'不仅.{2,20}而且.{2,20}还.{2,20}', '「不仅…而且…还…」三重串联'),
    (r'(具有|拥有).{0,5}(重要|深远|深刻|积极)的?(意义|价值|作用)', '「具有重要意义」类套话'),
    (r'在.{2,8}历史上占有重要地位', '「占有重要地位」套话'),
    (r'(值得|需要)注意的是[，,]', '「值得注意的是」过渡套话'),
    (r'(总的来说|综上所述|总体而言)[，,]', '「总的来说」型收尾套话'),
    (r'这(一|个).{0,5}(现象|问题|趋势|特点)表明', '「这一现象表明」转述腔'),
]
issues = []
for i, line in enumerate(body.splitlines(), 1):
    for pat, label in PATTERNS:
        if re.search(pat, line):
            issues.append(f'  - line {i}: {label}: {line.strip()[:80]!r}')
print('\n'.join(issues) if issues else 'OK')
```

### C4 无 PN 断言（CONSTITUTION §1.5）

规则：含具体年份的事实句若无 PN 引注，标记为待核查。

```python
issues = []
for i, line in enumerate(body.splitlines(), 1):
    s = line.strip()
    if not s or s.startswith(('#', '>', '|', '```', ':::')):
        continue
    if re.search(r'\b[12][0-9]{3}\b|公元前?[0-9]+年', s) \
       and not re.search(r'[（(][0-9]{3,4}-[0-9]{3}[）)]', s) \
       and len(s) > 30:
        issues.append(f'  - line {i}: 含年份事实但无 PN 引注（建议核查）: {s[:70]!r}')
print('\n'.join(issues) if issues else 'OK')
```

### C5 语义块空行缺失（CONSTITUTION §2.1）

规则：`::: query`、`::: infobox`、`::: image` 等块前必须空行。

```python
lines = body.splitlines()
issues = []
for i, line in enumerate(lines):
    if re.match(r'^:::', line.strip()) and i > 0 and lines[i-1].strip() != '':
        issues.append(f'  - line {i+1}: ::: 块前缺少空行，前行: {lines[i-1].strip()!r}')
print('\n'.join(issues) if issues else 'OK')
```

### C6 引文格式（CONSTITUTION §9）

规则：blockquote 引文末应有独立 PN 行；PN 不得与引文正文同行。

```python
lines = body.splitlines()
issues = []
in_q, q_start, q_lines = False, 0, []
for i, line in enumerate(lines, 1):
    if line.startswith('>'):
        if not in_q:
            in_q, q_start, q_lines = True, i, []
        q_lines.append(line)
    else:
        if in_q:
            qt = '\n'.join(q_lines)
            if not re.search(r'[（(][0-9]{3,4}-[0-9]{3}[）)]', qt):
                issues.append(f'  - line {q_start}–{i-1}: blockquote 无 PN 标注')
            for qi, ql in enumerate(q_lines):
                body_part = ql.lstrip('> ').strip()
                if re.search(r'[（(][0-9]{3,4}-[0-9]{3}[）)]', body_part) and len(body_part) > 10:
                    issues.append(f'  - line {q_start+qi}: PN 与引文正文同行，建议移到独立 > 行')
            in_q, q_lines = False, []
print('\n'.join(issues) if issues else 'OK')
```

### C7 标题含 Wikilink（CONSTITUTION §4.2）

规则：H1/H2/H3 标题禁止包含 `[[wikilink]]`。

```bash
grep -n "^#{1,3} .*\[\[" <文件路径> | sed 's/^/  - /' || echo "OK"
```

### C8 截断 Wikilink（CONSTITUTION §4.6）

规则：末尾带省略号的 wikilink 是编辑错误。

```bash
grep -n "\[\[.*\.\.\.\]\]\|\[\[.*…\]\]" <文件路径> | sed 's/^/  - /' || echo "OK"
```

---

## Step 3 — 汇总输出

```
comply: <文件路径>

=== K 违宪违法 ===
✓ K1 单字禁链            （0 问题）
✓ K2 frontmatter必填字段  （0 问题）
✓ K3 YAML特殊字符         （0 问题）
✓ K4 LAW页面类型          （0 问题）
✓ K5 PN范围               （0 问题）
✓ K6 corpus路径引用       （0 问题）

=== G 逻辑错误 ===
✓ G1 年份悖论             （0 问题）
✓ G2 自相矛盾断言          （0 问题）
✓ G3 PN段号异常            （0 问题）

=== T 过时检查 ===
✓ T1 相对时间词            （0 问题）
✓ T2 预测语句过期          （0 问题）
✓ T3 版本号锁定            （0 问题）

=== C 内容风格 ===
✓ C1 破折号滥用            （0 问题）
✓ C2 巨型段落              （0 问题）
✓ C3 AI链式表达            （0 问题）
✓ C4 无PN断言              （0 问题）
✓ C5 语义块空行            （0 问题）
✓ C6 引文格式              （0 问题）
✓ C7 标题wikilink          （0 问题）
✓ C8 截断wikilink          （0 问题）

总计：0 项需修复，22 项通过
```

有问题时对应行标记 `✗` 并缩进列出具体位置。

---

## 禁止事项

- 禁止修改被检查的文件
- 禁止 git commit
- 检查结果是建议，修复由调用方决定
