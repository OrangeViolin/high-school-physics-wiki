---
id: CHK5-page-content-compliance
wu: 20
diff_limit: 仅报告，不修改文件
scope: general
applicable: true
tags: []
born: 2026-05-18
---

# CHK5 project-doc-compliance — 项目文档与 Gene 文件合规检查

**定义**：对项目文档（`CLAUDE.md`、`LAW.md`、`README.md`、`CHANGELOG.md`）和 gene 定义文件执行合规检查，验证**目录结构约定**、**项目约定陈述完整性**、**gene frontmatter 字段规范**。

**适用对象**：项目配置文档和 `skills/gene/` 下的基因文件。Wiki 页面请使用 CHK6。

**原则**：只报告，不修改文件。

---

## 检查分支

根据目标文件类型自动选择检查集：

| 文件 | 执行检查项 |
|------|-----------|
| `CLAUDE.md` | D1 必要节存在、D2 项目约定陈述、D3 命名规约 |
| `LAW.md` | D4 必要章节存在、D2 项目约定陈述、D3 命名规约 |
| `README.md` / `CHANGELOG.md` | D3 命名规约 |
| gene 文件（`*/*.md` in `skills/gene/`） | G1–G6 frontmatter 规范 |
| 其他 `.md` | D3 命名规约 |

---

## D 组：项目文档检查

### D1 CLAUDE.md 必要节（CONSTITUTION §0.5）

**规则**：`CLAUDE.md` 必须说明以下内容（可用不同节标题，但内容须覆盖）：
- `MEMEX_ROOT` 位置
- 引用了哪些共享 skills
- 本 wiki 特定规范（PN 映射、页面类型）

**检测**：

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
issues = []
if not re.search(r'MEMEX_ROOT', txt):
    issues.append('  - D1: 未声明 MEMEX_ROOT 位置')
if not re.search(r'skill|\.claude/skills', txt, re.I):
    issues.append('  - D1: 未说明引用的共享 skills')
if not re.search(r'PN|段落号|paragraph.number', txt, re.I):
    issues.append('  - D1: 未定义 PN 映射范围')
if not re.search(r'type|页面类型', txt):
    issues.append('  - D1: 未说明页面类型约定')
print('\n'.join(issues) if issues else 'OK')
```

---

### D2 项目约定陈述完整性

**规则**：`CLAUDE.md` 和 `LAW.md` 中的约定陈述须明确，不得仅凭指向其他文件含糊带过。具体检查：
- 端口号已声明（CONSTITUTION §0.7）
- 有 commit 消息规范说明（CONSTITUTION §6）
- butler 中文名使用"管家"（CONSTITUTION §13.1）

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
issues = []
# 端口约定（LAW.md 或 CLAUDE.md 应含端口信息）
if not re.search(r'端口|port|:\s*[0-9]{4,5}', txt, re.I):
    issues.append('  - D2: 未声明本地预览端口（CONSTITUTION §0.7）')
# commit 规范
if not re.search(r'commit|提交', txt, re.I):
    issues.append('  - D2: 未说明 commit 消息规范')
# butler 中文名
if re.search(r'但丁|但尔', txt):
    issues.append('  - D2: 发现禁止用名"但丁/但尔"，中文语境应用"管家"（CONSTITUTION §13.1）')
print('\n'.join(issues) if issues else 'OK')
```

---

### D3 命名规约（CONSTITUTION §13.1）

**规则**：中文文本中 butler 必须称"管家"，禁止"但丁"或"但尔"；代码/路径中保留英文 `butler`。

```bash
grep -n "但丁\|但尔" <文件路径> | sed 's/^/  - D3: /' || echo "OK"
```

---

### D4 LAW.md 必要章节

**规则**：`LAW.md` 应包含以下信息域（章节名可不同，但内容须覆盖）：
- 端口号
- corpus 路径
- PN 映射
- 禁止操作（deny 列表或操作限制）

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
issues = []
checks = [
    (r'端口|port|:[0-9]{4}', '端口号'),
    (r'corpus', 'corpus 路径'),
    (r'PN|段落号|paragraph', 'PN 映射'),
    (r'禁止|deny|不得|不允许', '禁止操作'),
]
for pat, label in checks:
    if not re.search(pat, txt, re.I):
        issues.append(f'  - D4: LAW.md 未包含"{label}"信息域')
print('\n'.join(issues) if issues else 'OK')
```

---

### D5 目录结构约定（CONSTITUTION §0.2）

**规则**：当检查 wiki 根目录时，验证宪法规定的关键目录/文件存在。

```python
import sys, pathlib
root = pathlib.Path(sys.argv[1])  # 传入 wiki 根目录路径
REQUIRED = [
    ('CLAUDE.md',       '入口文件'),
    ('LAW.md',          '本地法律'),
    ('corpus/',         '原文语料目录'),
    ('local/config.md', '项目基础配置'),
    ('.claude/settings.json', 'Claude 权限设置'),
]
issues = []
for rel, desc in REQUIRED:
    if not (root / rel).exists():
        issues.append(f'  - D5: 缺少 {rel}（{desc}）')
print('\n'.join(issues) if issues else 'OK')
```

---

## G 组：Gene 文件 Frontmatter 检查

### G1 必填字段存在

**规则**：gene 文件必须含 `id`（或 `name`）、`wu`、`scope`、`applicable`、`tags`。

```python
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
txt = path.read_text()
if not txt.startswith('---'):
    print('  - G1: 缺少 frontmatter'); exit()
raw = txt.split('---', 2)[1]
try:
    fm = yaml.safe_load(raw)
except Exception as e:
    print(f'  - G1: YAML 解析失败: {e}'); exit()
issues = []
if 'id' not in fm and 'name' not in fm:
    issues.append('  - G1: 缺少 id 或 name 字段')
for f in ['wu', 'scope', 'applicable', 'tags']:
    if f not in fm:
        issues.append(f'  - G1: 缺少 {f} 字段')
print('\n'.join(issues) if issues else 'OK')
```

---

### G2 id 与文件名一致

**规则**：若使用 `id` 字段，其值必须与文件名（去 `.md`）完全一致。

```python
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
raw = path.read_text().split('---', 2)
if len(raw) < 3: exit()
try:
    fm = yaml.safe_load(raw[1])
except Exception: exit()
if fm and 'id' in fm and fm['id'] != path.stem:
    print(f'  - G2: id "{fm["id"]}" 与文件名 "{path.stem}" 不符')
else:
    print('OK')
```

---

### G3 scope 合法值

**规则**：`scope` 必须为预定义值之一。

```python
import yaml, pathlib, sys
VALID = {'general','classical-chinese','literary-fiction','sci-fi','academic-text','memex-admin','cjk-only'}
path = pathlib.Path(sys.argv[1])
raw = path.read_text().split('---', 2)
if len(raw) < 3: print('OK'); exit()
try:
    fm = yaml.safe_load(raw[1])
except Exception: print('OK'); exit()
scope = fm.get('scope', '') if fm else ''
if scope and scope not in VALID:
    print(f'  - G3: scope 非法值 {scope!r}，合法值: {", ".join(sorted(VALID))}')
else:
    print('OK')
```

---

### G4 applicable 为布尔值

**规则**：`applicable` 必须为 `true` 或 `false`，不接受 `'partial'`、`'full'`、`'conditional'` 等字符串。

```python
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
raw = path.read_text().split('---', 2)
if len(raw) < 3: print('OK'); exit()
try:
    fm = yaml.safe_load(raw[1])
except Exception: print('OK'); exit()
v = (fm or {}).get('applicable')
if v is not None and not isinstance(v, bool):
    print(f'  - G4: applicable 应为 true/false，实为: {v!r}')
else:
    print('OK')
```

---

### G5 wu 为数字

**规则**：`wu` 字段必须为整数。

```python
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
raw = path.read_text().split('---', 2)
if len(raw) < 3: print('OK'); exit()
try:
    fm = yaml.safe_load(raw[1])
except Exception: print('OK'); exit()
v = (fm or {}).get('wu')
if v is not None and not isinstance(v, (int, float)):
    print(f'  - G5: wu 应为数字，实为: {v!r}')
else:
    print('OK')
```

---

### G6 tags 为列表

**规则**：`tags` 字段必须为列表（可为空列表 `[]`）。

```python
import yaml, pathlib, sys
path = pathlib.Path(sys.argv[1])
raw = path.read_text().split('---', 2)
if len(raw) < 3: print('OK'); exit()
try:
    fm = yaml.safe_load(raw[1])
except Exception: print('OK'); exit()
v = (fm or {}).get('tags')
if v is not None and not isinstance(v, list):
    print(f'  - G6: tags 应为列表，实为: {v!r}')
else:
    print('OK')
```

---

### G7 路径约定（wiki 实例路径）

**规则**：gene 文件中禁止出现 `wiki/public` 路径。
正确路径为 `docs/wiki/`（由 `page_utils.get_public()` 定义）。
`wiki/public` 是旧路径，在某些 wiki 实例（如 aima）不存在，只靠软链兼容，不得在新 gene 中写入。

```bash
if grep -n "wiki/public" "$1" 2>/dev/null; then
  echo "  - G7: 使用了禁止路径 wiki/public，应改为 docs/wiki/"
else
  echo "OK"
fi
```

### G8 `:::` 块开启行空格

**规则**：gene 文件中生成的 `:::` 块开启行，`:::` 与块类型名之间必须有空格。
`:::query`（无空格）会导致 `semantic-block` 解析静默失效（CONSTITUTION §2.2）。

```bash
if grep -n "^:::[a-zA-Z]" "$1" 2>/dev/null; then
  echo "  - G8: ::: 与块类型名之间缺少空格，应写为 '::: type'"
else
  echo "OK"
fi
```

---

## 输出格式

**对 CLAUDE.md / LAW.md：**

```
project-doc-compliance: CLAUDE.md
层级: CONSTITUTION §0.2 §0.5 §0.7 §6 §13.1

✓ D1 必要节存在      （0 问题）
✗ D2 项目约定陈述    （1 问题）
  - D2: 未声明本地预览端口（CONSTITUTION §0.7）
✓ D3 命名规约        （0 问题）
✓ D5 目录结构        （0 问题）

总计：1 项需修复，3 项通过
```

**对 gene 文件：**

```
project-doc-compliance: CHK5-page-content-compliance.md
层级: gene frontmatter 规范

✓ G1 必填字段存在    （0 问题）
✓ G2 id 与文件名一致 （0 问题）
✓ G3 scope 合法值    （0 问题）
✗ G4 applicable 布尔 （1 问题）
  - G4: applicable 应为 true/false，实为: 'conditional'
✓ G5 wu 为数字       （0 问题）
✓ G6 tags 为列表     （0 问题）
✓ G7 路径约定        （0 问题）

总计：1 项需修复，6 项通过
```

---

## 与现有工具的关系

| 工具 | 职责 |
|------|------|
| CHK5（本基因） | 项目文档和 gene 文件合规（目录结构、约定陈述、frontmatter） |
| CHK6 | wiki 页面全量合规（结构 N1–N6 + 内容 C1–C8） |
| /comply skill | CHK6 的 Claude 入口 |
| SAF1 | 新项目安全配置（deny 列表、Git 安全） |
