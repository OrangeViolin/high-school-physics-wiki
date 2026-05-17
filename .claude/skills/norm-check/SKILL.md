---
name: norm-check
description: 对任意 wiki 文档执行规范合规检查（CHK5-norm-check 基因）。检查 PN 引注格式、wikilink 形式、frontmatter 完整性、label 唯一性、节标题限制、YAML 特殊字符，输出结构化报告。当用户说 /norm-check <文件路径> 时触发。
---

# /norm-check — 文档规范合规检查

## 用法

```
/norm-check wiki/public/pages/turing-test.md
/norm-check <任意 .md 文件路径>
```

## 概述

对指定文档按规范层级（L1 CONSTITUTION → L2 CLAUDE.md → L3 LAW.md）执行 6 项合规检查，输出结构化报告，标注行号和建议修复。

**只报告，不修改文件。**

## 执行步骤

### Step 1 — 读取文件

读取目标文件：
- 提取 frontmatter（`type`、`id`、`label`、`aliases`、`quality`）
- 确认页面 `type`（chapter 或实体页，影响 N1 PN 格式规则）

### Step 2 — 执行 6 项检查

按 `skills/gene/CHK5-norm-check.md` 定义逐项执行：

#### N1 PN 引注格式（CONSTITUTION §3.2）

```bash
python3 -c "
import re, sys
path = sys.argv[1]
txt = open(path).read()
fm = txt.split('---')[1] if txt.startswith('---') else ''
is_chapter = 'type: chapter' in fm
pat_chapter_fmt = re.compile(r'^\[([0-9]{3}-[0-9]{3})\]', re.M)
pat_merge = re.compile(r'[（(][0-9]{3}-[0-9]{3}[、，,][0-9]{3}-[0-9]{3}[）)]')
pat_bare = re.compile(r'\| [0-9]{3}-[0-9]{3} \|')
issues = []
if not is_chapter:
    for m in pat_chapter_fmt.finditer(txt):
        ln = txt[:m.start()].count('\n') + 1
        issues.append(f'  line {ln}: 实体页不应使用段首 [{m.group(1)}] 格式')
for m in pat_merge.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  line {ln}: 多PN应独立括号，不得合并: {m.group()!r}')
for m in pat_bare.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  line {ln}: 表格内裸PN（无括号）: {m.group()!r}')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

#### N2 Wikilink 形式（CONSTITUTION §4.1-4.2）

```bash
# 标题行含 wikilink
grep -n "^#.*\[\[" <文件路径>

# 疑似 slug 形式的 wikilink（全小写+连字符）
python3 -c "
import re, json, pathlib, sys
path = sys.argv[1]
txt = open(path).read()
try:
    pages = json.loads(pathlib.Path('wiki/data/pages.json').read_text())
    slugs = set(pages.get('pages', {}).keys())
except Exception:
    slugs = set()
slug_pat = re.compile(r'\[\[([a-z][a-z0-9\-]+)\]\]')
issues = []
for m in slug_pat.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  line {ln}: [[{m.group(1)}]] 疑似 slug 形式，建议改为 label 形式')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

#### N3 Frontmatter 完整性（CONSTITUTION §5.1）

```bash
python3 -c "
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
if not txt.startswith('---'):
    print('  缺少 frontmatter'); exit()
raw = txt.split('---')[1]
try:
    fm = yaml.safe_load(raw)
except Exception as e:
    print(f'  YAML 解析失败: {e}'); exit()
issues = []
for f in ['id', 'type', 'label', 'quality']:
    if f not in fm:
        issues.append(f'  缺少必填字段: {f}')
slug = path.stem
if fm.get('id') and fm['id'] != slug:
    issues.append(f'  id \"{fm[\"id\"]}\" 与文件名 \"{slug}\" 不符')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

#### N4 Label 唯一性（LAW.md §六）

```bash
python3 -c "
import yaml, json, pathlib, sys
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
raw = txt.split('---')[1] if txt.startswith('---') else ''
try:
    fm = yaml.safe_load(raw)
except Exception:
    print('  YAML 解析失败，跳过'); exit()
label = fm.get('label', '')
aliases = fm.get('aliases', []) or []
slug = path.stem
try:
    pages = json.loads(pathlib.Path('wiki/data/pages.json').read_text()).get('pages', {})
except Exception:
    print('  pages.json 不可读，跳过'); exit()
issues = []
for s, meta in pages.items():
    if s == slug:
        continue
    other_labels = [meta.get('label', '')] + (meta.get('aliases', []) or [])
    for check in [label] + aliases:
        if check and check in other_labels:
            issues.append(f'  \"{check}\" 与 {s} 冲突')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

#### N5 节标题无 Wikilink（CONSTITUTION §4.2）

```bash
grep -n "^#.*\[\[" <文件路径> && echo "有违规" || echo "OK"
```

（与 N2 标题行检测共用，合并输出）

#### N6 YAML 特殊字符（CONSTITUTION §5.3）

```bash
python3 -c "
import pathlib, sys, re
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
if not txt.startswith('---'): exit()
raw = txt.split('---')[1]
issues = []
for i, line in enumerate(raw.splitlines(), 1):
    m = re.match(r'^([a-z_]+):\s+([^\'\"\[\{].*:.+)$', line)
    if m:
        issues.append(f'  fm line {i}: {line.strip()!r} 含冒号，建议单引号包裹')
    m2 = re.match(r'^([a-z_]+):\s+\"(.*)\"$', line)
    if m2:
        issues.append(f'  fm line {i}: {line.strip()!r} 建议改为单引号包裹')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

### Step 3 — 汇总输出

```
norm-check: <文件路径>
层级: L1 CONSTITUTION / L2 CLAUDE.md / L3 LAW.md

✓ N1 PN 引注格式（0 问题）
✗ N2 Wikilink 形式（2 问题）
  line 47: [[alan-turing]] 疑似 slug 形式，建议改为 label 形式
  line 51: [[dartmouth-conference]] 疑似 slug 形式，建议改为 label 形式
✓ N3 Frontmatter 完整性（0 问题）
✓ N4 Label 唯一性（0 问题）
✓ N5 节标题无 wikilink（0 问题）
✓ N6 YAML 特殊字符（0 问题）

总计：2 项需修复，4 项通过
```

- `✓`：无问题
- `✗`：有问题，列出每处行号和建议

## 禁止事项

- 禁止修改被检查的文件
- 禁止 git commit
- 检查结果是建议，修复由调用方决定
