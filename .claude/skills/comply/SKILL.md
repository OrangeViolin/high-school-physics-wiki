---
name: comply
description: 对任意项目文件（gene、spec、skill、script、wiki页面等）执行三类语义检查：过时错误（不再符合项目现状）、逻辑错误（文件内部自相矛盾）、违宪违法（违反CONSTITUTION.md或LAW.md）。wiki页面额外执行C1–C9格式检查。只报告，不修改文件。当用户说 /comply <文件路径> 时触发。
---

# /comply — 项目文件合规检查

## 用法

```
/comply skills/gene/PRE6-corpus-linebreak-repair.md
/comply ref/spec/workflow-pdf-to-md.md
/comply wiki/scripts/build_chapter_pages.py
/comply docs/wiki/pages/turing.md
```

## 概述

对任意项目文件（gene、spec、skill、**script**、wiki 页面等）执行三类语义检查，**只报告，不修改文件**。若目标是 `docs/wiki/pages/` 下的 wiki 页面，额外执行 C1–C8 格式检查。

| 检查层 | 适用对象 | 对应基因 |
|--------|---------|---------|
| T 过时 / L 逻辑 / V 违宪 | 所有文件（含 Python 脚本） | **CHK5** genome-compliance（T/L/V 组） |
| C1–C8 格式 | 仅 wiki 页面 | **CHK6** wiki-page-compliance |

非 wiki 文件按 CHK5 的 T/L/V 组执行（详见 `skills/gene/CHK5-genome-compliance.md`）；wiki 页面在此基础上额外执行以下 C1–C8。

---

## C1–C8 格式检查（仅限 wiki 页面）

仅当目标文件位于 `docs/wiki/pages/` 目录下时执行，按 `skills/gene/CHK6-wiki-page-compliance.md` 定义。

### C1 破折号滥用（CONSTITUTION §11.1）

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

### C2 巨型段落（CONSTITUTION §11.2）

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

### C3 AI 链式表达（CONSTITUTION §11.1）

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

### C4 无 PN 断言（CONSTITUTION §4.5）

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

### C5 语义块空行缺失（CONSTITUTION §13.1）

```python
import re, sys
lines = open(sys.argv[1]).read().splitlines()
issues = []
for i, line in enumerate(lines):
    if re.match(r'^:::', line.strip()) and i > 0 and lines[i-1].strip() != '':
        issues.append(f'  - line {i+1}: ::: 块前缺少空行，前行: {lines[i-1].strip()!r}')
print('\n'.join(issues) if issues else 'OK')
```

### C6 引文格式（CONSTITUTION §十二）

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

### C7 标题含 Wikilink（CONSTITUTION §8.2）

```bash
grep -n "^#{1,3} .*\[\[" <文件路径> | sed 's/^/  - /' || echo "OK"
```

### C8 截断 Wikilink（CONSTITUTION §8.6）

```bash
grep -n "\[\[.*\.\.\.\]\]\|\[\[.*…\]\]" <文件路径> | sed 's/^/  - /' || echo "OK"
```

### C9 裸单字 Wikilink（CONSTITUTION §8.5）

规则：`[[字]]`（双括号内仅一个汉字，无消歧义后缀）属于违规，须改为 `[[字_(类别)|字]]` 或去掉链接。

```python
import re, sys
txt = open(sys.argv[1]).read()
body = txt.split('---', 2)[-1] if txt.startswith('---') else txt
issues = []
for i, line in enumerate(body.splitlines(), 1):
    for m in re.finditer(r'\[\[([一-鿿])\]\]', line):
        issues.append(f'  - line {i}: 裸单字链接 [[{m.group(1)}]]，须消歧义或去链')
print('\n'.join(issues) if issues else 'OK')
```

---

## 汇总输出格式

**非 wiki 页面**（如 `BIRTH.md`、`*.py`、`*.spec.md`、`skills/gene/*.md` 等）：

```
comply: <文件路径>

=== CHK5 语义检查 ===
✓/✗ T 过时错误    （列出每处，或"无"）
✓/✗ L 逻辑错误    （列出每处，或"无"）
✓/✗ V 违宪违法    （列出每处，附条款引用，或"无"）
```

**wiki 页面**（路径以 `docs/wiki/pages/` 开头）：

```
comply: <文件路径>

=== CHK5 语义检查 ===
✓/✗ T 过时错误    （列出每处，或"无"）
✓/✗ L 逻辑错误    （列出每处，或"无"）
✓/✗ V 违宪违法    （列出每处，附条款引用，或"无"）

=== CHK6 格式检查 ===
✓/✗ C1 破折号滥用
...
```

> **重要**：对非 wiki 文件，**完全省略 CHK6 节**——不输出 `=== CHK6 格式检查 ===` 标题，不标注"跳过"或"不适用"，不提及任何 C1–C9 检查项。

---

## 禁止事项

- 禁止修改被检查的文件
- 禁止 git commit
- 检查结果是建议，修复由调用方决定
