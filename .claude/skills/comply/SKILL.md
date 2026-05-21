---
name: comply
description: 对任意项目文件（gene、spec、skill、script、wiki页面等）执行三类语义检查：过时错误（不再符合项目现状）、逻辑错误（文件内部自相矛盾）、违宪违法（违反CONSTITUTION.md或LAW.md）。wiki页面额外执行C1–C8格式检查。只报告，不修改文件。当用户说 /comply <文件路径> 时触发。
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

---

## 第一类：过时错误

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

---

## 第二类：逻辑错误

**目标**：找出文档**自身内部的逻辑一致性问题**，不依赖外部文件判断。

寻找：

- **前后不一致**：同一文档中对同一对象（路径、变量名、参数、步骤编号）的描述相互矛盾
- **步骤跳跃**：流程中某步骤依赖的前置条件在前文未被建立，或步骤间有隐含的依赖关系未说明
- **条件与结论不匹配**：规则的触发条件与对应的处理结果之间存在逻辑断层
- **示例与规则不符**：文档中的示例代码、示例输出或示例场景与正文描述的规则不一致
- **范围声明与实际内容不符**：文档声称覆盖某范围，但实际只处理了其中一部分

每处报告：哪两处内容矛盾 → 矛盾点 → 哪一处表述更可能正确。

---

## 第三类：违宪违法

**目标**：找出文档中违反 `CONSTITUTION.md` 或本项目 `LAW.md` 规范的内容。

执行前读取 `CONSTITUTION.md` 全文，以及 `LAW.md`（若存在）。

检查文档中是否：

- **描述或指导了违反核心铁律的操作**：如直接操作 memex 路径、绕过 hook、使用 `git add -A`、overwrite 已有内容（§1）
- **违反命名规约**：如用"但丁"代替"管家"，或其他 §13 及 LAW.md 中的命名约定
- **违反工具链约束**：如描述用 Edit/Write 直接写 wiki 页面（应用 add_page.py/edit_page.py，§2）
- **违反 PN 或 wikilink 格式规定**：错误示范或错误指导（§3、§4）
- **违反 LAW.md 专属规则**：本 wiki 特有的类型定义、范围约定、语言约定等

注意：若目标是 wiki 页面，C1–C8 已覆盖 §8（写作风格）和 §9（引文），违宪检查不重复报告这两节；但其他条款违规仍需列出。

每处报告：引用具体条款（§X.X）→ 原文写了什么 → 应如何修正。

---

## 第四类：C1–C8 格式检查（仅限 wiki 页面）

仅当目标文件位于 `docs/wiki/pages/` 目录下时执行，按 `skills/gene/CHK6-wiki-page-compliance.md` 定义。

### C1 破折号滥用（CONSTITUTION §8.1）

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

### C2 巨型段落（CONSTITUTION §8.2）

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

### C3 AI 链式表达（CONSTITUTION §8.1）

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

### C4 无 PN 断言（CONSTITUTION §1.5）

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

### C5 语义块空行缺失（CONSTITUTION §2.1）

```python
import re, sys
lines = open(sys.argv[1]).read().splitlines()
issues = []
for i, line in enumerate(lines):
    if re.match(r'^:::', line.strip()) and i > 0 and lines[i-1].strip() != '':
        issues.append(f'  - line {i+1}: ::: 块前缺少空行，前行: {lines[i-1].strip()!r}')
print('\n'.join(issues) if issues else 'OK')
```

### C6 引文格式（CONSTITUTION §9）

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

### C7 标题含 Wikilink（CONSTITUTION §4.2）

```bash
grep -n "^#{1,3} .*\[\[" <文件路径> | sed 's/^/  - /' || echo "OK"
```

### C8 截断 Wikilink（CONSTITUTION §4.6）

```bash
grep -n "\[\[.*\.\.\.\]\]\|\[\[.*…\]\]" <文件路径> | sed 's/^/  - /' || echo "OK"
```

---

## 汇总输出格式

```
comply: <文件路径>

=== 过时错误 ===
（列出每处，或"无"）

=== 逻辑错误 ===
（列出每处，或"无"）

=== 违宪违法 ===
（列出每处，附条款引用，或"无"）

=== 格式检查（仅wiki页面）===
✓/✗ C1 破折号滥用
...
```

---

## 禁止事项

- 禁止修改被检查的文件
- 禁止 git commit
- 检查结果是建议，修复由调用方决定
