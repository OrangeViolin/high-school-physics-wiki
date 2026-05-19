---
name: comply
description: 对任意 wiki 页面执行全量合规检查（CHK6-wiki-page-compliance 基因）。文档结构：N1 PN格式、N2 wikilink形式、N3 frontmatter完整性、N4 label唯一性、N5 标题无wikilink、N6 YAML特殊字符；文字内容：C1 破折号滥用、C2 巨型段落、C3 AI链式表达、C4 无PN断言、C5 语义块空行、C6 引文格式、C7 标题wikilink、C8 截断wikilink。只报告，不修改文件。当用户说 /comply <文件路径> 时触发。
---

# /comply — 页面文字内容合规检查

## 用法

```
/comply wiki/public/pages/turing.md
/comply <任意 .md 文件路径>
```

## 概述

按 `skills/gene/CHK6-wiki-page-compliance.md` 定义，对 wiki 页面执行文档结构（N1–N6）和文字内容（C1–C8）共 14 项合规检查。**只报告，不修改文件。**

## 执行步骤

### Step 1 — 读取文件

读取目标文件，提取正文（frontmatter 之后的内容）。确认页面 `type` 字段（用于判断 chapter 页特殊规则）。

### Step 2 — 执行 8 项检查

#### C1 破折号滥用（CONSTITUTION §8.1）

规则：`——` 只允许三种用法（强调插入语、声音延长、话题突转），禁止作句间连接符，禁止同行两个以上 `——` 串联。

```python
import re, sys
txt = open(sys.argv[1]).read()
body = txt.split('---', 2)[-1] if txt.startswith('---') else txt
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

#### C2 巨型段落（CONSTITUTION §8.2）

规则：段落超过 6 句必须拆分。

```python
import re, sys
txt = open(sys.argv[1]).read()
body = txt.split('---', 2)[-1] if txt.startswith('---') else txt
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

#### C3 AI 链式表达（CONSTITUTION §8.1）

规则：禁止「深远影响」单独收尾、「不仅…而且…还…」串联、「具有重要意义」等空洞套话。

```python
import re, sys
txt = open(sys.argv[1]).read()
body = txt.split('---', 2)[-1] if txt.startswith('---') else txt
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

#### C4 无 PN 断言（CONSTITUTION §1.5）

规则：含具体年份的事实句若无 PN 引注，标记为待核查。

```python
import re, sys
txt = open(sys.argv[1]).read()
body = txt.split('---', 2)[-1] if txt.startswith('---') else txt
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

#### C5 语义块空行缺失（CONSTITUTION §2.1）

规则：`::: query`、`::: infobox`、`::: image` 等块前必须空行。

```python
import re, sys
lines = open(sys.argv[1]).read().splitlines()
issues = []
for i, line in enumerate(lines):
    if re.match(r'^:::', line.strip()) and i > 0 and lines[i-1].strip() != '':
        issues.append(f'  - line {i+1}: ::: 块前缺少空行，前行: {lines[i-1].strip()!r}')
print('\n'.join(issues) if issues else 'OK')
```

#### C6 引文格式（CONSTITUTION §9）

规则：blockquote 引文末应有独立 PN 行；PN 不得与引文正文同行。

```python
import re, sys
txt = open(sys.argv[1]).read()
body = txt.split('---', 2)[-1] if txt.startswith('---') else txt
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

#### C7 标题含 Wikilink（CONSTITUTION §4.2）

规则：H1/H2/H3 标题禁止包含 `[[wikilink]]`。

```bash
grep -n "^#{1,3} .*\[\[" <文件路径> | sed 's/^/  - /' || echo "OK"
```

#### C8 截断 Wikilink（CONSTITUTION §4.6）

规则：末尾带省略号的 wikilink 是编辑错误。

```bash
grep -n "\[\[.*\.\.\.\]\]\|\[\[.*…\]\]" <文件路径> | sed 's/^/  - /' || echo "OK"
```

### Step 3 — 汇总输出

```
comply: <文件路径>
层级: CONSTITUTION §1.5 §2.1 §4 §8 §9

✓ C1 破折号滥用    （0 问题）
✓ C2 巨型段落      （0 问题）
✓ C3 AI 链式表达   （0 问题）
✓ C4 无PN断言      （0 问题）
✓ C5 语义块空行    （0 问题）
✓ C6 引文格式      （0 问题）
✓ C7 标题wikilink  （0 问题）
✓ C8 截断wikilink  （0 问题）

总计：0 项需修复，8 项通过
```

## 禁止事项

- 禁止修改被检查的文件
- 禁止 git commit
- 检查结果是建议，修复由调用方决定
