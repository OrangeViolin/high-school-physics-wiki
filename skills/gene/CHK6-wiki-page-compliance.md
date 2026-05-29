---
id: CHK6-wiki-page-compliance
group: CHK
wu: 21
diff_limit: 仅报告，不修改文件
scope: general
applicable: true
tags: [detect, audit, format, content, gate]
born: 2026-05-18
sources: [memex]
---

# CHK6 wiki-page-compliance — Wiki 页面全量合规检查

**定义**：对任意项目文档（gene、spec、skill、wiki页面等）执行三类语义检查 + wiki页面格式检查，输出结构化报告。

| 类别 | 适用对象 | 内容 |
|------|---------|------|
| 过时错误 | 所有文档 | 引用了已不存在/已改名的基因、脚本、skill、spec、路径 |
| 逻辑错误 | 所有文档 | 文档内部前后矛盾、步骤跳跃、示例与规则不符 |
| 违宪违法 | 所有文档 | 违反 CONSTITUTION.md 或 LAW.md 规定的操作或描述 |
| C1–C9 格式 | 仅 wiki 页面 | 破折号、段落、AI套话、PN断言、语义块、引文、wikilink、语义块空格 |

**调用形式**：`/comply <文件路径>` 或作为其他 skill 的内嵌步骤。

**原则**：只报告，不修改文件。

---

## 规范来源优先级

本文档的 N1–N6 及 C1–C9 检查项依据以下规范来源确定规则。各来源的优先级遵循 `ref/spec/sys-norm-hierarchy.md` 定义的六层法源体系（L1 宪法 > L2 本地法律 > L3 实施条例），但同类文件间存在精细化优先级，用于解决 wiki 页面合规检查中的规则冲突：

| 优先级 | 来源文件 | 适用检查项 |
|--------|---------|-----------|
| P1 | `CONSTITUTION.md` | N1–N6、C1–C9 全部 |
| P2 | `CLAUDE.md`（含 `local/config.md`） | N3 类型表、WIKI_LANG |
| P3 | `LAW.md` | N4 label 唯一性 |

> 注：此处 P1/P2/P3 是 wiki 页面合规检查的**规则冲突优先级**，与法源体系（L1–L6）的层级定义不同但一致——CONSTITUTION 最高，CLAUDE.md 次之，LAW.md 再次。若 LAW.md 与 CLAUDE.md 对同一格式规则有不同规定，以 LAW.md 为准（法源体系 L2 > L3）。

执行前读取 frontmatter，确认 `type`（影响 PN 格式规则）和 `WIKI_LANG`（影响括号类型）。

---

## 第一组：文档结构检查（N1–N6）

### N1 PN 引注格式（CONSTITUTION §7.2）

**规则**：
- 章节页（`type: chapter`）：段首标注 `[NNN-PPP]`
- 实体页中文 wiki（`WIKI_LANG=zh`）：句末全角括号 `（NNN-PPP）`
- 实体页英文 wiki（`WIKI_LANG=en`）：句末半角括号 `(NNN-PPP)`
- 禁止括号内多 PN 用顿号/逗号合并
- 禁止表格内裸写 PN 编号（无括号）

```python
import re, sys
path = sys.argv[1]
txt = open(path).read()
fm = txt.split('---')[1] if txt.startswith('---') else ''
is_chapter = 'type: chapter' in fm
pat_merge = re.compile(r'[（(][0-9]{3,4}-[0-9]{3}[、，,][0-9]{3,4}-[0-9]{3}[）)]')
pat_bare = re.compile(r'\| [0-9]{3,4}-[0-9]{3} \|')
pat_chapter_fmt = re.compile(r'^\[([0-9]{3,4}-[0-9]{3})\]', re.M)
issues = []
if not is_chapter:
    for m in pat_chapter_fmt.finditer(txt):
        ln = txt[:m.start()].count('\n') + 1
        issues.append(f'  - line {ln}: 实体页不应使用段首 [{m.group(1)}] 格式')
for m in pat_merge.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  - line {ln}: 多PN应独立括号，不得合并: {m.group()!r}')
for m in pat_bare.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  - line {ln}: 表格内裸PN（无括号）: {m.group()!r}')
print('\n'.join(issues) if issues else 'OK')
```

---

### N2 Wikilink slug 形式（CONSTITUTION §8.1）

**规则**：优先 label 形式 `[[词条名]]`，slug 形式 `[[alan-turing]]` 仅在无 label 或跨 wiki 时允许。

```python
import re, sys
txt = open(sys.argv[1]).read()
slug_pat = re.compile(r'\[\[([a-z][a-z0-9\-]+)\]\]')
issues = []
for m in slug_pat.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  - line {ln}: [[{m.group(1)}]] 疑似 slug 形式，建议改为 label 形式')
print('\n'.join(issues) if issues else 'OK')
```

---

### N3 Frontmatter 完整性（CONSTITUTION §9.1）

**规则**：必填字段 `id`、`type`、`label`、`quality`；`id` 与文件名一致。

```python
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
if not txt.startswith('---'):
    print('  - 缺少 frontmatter'); exit()
raw = txt.split('---')[1]
try:
    fm = yaml.safe_load(raw)
except Exception as e:
    print(f'  - YAML 解析失败: {e}'); exit()
issues = []
for f in ['id', 'type', 'label', 'quality']:
    if f not in fm:
        issues.append(f'  - 缺少必填字段: {f}')
if fm.get('id') and fm['id'] != path.stem:
    issues.append(f'  - id "{fm["id"]}" 与文件名 "{path.stem}" 不符')
print('\n'.join(issues) if issues else 'OK')
```

---

### N4 Label 唯一性（LAW.md §六）

**规则**：`label` 和 `aliases` 不得与 `pages.json` 中其他页面重复。

```python
import yaml, json, pathlib, sys
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
raw = txt.split('---')[1] if txt.startswith('---') else ''
try:
    fm = yaml.safe_load(raw)
except Exception:
    print('  - YAML 解析失败，跳过'); exit()
label = fm.get('label', '')
aliases = fm.get('aliases', []) or []
slug = path.stem
try:
    pages = json.loads(pathlib.Path('docs/wiki/pages.json').read_text()).get('pages', {})
except Exception:
    print('  - pages.json 不可读，跳过'); exit()
issues = []
for s, meta in pages.items():
    if s == slug: continue
    other = [meta.get('label', '')] + (meta.get('aliases', []) or [])
    for check in [label] + aliases:
        if check and check in other:
            issues.append(f'  - "{check}" 与 {s} 页面冲突')
print('\n'.join(issues) if issues else 'OK')
```

---

### N5 节标题无 Wikilink（CONSTITUTION §8.2）

**规则**：H1/H2/H3 标题禁止包含 `[[wikilink]]`。

```bash
grep -n "^#{1,3} .*\[\[" <文件路径> | sed 's/^/  - /' || echo "OK"
```

---

### N6 YAML 特殊字符（CONSTITUTION §9.3）

**规则**：自由文本字段值含冒号或引号时，必须用单引号包裹。

```python
import pathlib, sys, re
txt = pathlib.Path(sys.argv[1]).read_text()
if not txt.startswith('---'): exit()
raw = txt.split('---')[1]
issues = []
for i, line in enumerate(raw.splitlines(), 1):
    if re.match(r'^([a-z_]+):\s+([^\'\"\[\{].*:.+)$', line):
        issues.append(f'  - fm line {i}: {line.strip()!r} 含冒号，建议单引号包裹')
    if re.match(r'^([a-z_]+):\s+\"(.*)\"$', line):
        issues.append(f'  - fm line {i}: {line.strip()!r} 建议改为单引号包裹')
print('\n'.join(issues) if issues else 'OK')
```

---

### N7 裸单字 Wikilink（CONSTITUTION §8.5）

**规则**：正文中双括号内仅含单个汉字（无消歧义后缀）属于违规，必须改为 `[[字_(类别)|字]]` 或去掉链接。

```python
import re, sys
body = open(sys.argv[1]).read().split('---', 2)[-1]
issues = []
for i, line in enumerate(body.splitlines(), 1):
    for m in re.finditer(r'\[\[([一-鿿])\]\]', line):
        issues.append(f'  - line {i}: 裸单字链接 [[{m.group(1)}]]，须消歧义或去链')
print('\n'.join(issues) if issues else 'OK')
```

---

## 第二组：文字内容检查（C1–C9）

### C1 破折号滥用（CONSTITUTION §11.1）

**规则**：禁止 `——` 作句间连接符；同行两个以上 `——` 必为链式文风。

```python
import re, sys
body = open(sys.argv[1]).read().split('---', 2)[-1]
issues = []
for i, line in enumerate(body.splitlines(), 1):
    if len(re.findall('——', line)) >= 2:
        issues.append(f'  - line {i}: 同行多个破折号，疑似链式文风: {line.strip()[:80]!r}')
    for m in re.finditer(r'[^\s「」『』…。，、]——[^\s「」『』…]', line):
        issues.append(f'  - line {i}: 破折号疑似句间连接符: {line[max(0,m.start()-10):m.end()+10].strip()!r}')
        break
print('\n'.join(issues) if issues else 'OK')
```

---

### C2 巨型段落（CONSTITUTION §11.2）

**规则**：段落超过 6 句必须拆分。

```python
import re, sys
body = open(sys.argv[1]).read().split('---', 2)[-1]
issues = []
for i, para in enumerate(re.split(r'\n{2,}', body)):
    s = para.strip()
    if not s or s.startswith(('>', '```', '|', ':::', '#')): continue
    n = len(re.findall(r'[。！？.!?]', s))
    if n > 6:
        issues.append(f'  - 段落{i+1}: 约{n}句，超6句建议拆分: {s[:60]!r}…')
print('\n'.join(issues) if issues else 'OK')
```

---

### C3 AI 链式表达（CONSTITUTION §11.1）

**规则**：禁止「深远影响」「不仅…而且…还…」「具有重要意义」等空洞套话。

```python
import re, sys
body = open(sys.argv[1]).read().split('---', 2)[-1]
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

---

### C4 无 PN 断言（CONSTITUTION §4.5）

**规则**：含具体年份的事实句若无 PN 引注，标记待核查。

```python
import re, sys
body = open(sys.argv[1]).read().split('---', 2)[-1]
issues = []
for i, line in enumerate(body.splitlines(), 1):
    s = line.strip()
    if not s or s.startswith(('#', '>', '|', '```', ':::', '<!--')): continue
    if re.search(r'\b[12][0-9]{3}\b|公元前?[0-9]+年', s) \
       and not re.search(r'[（(][0-9]{3,4}-[0-9]{3}[）)]', s) \
       and len(s) > 30:
        issues.append(f'  - line {i}: 含年份事实但无PN引注（建议核查）: {s[:70]!r}')
print('\n'.join(issues) if issues else 'OK')
```

---

### C5 语义块空行缺失（CONSTITUTION §13.1）

**规则**：`:::` 块前必须有空行。

```python
import re, sys
lines = open(sys.argv[1]).read().splitlines()
issues = []
for i, line in enumerate(lines):
    if re.match(r'^:::', line.strip()) and i > 0 and lines[i-1].strip() != '':
        issues.append(f'  - line {i+1}: ::: 块前缺少空行，前行: {lines[i-1].strip()!r}')
print('\n'.join(issues) if issues else 'OK')
```

---

### C6 引文格式（CONSTITUTION §十二）

**规则**：blockquote 末应有独立 PN 行；PN 不得与引文正文同行。

```python
import re, sys
lines = open(sys.argv[1]).read().split('---', 2)[-1].splitlines()
issues = []
in_q, q_start, q_lines = False, 0, []
for i, line in enumerate(lines, 1):
    if line.startswith('>'):
        if not in_q: in_q, q_start, q_lines = True, i, []
        q_lines.append(line)
    else:
        if in_q:
            qt = '\n'.join(q_lines)
            if not re.search(r'[（(][0-9]{3,4}-[0-9]{3}[）)]', qt):
                issues.append(f'  - line {q_start}–{i-1}: blockquote 无PN标注')
            for qi, ql in enumerate(q_lines):
                body = ql.lstrip('> ').strip()
                if re.search(r'[（(][0-9]{3,4}-[0-9]{3}[）)]', body) and len(body) > 10:
                    issues.append(f'  - line {q_start+qi}: PN与引文正文同行，建议移到独立 > 行')
            in_q, q_lines = False, []
print('\n'.join(issues) if issues else 'OK')
```

---

### C7 标题含 Wikilink（CONSTITUTION §8.2）

```bash
grep -n "^#{1,3} .*\[\[" <文件路径> | sed 's/^/  - /' || echo "OK"
```

---

### C8 截断 Wikilink（CONSTITUTION §8.6）

```bash
grep -n "\[\[.*\.\.\.\]\]\|\[\[.*…\]\]" <文件路径> | sed 's/^/  - /' || echo "OK"
```

---

### C9 语义块空格缺失（CONSTITUTION §13.2）

**规则**：`:::` 与块类型名之间必须有空格。`:::query`（无空格）导致解析静默失效。

```bash
grep -n "^:::[a-zA-Z]" <文件路径> | sed 's/^/  - /' || echo "OK"
```

---

## 输出格式

```
wiki-page-compliance: <文件路径>
层级: P1 CONSTITUTION / P2 CLAUDE.md / P3 LAW.md（法源优先级，详见 sys-norm-hierarchy.md）

【文档结构】
✓ N1 PN 引注格式    （0 问题）
✗ N2 Wikilink slug  （1 问题）
  - line 34: [[alan-turing]] 疑似 slug 形式
✓ N3 Frontmatter    （0 问题）
✓ N4 Label 唯一性   （0 问题）
✓ N5 标题无wikilink （0 问题）
✓ N6 YAML 特殊字符  （0 问题）
✓ N7 裸单字wikilink （0 问题）

【文字内容】
✓ C1 破折号滥用     （0 问题）
✗ C2 巨型段落       （1 问题）
  - 段落3: 约8句，超6句建议拆分
✓ C3 AI 链式表达    （0 问题）
✓ C4 无PN断言       （0 问题）
✓ C5 语义块空行     （0 问题）
✓ C6 引文格式       （0 问题）
✓ C7 标题wikilink   （0 问题）
✓ C8 截断wikilink   （0 问题）
✓ C9 语义块空格     （0 问题）

总计：2 项需修复，14 项通过
```

---

## 与现有工具的关系

| 工具 | 职责 |
|------|------|
| CHK1/CHK2 | 人物/参考页内容质量检查（节结构、内容深度） |
| CHK5 | 非 wiki 页面合规检查（LAW、gene、脚本等） |
| CHK6（本基因） | wiki 页面全量合规检查（结构 N1–N7 + 内容 C1–C9，共 16 项） |
| /comply skill | CHK6 的 Claude 入口 |
