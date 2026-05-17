---
id: CHK5-norm-check
wu: 10
diff_limit: 仅报告，不修改文件
scope: general
applicable: true
---

# CHK5 norm-check — 文档规范合规检查

**定义**：对任意 wiki 文档执行规范层级合规检查，输出结构化报告，标注每处问题的行号和建议修复。

**调用形式**：`/norm-check <文件路径>` 或作为其他 skill 的内嵌步骤。

**原则**：只报告，不修改文件。修复由调用方决定是否执行。

---

## 规范层级

检查时按以下优先级顺序加载约束，下位文件不得违背上位文件：

| 层级 | 文件 | 说明 |
|------|------|------|
| L1 | `$MEMEX_ROOT/CONSTITUTION.md` | 全局宪法，所有 wiki 适用 |
| L2 | `CLAUDE.md`（含 `local/config.md`） | 本 wiki 入口约定 |
| L3 | `LAW.md` | 本 wiki 本地法律 |
| L4 | 相关 skill gene（如适用） | 基因定义的操作规范 |

执行前读取目标文件的 frontmatter，确认页面 `type`（用于判断 PN 格式规则）。

---

## 检查项

### N1 PN 引注格式（CONSTITUTION §3.2）

**规则**：
- 章节页（`type: chapter`）：段首标注 `[NNN-PPP]`
- 实体页（非 chapter）中文 wiki：句末全角括号 `（NNN-PPP）`
- 实体页（非 chapter）英文 wiki：句末半角括号 `(NNN-PPP)`
- 禁止括号内多 PN 用顿号/逗号合并：`（001-001、001-002）` 或 `（001-001，001-002）`
- 禁止表格内裸写 PN 编号（无括号）

**检测**：

```bash
# 检测非章节页出现段首 [NNN-PPP] 格式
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
        issues.append(f'  - line {ln}: 实体页不应使用段首 [{m.group(1)}] 格式')
for m in pat_merge.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  - line {ln}: 多PN应独立括号，不得合并: {m.group()!r}')
for m in pat_bare.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  - line {ln}: 表格内裸PN（无括号）: {m.group()!r}')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

---

### N2 Wikilink 形式（LAW.md §七 / CONSTITUTION §4.1）

**规则**：
- 优先 label 形式：`[[Alan Turing]]`
- slug 形式（`[[alan-turing]]`）仅在无 label 或跨 wiki 时允许
- H1/H2/H3 标题行禁止包含 `[[wikilink]]`

**检测**：

```bash
# 检测标题行中的 wikilink
grep -n "^#.*\[\[" <文件路径>

# 检测可能为 slug 的 wikilink（全小写+连字符）
python3 -c "
import re, json, pathlib, sys
path = sys.argv[1]
txt = open(path).read()
# 加载 pages.json alias_index
try:
    pages = json.loads(pathlib.Path('wiki/data/pages.json').read_text())
    slugs = set(pages.get('pages', {}).keys())
except Exception:
    slugs = set()
slug_pat = re.compile(r'\[\[([a-z][a-z0-9\-]+)\]\]')
issues = []
for m in slug_pat.finditer(txt):
    ln = txt[:m.start()].count('\n') + 1
    issues.append(f'  - line {ln}: [[{m.group(1)}]] 疑似 slug 形式，建议改为 label 形式')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

---

### N3 Frontmatter 完整性（CONSTITUTION §5.1 + CLAUDE.md）

**规则**：
- 必填字段：`id`、`type`、`label`、`quality`
- `id` 与文件名（去掉路径和 `.md` 后缀）一致
- `type` 必须在 CLAUDE.md 类型表中存在
- `label` 含冒号/引号时必须用单引号包裹整个值

**检测**：

```bash
python3 -c "
import yaml, pathlib, sys, re
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
if not txt.startswith('---'):
    print('  - 缺少 frontmatter')
    exit()
raw = txt.split('---')[1]
try:
    fm = yaml.safe_load(raw)
except Exception as e:
    print(f'  - YAML 解析失败: {e}')
    exit()
issues = []
for f in ['id', 'type', 'label', 'quality']:
    if f not in fm:
        issues.append(f'  - 缺少必填字段: {f}')
slug = path.stem
if fm.get('id') and fm['id'] != slug:
    issues.append(f'  - id \"{fm[\"id\"]}\" 与文件名 \"{slug}\" 不符')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

---

### N4 Label 唯一性（LAW.md §六）

**规则**：`label` 和 `aliases` 中的值不得与 `pages.json` 中其他页面的 label/alias 重复（当前页除外）。

**检测**：

```bash
python3 -c "
import yaml, json, pathlib, sys
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
raw = txt.split('---')[1] if txt.startswith('---') else ''
try:
    fm = yaml.safe_load(raw)
except Exception:
    print('  - YAML 解析失败，跳过唯一性检查'); exit()
label = fm.get('label', '')
aliases = fm.get('aliases', []) or []
slug = path.stem
try:
    pages = json.loads(pathlib.Path('wiki/data/pages.json').read_text()).get('pages', {})
except Exception:
    print('  - pages.json 不可读，跳过唯一性检查'); exit()
issues = []
for s, meta in pages.items():
    if s == slug:
        continue
    other_labels = [meta.get('label', '')] + (meta.get('aliases', []) or [])
    for check in [label] + aliases:
        if check and check in other_labels:
            issues.append(f'  - \"{check}\" 与 {s} 页面冲突')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

---

### N5 节标题无 Wikilink（CONSTITUTION §4.2）

```bash
grep -n "^#.*\[\[" <文件路径> && echo "违规" || echo "OK"
```

（注：与 N2 标题行检测共用，可合并执行）

---

### N6 YAML 特殊字符（CONSTITUTION §5.3）

**规则**：自由文本字段（`description`、`label` 等）值含冒号或引号时，必须用单引号包裹。

**检测**：

```bash
python3 -c "
import pathlib, sys, re
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
if not txt.startswith('---'):
    exit()
raw = txt.split('---')[1]
issues = []
for i, line in enumerate(raw.splitlines(), 1):
    # 含冒号但未用引号包裹的 value（排除列表行和空值）
    m = re.match(r'^([a-z_]+):\s+([^\'\"\[\{].*:.+)$', line)
    if m:
        issues.append(f'  - fm line {i}: {line.strip()!r} 含冒号，建议用单引号包裹值')
    # 含双引号未用单引号包裹
    m2 = re.match(r'^([a-z_]+):\s+\"(.*)\"$', line)
    if m2:
        issues.append(f'  - fm line {i}: {line.strip()!r} 建议改为单引号包裹')
print('\n'.join(issues) if issues else 'OK')
" <文件路径>
```

---

## 输出格式

```
norm-check: <文件路径>
层级: L1 CONSTITUTION / L2 CLAUDE.md / L3 LAW.md

✓ N1 PN 引注格式  （0 问题）
✗ N2 Wikilink 形式（2 问题）
  - line 47: [[alan-turing]] 疑似 slug 形式，建议改为 label 形式
  - line 51: [[dartmouth-conference]] 疑似 slug 形式，建议改为 label 形式
✓ N3 Frontmatter 完整性（0 问题）
✓ N4 Label 唯一性（0 问题）
✓ N5 节标题无 wikilink（0 问题）
✓ N6 YAML 特殊字符（0 问题）

总计：2 项需修复，4 项通过
```

---

## 与现有工具的关系

| 工具 | 职责 |
|------|------|
| CHK1/CHK2 | 针对人物/参考页的内容质量检查（内容深度、节结构） |
| CHK5（本基因） | 跨层级规范合规检查，适用所有页面类型 |
| butler SCN | 全 wiki 扫描；CHK5 针对单文档，可嵌入 enrich/add_page/edit_page |

---

## 集成建议

在 `add_page.py` 和 `edit_page.py` 完成写入后，可将 CHK5 作为后置警告步骤调用。检查结果仅输出警告，不阻断流程。

```bash
# 建议在 add_page.py / edit_page.py 完成后调用（非强制）
python3 wiki/scripts/add_page.py <slug> - ... && \
  echo "[CHK5 norm-check 可选后置检查]"
```
