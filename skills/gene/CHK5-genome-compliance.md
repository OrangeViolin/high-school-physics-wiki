---
id: CHK5-genome-compliance
group: CHK
wu: 25
diff_limit: 仅报告，不修改文件
scope: general
applicable: true
tags: [detect, audit, format, gate]
born: 2026-05-18
sources: [memex]
---

# CHK5 genome-compliance — 基因组合规检查

**定义**：对基因组文件（gene、skill、law、spec 等定义系统行为的规范文件）及项目 Python 脚本执行合规检查，发现**语义问题**（过时引用、逻辑矛盾、违宪违法）以及 **frontmatter 字段规范**问题。

**适用对象**：`skills/gene/`、`skills/SKILL_*.md`、`local/`、`ref/spec/` 等基因组文件，以及 `wiki/scripts/*.py` 等项目脚本。Wiki 页面请使用 CHK6。

**原则**：只报告，不修改文件。

---

## 检查分支

| 文件 | 执行检查项 |
|------|-----------|
| 所有文件 | T 过时错误 + L 逻辑错误 + V 违宪违法（语义检查） |
| `CLAUDE.md` | D1 必要节存在、D2 项目约定陈述、D3 命名规约 |
| `LAW.md` | D4 必要章节存在、D2 项目约定陈述、D3 命名规约 |
| gene/skill 文件（`skills/gene/*.md`、`skills/SKILL_*.md`） | G1–G6 frontmatter 规范 + S1–S5 内容时效 + GS1–GS3 配套脚本检查 |
| Python 脚本（`wiki/scripts/*.py` 等） | T 组重点检查函数签名、模块导入、硬编码路径；SC1–SC3 调用基因上位法检查 |
| 有对应 `*.spec.md` 的文件（如 `BIRTH.md`、`GROW.md`） | P1–P4 Spec 上位法检查（覆盖完整性、实例化逻辑、前后一致性、编号结构） |
| 其他 `.md` | D3 命名规约 |

---

## T 组：过时错误（语义检查）

**目标**：找出文档中**不再符合项目当前实际状态**的内容。

执行前建立项目现状快照（按需读取相关文件）：
- `skills/gene/README.md` — 当前有效基因列表及编号
- `wiki/scripts/` — 当前存在的脚本文件名及函数签名
- `.claude/skills/` — 当前可用 skill 列表
- `ref/spec/` — 当前 spec 文件列表

对照快照，在被审文件中寻找：

- **引用了已不存在或已改名的基因**：如某 PRE/COR/CHK/SCN 编号已废弃、合并或重命名
- **引用了已不存在或已迁移的脚本**：脚本文件名、函数名、参数签名已变更；或 import 的模块路径已变化
- **引用了已不存在或已迁移的路径**：目录结构、配置文件路径已发生变化
- **引用了已废弃的 skill**：调用方式、命令名、参数已变更
- **引用了已被替代的 spec**：ref/spec/ 下已删除或重构的规范文件
- **描述某功能"尚未实现"或"待完成"，但该功能实际上已存在**
- **脚本文件本身**：调用了已不存在的函数、导入了已改名的模块、硬编码了已变更的路径

每处报告：文档写了什么 → 实际现状是什么 → 建议修正方向。

> T 组与 S1–S3 的区别：S 组是可用正则/脚本自动检测的已知过时模式；T 组是需要 LLM 对照项目现状做语义判断的开放式过时问题。两者互补，不重复报告。

---

## L 组：逻辑错误（语义检查）

**目标**：找出文档**自身内部的逻辑一致性问题**，不依赖外部文件判断。

寻找：

- **前后不一致**：同一文档中对同一对象（路径、变量名、参数、步骤编号）的描述相互矛盾
- **步骤跳跃**：流程中某步骤依赖的前置条件在前文未被建立，或步骤间有隐含的依赖关系未说明
- **条件与结论不匹配**：规则的触发条件与对应的处理结果之间存在逻辑断层
- **示例与规则不符**：文档中的示例代码、示例输出或示例场景与正文描述的规则不一致
- **范围声明与实际内容不符**：文档声称覆盖某范围，但实际只处理了其中一部分

每处报告：哪两处内容矛盾 → 矛盾点 → 哪一处表述更可能正确。

---

## V 组：违宪违法（语义检查）

**目标**：找出文档中违反 `CONSTITUTION.md` 或本项目 `LAW.md` 规范的内容。

执行前读取 `CONSTITUTION.md` 全文，以及 `LAW.md`（若存在）。

检查文档中是否：

- **描述或指导了违反核心铁律的操作**：如直接操作 memex 路径、绕过 hook、使用 `git add -A`、overwrite 已有内容（§1）
- **违反命名规约**：如用"但丁"代替"管家"，或其他 §13 及 LAW.md 中的命名约定（与 D3 互补：D3 做正则扫描，V 组做语义判断）
- **违反工具链约束**：如描述用 Edit/Write 直接写 wiki 页面（应用 add_page.py/edit_page.py，§2）
- **违反 PN 或 wikilink 格式规定**：错误示范或错误指导（§3、§4）
- **违反 LAW.md 专属规则**：本 wiki 特有的类型定义、范围约定、语言约定等

每处报告：引用具体条款（§X.X）→ 原文写了什么 → 应如何修正。

---

## P 组：Spec 上位法检查

> **法源依据**：在六层法源体系（`ref/spec/sys-norm-hierarchy.md`）中，spec（L4）是被检查文件的上位法。本组将这一原则实例化为具体的逐条比对检查。

**触发条件**：当被检查文件（如 `BIRTH.md`、`GROW.md`）在 memex 根目录存在同名 `*.spec.md` 时自动触发（`BIRTH.md` → `BIRTH.spec.md`，`GROW.md` → `GROW.spec.md`）。

**调用方式**：
- 全文检查：`/comply BIRTH.md`（对照整份 spec）
- 章节检查：`/comply BIRTH.md Phase 3`（仅对照 spec 中 Phase 3 部分）

**执行步骤**：
1. 确定 spec 文件路径（`$MEMEX_ROOT/<BASENAME>.spec.md`）
2. 若指定章节，定位 spec 中该章节范围；否则检查全文
3. 将被检查文件中对应章节与 spec 逐条比对，执行 P1–P4

---

### P1 覆盖完整性

**目标**：检查被检查文件是否遗漏了 spec 对应章节中的要求。

寻找：

- **spec 有明确要求，被检查文件完全缺失**：某 Phase/步骤在 spec 中有具体子步骤或检查项，但在 `BIRTH.md`/`GROW.md` 对应位置找不到对应内容
- **spec 有条件分支，被检查文件忽略了某些分支**：spec 写了"若 X 则 Y，若 Z 则 W"，被检查文件只覆盖了一种情况
- **spec 有显式的前置条件、前置检查或前置文件，被检查文件未体现**

每处报告：spec 第几行/哪个步骤 → 在被检查文件的哪个位置找不到对应内容 → 遗漏性质（完全缺失 / 覆盖不完整 / 分支缺失）。

---

### P2 实例化逻辑漏洞

**目标**：检查被检查文件在将 spec 要求实例化为具体操作时，是否引入了逻辑断层或操作歧义。

寻找：

- **步骤依赖缺失**：被检查文件的某步骤依赖的产出物（文件、变量、状态）在前序步骤中尚未建立
- **spec 要求精确操作，但被检查文件描述模糊**：如 spec 要求运行具体脚本，被检查文件只写"执行导入脚本"而未指明脚本名或参数
- **顺序颠倒**：被检查文件中的步骤顺序与 spec 要求不符，且该顺序影响正确性（非等价重排）
- **spec 强制要求某操作（"必须"/"不得"），被检查文件将其降级为可选**

每处报告：spec 要求是什么 → 被检查文件如何实例化 → 漏洞性质（依赖缺失 / 描述模糊 / 顺序问题 / 强制降级）。

---

### P3 前后一致性

**目标**：检查被检查文件内同名概念、路径、参数在不同章节间是否一致，以及与 spec 描述是否对齐。

寻找：

- **同一术语/路径在不同章节描述不同**：如 Phase 1 写 `corpus/raw/`，Phase 4 写 `corpus/source/`，且 spec 只定义了一种
- **Phase 编号不连续或有重复**：如 Phase 3 之后直接跳到 Phase 5，或出现两个 Phase 3
- **前章承诺的产出物，后章未使用或描述已变**：如 Phase 2 说"生成 `config.json`"，Phase 3 却读取 `settings.json`
- **spec 在某 Phase 定义了变量/常量，被检查文件后续章节沿用了不同值**

每处报告：哪两处内容不一致 → 不一致性质 → spec 的定义是什么。

---

### P4 编号与结构错误

**目标**：检查被检查文件的编号体系、层级结构是否与 spec 一致。

寻找：

- **Phase/步骤编号错误**：编号跳跃、重复、字母序错乱（如 Phase 4-A 之后出现 Phase 4-C，跳过 4-B）
- **层级不匹配**：spec 用三级标题（`###`）的步骤，被检查文件压平为二级，导致结构层次丢失
- **spec 规定了必要的节标题，被检查文件改了标题名导致语义漂移**：如 spec 要求节名为"章节导入"，被检查文件改为"内容导入"
- **检查项格式错误**：spec 要求的 `- [ ]` 待办格式缺失，或 `- [x]` 误标了未完成步骤

每处报告：spec 要求的编号/结构 → 被检查文件的实际编号/结构 → 错误类型。

---

## SC 组：Script 调用基因上位法检查

> **法源依据**：在六层法源体系（`ref/spec/sys-norm-hierarchy.md`）中，gene（L5）是脚本（L6）的上位法。本组将这一原则实例化为具体检查。

**触发条件**：被检查文件为项目脚本（`wiki/scripts/*.py` 等），且在 `skills/gene/` 中能找到引用该脚本文件名的 gene。

**原则**：调用某脚本的 gene 即为该脚本的**上位法**——gene 描述的函数签名、输入输出格式、调用约定，是脚本必须遵守的规范。

**执行步骤**：
1. 取被检查脚本的文件名（如 `build_pn_source.py`），在 `skills/gene/` 中 grep 出所有引用它的 gene
2. 若无调用基因，SC 组跳过（不报错）
3. 若找到一个或多个调用基因，读取其中对该脚本的描述（函数名、参数、输入输出格式、调用示例）
4. 对照描述，检查脚本实际实现，执行 SC1–SC3

---

### SC1 函数签名符合调用基因期望

**目标**：调用基因中提到的函数名/参数，在脚本中必须存在且签名一致。

寻找：
- 基因中出现的函数名在脚本中不存在或已改名
- 基因描述的参数数量/类型与脚本实际签名不符
- 基因中给出的调用示例（如命令行参数）与脚本实际 `argparse` 定义不匹配

每处报告：基因第几行描述了什么 → 脚本实际是什么 → 不一致性质。

---

### SC2 输入输出格式符合调用基因期望

**目标**：脚本的输入格式（读取的文件类型/结构）和输出格式（写入文件、返回值、副作用）须与调用基因描述一致。

寻找：
- 基因描述输出为 JSON，脚本实际写出其他格式
- 基因描述输出字段（如 `key = PN`，`value = 纯文本段落`），脚本实际字段名或结构不同
- 基因描述"输出到 `data/xxx.json`"，脚本实际写入其他路径

每处报告：基因描述的格式/路径 → 脚本实际的格式/路径 → 建议修正方向。

---

### SC3 调用约定符合调用基因期望

**目标**：脚本的调用方式（环境变量读取、路径解析方式、CLI 入口）须与调用基因中的调用示例一致。

寻找：
- 基因示例用 `python3 "$MEMEX_ROOT/wiki/scripts/xxx.py"`，脚本内部却不从环境变量读取 `MEMEX_ROOT`，导致路径解析失效
- 基因示例传入特定命令行参数，脚本未声明对应参数
- 基因要求脚本幂等可重跑，但脚本对已存在的输出文件无覆盖保护

每处报告：基因约定是什么 → 脚本的实际行为 → 风险或建议。

---

## GS 组：Gene 配套脚本检查

**触发条件**：被检查文件为 gene（`skills/gene/*.md`），且文件中出现脚本文件名引用（含 `.py` 后缀的标识符）。

**原则**：gene 描述的执行方法中引用的脚本是该 gene 的**下位法实现**。gene 有义务与脚本保持一致；脚本不存在或行为偏离 gene 描述，均属合规问题。

**执行步骤**：
1. 从 gene 文件中提取所有 `.py` 脚本引用：`grep -oP '[a-zA-Z0-9_]+\.py'`
2. 过滤明显属于示例/模板的引用（所在行含 `<>`、`{{}}`、`# 示例`、`# 例如`）
3. 对每个提取到的脚本名，在项目 `wiki/scripts/` 目录中查找（`find wiki/scripts/ -name <脚本名>`）
4. 若脚本不存在，报告 GS1；若存在，读取脚本执行 GS2/GS3

---

### GS1 配套脚本存在性

**目标**：gene 执行方法中引用的脚本均已在 `wiki/scripts/` 中创建。

寻找：
- gene 中明确作为**主执行路径**调用的脚本（非"待创建"、非"可选"标注）在 `wiki/scripts/` 中不存在
- gene 正文中注明"尚未创建"但未作为可选项的脚本

每处报告：gene 第几行引用了哪个脚本 → 脚本实际不存在 → 是否有备选人工路径。

> 注：若 gene 已用"有脚本的话"、`# 待创建` 等措辞标注为待实现，降级为 T 过时警告而非 GS1 错误。

---

### GS2 脚本签名与 gene 描述一致

**目标**：脚本暴露的函数名、命令行参数须与 gene 中的调用示例一致。

方法与 SC1 相同（gene 为上位法，脚本为被检查对象）：
- gene 给出的调用示例（如 `python3 wiki/scripts/foo.py --dir docs/wiki/pages/`）中的参数，在脚本 `argparse` 定义中必须存在
- gene 中描述的函数名（如"调用 `build_index()` 函数"）在脚本中必须能找到

每处报告：gene 描述了什么 → 脚本实际暴露的接口是什么 → 不一致性质。

---

### GS3 脚本输入输出与 gene 描述一致

**目标**：脚本读取的文件路径、写出的文件路径及数据格式须与 gene 描述一致。

方法与 SC2/SC3 相同：
- gene 说"输出到 `data/foo.json`，key = PN，value = 文本"，脚本实际写出的路径和结构须一致
- gene 说"读取 `local/config.md` 的 `CORPUS_PATH` 字段"，脚本须有对应的读取逻辑

每处报告：gene 描述的输入/输出 → 脚本实际行为 → 建议修正方向。

---

## D 组：项目文档检查

### D1 CLAUDE.md 必要节（CONSTITUTION §1.5）

**规则**：`CLAUDE.md` 必须说明以下内容（可用不同节标题，但内容须覆盖）：
- `MEMEX_ROOT` 位置
- 引用了哪些共享 skills
- 本 wiki 特定规范（PN 映射、页面类型）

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
- 端口号已声明（CONSTITUTION §1.7）
- 有 commit 消息规范说明（CONSTITUTION §五）
- butler 中文名使用"管家"（CONSTITUTION §17.1）

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
issues = []
if not re.search(r'端口|port|:\s*[0-9]{4,5}', txt, re.I):
    issues.append('  - D2: 未声明本地预览端口（CONSTITUTION §1.7）')
if not re.search(r'commit|提交', txt, re.I):
    issues.append('  - D2: 未说明 commit 消息规范')
if re.search(r'但丁|但尔', txt):
    issues.append('  - D2: 发现禁止用名"但丁/但尔"，中文语境应用"管家"（CONSTITUTION §17.1）')
print('\n'.join(issues) if issues else 'OK')
```

---

### D3 命名规约（CONSTITUTION §17.1）

**规则**：中文文本中 butler 必须称"管家"，禁止"但丁"或"但尔"；代码/路径中保留英文 `butler`。

```bash
grep -n "但丁\|但尔" "$1" | sed 's/^/  - D3: /' || echo "OK"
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

### D5 目录结构约定（CONSTITUTION §1.2）

**规则**：当检查 wiki 根目录时，验证宪法规定的关键目录/文件存在。

```python
import sys, pathlib
root = pathlib.Path(sys.argv[1])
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

## G 组：Gene Frontmatter 规范检查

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

**规则**：`applicable` 必须为 `true` 或 `false`，不接受字符串。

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

## S 组：Skill/Gene 内容时效检查

> 本组检查从实际纠错经验提炼，发现基因组文件中最常见的陈腐内容问题。

### S1 过时路径

**规则**：基因组文件中禁止出现 `wiki/public` 路径。正确路径为 `docs/wiki/`（`page_utils.get_public()`）。

```bash
if grep -n "wiki/public" "$1" 2>/dev/null; then
  echo "  - S1: 使用了过时路径 wiki/public，应改为 docs/wiki/"
else
  echo "OK"
fi
```

---

### S2 硬编码项目特定值

**规则**：基因组文件是共享的，不得内嵌任何 wiki 实例专属值：
- corpus 文件名（如 `人工智能简史3版定.md`、`aima4.md`）
- 硬编码 WU 上限（应从 `local/config/butler.json` 读取）
- 硬编码端口号（应从 `local/config.md` 的 `PORT` 字段读取）

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
issues = []
# corpus 文件名（中文字符路径 或 已知实例文件名）
if re.search(r'corpus/[^\s]*[一-鿿][^\s]*\.(?:md|txt)', txt):
    issues.append('  - S2: 疑似硬编码 corpus 文件名，应从 local/config.md 读取 CORPUS_PATH')
# 硬编码 WU 上限表述
if re.search(r'≤\s*\d+\s*WU|每轮[^。\n]{0,10}\d{2,3}\s*WU', txt):
    issues.append('  - S2: 疑似硬编码 WU 上限，应从 local/config/butler.json 读取')
print('\n'.join(issues) if issues else 'OK')
```

---

### S3 过时基因/工具引用

**规则**：基因组文件中不应出现已废弃的工具名或旧命名：

| 过时引用 | 替代 |
|---------|------|
| `ln2pn.py` | `corpus_search.py` 关键词直查 |
| `D1 discover` | `SCN1-discover` |
| `housekeeping_queue.md` | 已合并入单一 `queue.md` |
| `create-page` / `enrich-page` | 已被对应 gene 取代（W2 A 组旧动作名） |
| 动作代码 `A1`/`B2`/`C2` 等单字母+数字 | 三字母基因代码如 `ADD3`/`QUO1`/`LNK8` |

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
STALE = [
    (r'\bln2pn\.py\b',            'ln2pn.py 已被 corpus_search.py 取代'),
    (r'\bD1\s+discover\b',        'D1 discover 旧命名，应为 SCN1-discover'),
    (r'\bhousekeeping_queue\.md\b','housekeeping_queue.md 已合并入 queue.md'),
    (r'\bcreate-page\b',          'create-page 旧动作名，已被对应 gene 取代'),
    (r'\benrich-page\b',          'enrich-page 旧动作名，已被对应 gene 取代'),
    (r'\b[A-Z]\d+\s+[\w-]+\s*\|', '疑似旧动作代码格式（如 A1/B2），应改用三字母基因代码'),
]
issues = []
for pat, msg in STALE:
    for i, line in enumerate(txt.splitlines(), 1):
        if re.search(pat, line):
            issues.append(f'  - S3: line {i}: {msg}')
            break
print('\n'.join(issues) if issues else 'OK')
```

---

### S4 PN 格式描述合规

**规则**：基因组文件中若包含 PN 格式说明，须符合当前规范（`ref/spec/data-pn.md`）：
- NNN 和 PPP 均支持 3–4 位（`\d{3,4}`）
- 括号类型须关联 `WIKI_LANG`（中文全角 `（）`、英文半角 `()`）

```python
import re, sys, pathlib
txt = pathlib.Path(sys.argv[1]).read_text()
# 只对包含 PN 格式说明的文件做检查
if not re.search(r'NNN-PPP|段落号|PN.*格式', txt):
    print('OK'); exit()
issues = []
if not re.search(r'3.{0,5}4\s*位|\d{3,4}|四位', txt):
    issues.append('  - S4: PN 格式说明未提及 3–4 位兼容（\\d{3,4}）')
if not re.search(r'WIKI_LANG|全角.*半角|zh.*en', txt):
    issues.append('  - S4: PN 括号类型未关联 WIKI_LANG')
print('\n'.join(issues) if issues else 'OK')
```

---

### S5 `:::` 块开启行空格

**规则**：`:::` 与块类型名之间必须有空格。`:::query`（无空格）会导致解析静默失效（CONSTITUTION §13.2）。

```bash
if grep -n "^:::[a-zA-Z]" "$1" 2>/dev/null; then
  echo "  - S5: ::: 与块类型名之间缺少空格，应写为 '::: type'"
else
  echo "OK"
fi
```

---

## 输出格式

**对有对应 spec 的文件（如 BIRTH.md、GROW.md）：**

```
genome-compliance: BIRTH.md  [对照 BIRTH.spec.md · Phase 4]
层级: 语义检查 + Spec 上位法检查

✓ T 过时错误          （0 问题）
✓ L 逻辑错误          （0 问题）
✓ V 违宪违法          （0 问题）
✗ P1 覆盖完整性       （2 问题）
  - P1: Phase 4-A spec §L23: epub post-import 流水线中 `build_section_anchor_map.py` 步骤在 BIRTH.md 缺失
  - P1: Phase 4-A spec §L31: 条件分支"非 epub 来源可跳过"在 BIRTH.md 未体现
✗ P2 实例化逻辑漏洞   （1 问题）
  - P2: Phase 4-B 的 generate_toc.py 要求 `pn_prefix` 已就绪，但 Phase 5（PN 标注）排在 Phase 4 之后，依赖未建立
✓ P3 前后一致性       （0 问题）
✗ P4 编号与结构错误   （1 问题）
  - P4: Phase 4-A 之后直接出现 Phase 4-C，缺少 4-B 节标题

总计：4 项需修复，3 项通过
```

**对 gene/skill 文件：**

```
genome-compliance: skills/gene/PRE6-corpus-linebreak-repair.md
层级: 语义检查 + gene frontmatter + 内容时效

✗ T 过时错误          （1 问题）
  - T: line 42: repair_chapter_with_sync 已不存在，应为 repair_corpus_chapter
✓ L 逻辑错误          （0 问题）
✓ V 违宪违法          （0 问题）
✓ G1 必填字段存在     （0 问题）
✓ G2 id 与文件名一致  （0 问题）
✓ G3 scope 合法值     （0 问题）
✓ G4 applicable 布尔  （0 问题）
✓ G5 wu 为数字        （0 问题）
✓ G6 tags 为列表      （0 问题）
✓ S1 过时路径         （0 问题）
✓ S2 硬编码项目值     （0 问题）
✗ S3 过时引用         （1 问题）
  - S3: line 64: ln2pn.py 已被 corpus_search.py 取代
✓ S4 PN 格式说明      （0 问题）
✓ S5 ::: 块空格       （0 问题）

总计：2 项需修复，13 项通过
```

**对 CLAUDE.md / LAW.md：**

```
genome-compliance: CLAUDE.md
层级: 语义检查 + CONSTITUTION §1.2 §1.5 §1.7 §五 §17.1

✓ T 过时错误          （0 问题）
✓ L 逻辑错误          （0 问题）
✓ V 违宪违法          （0 问题）
✓ D1 必要节存在       （0 问题）
✗ D2 项目约定陈述     （1 问题）
  - D2: 未声明本地预览端口（CONSTITUTION §1.7）
✓ D3 命名规约         （0 问题）
✓ D5 目录结构         （0 问题）

总计：1 项需修复，6 项通过
```

---

## 与现有工具的关系

| 工具 | 职责 |
|------|------|
| CHK5（本基因） | 基因组合规检查（语义 T/L/V + frontmatter G1–G6 + 内容时效 S1–S5 + spec 上位法 P1–P4 + script 调用基因上位法 SC1–SC3 + gene 配套脚本 GS1–GS3） |
| CHK6 | wiki 页面全量合规（结构 N1–N6 + 内容 C1–C8） |
| /comply skill | 三类语义检查的 Claude 入口（基因组文件对应 CHK5；wiki 页面额外执行 CHK6 的 C1–C8） |
| `ref/spec/sys-norm-hierarchy.md` | 六层法源体系定义，所有上位法检查的法源依据 |
| SAF1 | 新项目安全配置（deny 列表、Git 安全） |
| BIRTH.spec.md | BIRTH.md 的上位法；P 组检查时作为参照基准 |
| GROW.spec.md | GROW.md 的上位法；P 组检查时作为参照基准 |
