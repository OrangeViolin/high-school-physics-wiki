# PN 编号操作规范

## 概述

PN（Paragraph Number，段落编号）是 Memex Wiki 每个文本段落和图片块的唯一定位符。

### PN 三条规则

```
1. PN 有 2 段或 3 段：  NNN-PPP 或 VVV-NNN-PPP
2. 第一段：3 位字母或数字（GEN、gen、2CO、001、P01）
3. 第二、三段：3–4 位数字（001、1234）
```

正则统一为 `[A-Za-z0-9]{3}-\d{3,4}(?:-\d{3,4})?`。

### 2 段 PN：NNN-PPP

- `NNN` = 章节标识，**恰好 3 位**字母或数字，零填充（`001`–`999`、`P01`–`P99`）
- `PPP` = 段落序号，从 `001` 起步，3–4 位数字；段落数超过 999 时扩展为 4 位（如 `033-1000`）
- 序章使用 P 前缀：`P01`、`P02`……

### 3 段 PN：VVV-NNN-PPP

- `VVV` = 卷号前缀，**恰好 3 位**字母或数字（`GEN`、`gen`、`2CO`、`1SA`）
- `NNN` = 章号，3–4 位数字（`001`、`1234`）
- `PPP` = 段落序号，3–4 位数字（`001`、`1000`）
- 用于多卷 wiki（buffett、three-body 等）
- 三段 PN 的语义由 wiki `PN_SCHEME` 配置决定：
  - `standard`（默认）：`NNN-PPP-SSS`（章-段-子段）
  - `volume`：`VVV-NNN-PPP`（卷-章-段）

### 代码位置注册表

修改 PN 格式时需同步更新以下所有位置：

| 位置 | 文件 | 关键定义 |
|------|------|---------|
| 后端正则定义 | `wiki/scripts/pn_patterns.py` | `VOL`、`PP`、`PN_ANCHOR_RE`、`PN_CITE_RE`、`RE_PN_*` |
| 后端结构校验 | `wiki/scripts/pn_structure_verify.py` | `_FIRST`、`_RE_PN_ANCHOR`、`RE_A*` 等 |
| 后端 PN 格式 lint | `wiki/scripts/butler/pn_format_lint.py` | 导入 `pn_patterns` 的所有 lint 模式 |
| 后端裸 PN 修复 | `wiki/scripts/fix_bad_pn.py` | 导入 `RE_BARE_PN` |
| 后端构建注册表 | `wiki/scripts/build_registry.py` | 使用 `RE_PN` 计数 |
| 后端覆盖率统计 | `wiki/scripts/coverage_stats.py` | 使用 `RE_PN` |
| 后端质量评分 | `wiki/scripts/compute_quality.py` | 使用 `RE_PN` |
| 后端 PN 源索引 | `wiki/scripts/build_pn_source.py` | 使用 `PN_CITE_RE` |
| 前端 PN 渲染 | `wiki/public/plugins/pn-citation/index.js` | `_FIRST`、`_CH_ID`、`RE_PN_TAG`、`RE_CITATION_PLAIN` |
| 前端路由 | `wiki/public/js/router.js` | `?pn=` 参数校验 |
| 前端路由测试 | `wiki/public/js/test/router.test.js` | `?pn=` 解析用例 |
| 回归测试 | `wiki/tests/test_pn_patterns.py` | 110 个正向/反向测试用例 |

更新步骤：
1. 修改 `pn_patterns.py` 中的 `VOL`、`PP` 片段
2. 同步更新 `pn-citation/index.js` 中的 `_FIRST`、`_CH_ID`
3. 同步更新 `router.js` 中的 `?pn=` 参数校验
4. 同步更新 `pn_structure_verify.py` 中的 `_FIRST`、`_RE_PN_ANCHOR`
5. 运行 `test_pn_patterns.py` 回归测试验证
6. 如果新增/修改 lint 模式，同步更新 `pn_format_lint.py`

统一使用 hyphen 分隔。

---

## 1. PN 格式

### 文本段落

```markdown
[002-001]段落正文……
```

- `[NNN-PPP]` 紧靠段落第一行的最前面，无任何空格
- 紧跟的是正文内容，不加空格

### 图片块

```markdown
::: image pn=002-009
![56-1.png](images/56-1.png)
图片标题行（如"香农（1916—2001）"）
:::
```

- **`:::` 后必须有空格**，再写块类型名（`image`、`table` 等）。`:::image`（无空格）不会被解析器识别，会渲染为普通文本。
- `pn=NNN-PPP` 写在块类型名之后，用空格分隔
- 图片文件名来自 corpus 中的 `![xx-x.png](./images/xx-x.png)` 行，去掉 `./` 前缀
- 图片标题来自 corpus 中图片行之后的非空行

### 子段 PN

超长段落按语义拆分为多个子主题、且需要保留父子关系时，使用 `NNN-PPP-SSS` 扩展格式：

```markdown
[005-042-001]子段第一段内容……
[005-042-002]子段第二段内容……
[005-042-003]子段第三段内容……
```

- SSS 为子段序号，从 001 起步，零填充 3 位
- 使用 hyphen 分隔，与 `VVV-NNN-PPP` 一致
- 一般情况下超长段落拆分仍使用递增的独立 PN（`NNN-001` → `NNN-002`），仅在语义上子段落属于同一父主题时使用 `NNN-PPP-SSS`

---

## 2. 哪些元素分配 PN

| 元素类型 | 是否分配 PN |
|---------|------------|
| 独立文本段落 | 是，每段一个 |
| `::: image pn=` 图片块 | 是，每张一个 |
| 标题行（`## ### ####` 等） | 否 |
| 引用块（`> ` 开头） | 否 |
| 图片标题行（图片下方的说明文字） | 否，归入图片块 |
| 数学公式块（`\[...\]`） | 否（公式属于前后段落的一部分） |
| `::: table pn=` 表格块 | 是，每个表格一个 |
| 裸 markdown 表格（未包裹在 `::: table pn=` 中） | 需先用 `::: table pn=NNN-PPP` 包裹 |
| 章节序言引用（名言） | 否 |
| 脚注定义段落（`<sup>N</sup>text`，章末） | **是**，与正文段落相同处理（注：仅适用于内容实质性脚注；纯编辑注释型脚注可由各 wiki LAW.md 豁免） |

---

## 3. corpus 对照流程

### 3.1 找到章节范围

在 corpus 文件中，用章节标题定位起止行：

```bash
# 按各 wiki 的 corpus 路径和章节标题格式调整
grep -n "^## " <wiki>/corpus/<corpus-file>.md
```

### 3.2 识别连续非空行（行内换行）

Corpus 原文因排版导致单个段落被分为多行（行间无空行），需识别并合并。

扫描规则：

1. 若行 N 非空、行 N+1 也非空（无空行间隔），则这两行是同一段落的排版换行
2. **例外**：以下情况不强制合并，需人工判断：
   - `>` 开头的引用块
   - 引号（`""`、`''`、`『』`、`《》` 等）开头的行
   - `!` 开头的图片行
   - `#` 开头的标题行
   - `|` 开头的表格行
   - `\[` 开头的块公式行（display math，不在前文段落内，不应合并）
   - ` ``` ` 代码块内部的行（扫描器会误报，需整体跳过）
3. 合并方法：将两行直接拼接（中文无单词边界，连接处无需加空格）
4. **合并后英文边界检查**：若断行恰在英文单词中间，合并后边界处可能单词粘连（如 `andIts` → `and Its`）。需人工检查并在英文单词间补空格。中文与英文边界无空格需求，但英文与数字/符号边界也需确认。

示例：
```
# 修复前（corpus 第 445-446 行）
纽厄尔和司马贺的"逻辑理论家"被认为是AI历史上最重要的原创工作之一，这个程序可以证明怀特海和罗素的《数学原理》第1卷
中命题逻辑部分的一个很大的子集。

# 修复后
纽厄尔和司马贺的"逻辑理论家"被认为是AI历史上最重要的原创工作之一，这个程序可以证明怀特海和罗素的《数学原理》第1卷中命题逻辑部分的一个很大的子集。
```

### 3.3 修复 corpus（直接用 Edit 工具）

corpus 文件已得到用户授权可直接修改，用 Edit 工具合并断行。

### 3.4 修复 wiki

wiki 页面也可能存在同样的断行，修复方式按各 wiki 的 LAW.md 规定执行（有些 wiki 可直接用 Edit/Write，有些需要通过专用脚本写入）。

---

## 4. 图片块处理

Corpus 中图片格式：
```
![52\-1\.png](./images/52\-1\.png)
戴维斯（1928—2023）
```

Wiki 中对应格式（加 pn）：
```
::: image pn=002-004
![52-1.png](images/52-1.png)
戴维斯（1928—2023）
:::
```

注意：
- 文件名中的 `\-` 和 `\.` 是 corpus 中的转义，wiki 中去掉反斜杠（`52\-1\.png` → `52-1.png`）
- 路径中去掉 `./` 前缀
- **wiki 中原始图片行也可能保留了反斜杠转义**（建库时从 corpus 直接复制），包裹为 `::: image pn=NNN-PPP` 时同样需要去掉 `\-` 和 `\.`
- 无论图片是否已被包裹，最终格式均为 `::: image pn=NNN-PPP`；若已有 `::: image` 块但缺少 `pn=`，补填即可

### 表格块

```markdown
::: table pn=002-106
| 年度 | 获奖人 | 获奖原因 |
|------|--------|---------|
| 1992 | ...    | ...     |
:::
```

- **`:::` 后必须有空格**，同图片块规则
- 裸 markdown 表格（`|` 开头）须用 `::: table pn=NNN-PPP` 包裹

---

## 5. 编号完成后的检查

1. PN 连续无跳号（从 `NNN-001` 依次到 `NNN-XXX`）
2. 每个文本段落有且仅有一个 `[NNN-PPP]` 标签在段首
3. 每张图片有且仅有一个 PN（`pn=NNN-PPP`）
4. 标题、引用块、数学公式均无 PN；表格须用 `::: table pn=NNN-PPP` 包裹并分配 PN

检查命令（路径按各 wiki 的章节页目录调整）：
```bash
# 查看所有 PN 标签（NNN 替换为实际章节编号）
grep -oP '\[NNN-\d+\]' <wiki>/docs/wiki/pages/*/<chapter-slug>.md | sort

# 查看图片 PN
grep -oP 'pn=NNN-\d+' <wiki>/docs/wiki/pages/*/<chapter-slug>.md | sort
```

---

## 6. 写入 wiki 页面

各 wiki 的写入方式按其 `LAW.md` 或 `BIRTH.md` 规定执行。常见方式：

- 直接使用 Edit/Write 工具（大多数 wiki）
- 通过专用写入脚本（如 ai-history wiki 的 `edit_page.py`）

---

## 7. 已知错误模式

### 7.1 断行错误

1. **corpus 排版断行**：单一段落因排版被切成两行，行间无空行。修复：直接拼接。
2. **wiki 与 corpus 同步断行**：从 corpus 建库时带入了断行，wiki 和 corpus 同步修复。
3. **引号开头的特殊行**：若断行后的下一行以引号或列表符开头，需人工判断是否真是同一段落。
4. **代码块内的连续非空行**：断行扫描器会误报 ` ``` ` 代码块内部的行，需人工跳过。

### 7.4 跨页假分段错误

**成因**：PDF 转文字时，原文中跨越两页的同一段落，被换页符转换为空行，造成"一段变两段"。与断行错误的区别：断行是**行内**换行（无空行间隔），跨页假分段是**段落间**有空行。

**识别特征**：
- 上一段末尾以破折号（——）、介词、连词或未完结句子结尾
- 下一段开头是书名、英文引用或句子的自然后续，与上段语义连贯
- corpus 中两段之间只有一个空行（非两个空行的正常段落分隔）

**扫描方法**：
```python
# 扫描末尾疑似截断的段落（以破折号、介词结尾等）
for i, line in enumerate(lines):
    if re.search(r'(——|，|：|、)\s*$', line) and lines[i+1] == '' and lines[i+2] != '':
        print(f"疑似跨页假分段: 行 {i+1}: {line[:40]}")
```

**修复方法**（corpus + wiki 同步）：

```python
# corpus：去掉两段之间的空行
old = '上段末尾文字——\n\n下段开头文字'
new = '上段末尾文字——下段开头文字'
content = content.replace(old, new, 1)

# wiki：去掉第二段的 PN 前缀和前面的空行，合并入第一段
old = '[NNN-PPP]上段末尾——\n\n[NNN-QQQ]下段开头'
new = '[NNN-PPP]上段末尾——下段开头'
# 然后将 QQQ+1 至末尾 PN 统一减一（从高到低用 XTEMP 防冲突）
```

**注意**：合并后需将 wiki 中后续所有 PN 减一并验证无跳号。

**已知实例**：
- 第5章 005-092/005-093（corpus 行1381/1383）：`著作——` 跨页后接书名，已合并为 005-092

### 7.5 英文文本 OCR 与格式错误

除数学公式外，英文正文和引注也可能有 OCR 引入的错误。

**常见错误类型**：

| 错误类型 | 示例 | 修复 |
|---------|------|------|
| 空格 → 撇号 | `Neural'Computation` | `Neural Computation` |
| 引注多余空格 | `(Hinton, 1989 )` | `(Hinton, 1989)` |
| 英文单词粘连 | `andIts`（断行合并后） | `and Its` |

检查方法：通读英文段落和引注，关注撇号位置、引注括号内空格、以及断行合并边界处的英文单词完整性。

### 7.6 PN 格式错误模式（lint 可检测）

以下错误模式来自各 wiki 实际 Lint 扫描数据。对应的正则检测模式定义在 `wiki/scripts/butler/pn_format_lint.py` 中（基于 `pn_patterns.py` 的 `_LINT_PN` 片段）。

| 编号 | 错误模式 | 说明 | 扫描统计 | 修复目标 | lint 模式 |
|------|---------|------|---------|---------|----------|
| A | `（001-038，003-001）` 括号内逗号合并 | 多个 PN 被放入同一对括号中，用逗号/顿号分隔 | ai-history: 211+ 处 | 拆分为独立括号：`（001-038）（003-001）` | `RE_COMMA_IN_PAREN` |
| G | `（001-038/002-001）` 括号内斜线合并 | 多个 PN 共用同一对括号，用斜线连接；含三重如 `（016-060/073/087）` | tongjian: 60+ 处 | 拆分为独立括号 | `RE_SLASH_IN_PAREN` |
| D | `（001-038至002-001）` 括号内含"至" | 范围词"至"被框在括号内 | 偶发 | 将"至"移至括号外 | `RE_RANGE_IN_PAREN` |
| E | `(001-038)` 半角括号 | **CJK 专用**：在中文 wiki 中使用了英文半角 `()` 而非中文全角 `（）`。英文 wiki 中半角是正确格式，lint 自动跳过 | ai-history: 多处 | 替换为全角括号 | `RE_HALFWIDTH_PAREN` |
| F1 | `（25-220）` 章节部分不足 3 位 | 章节编号未零填充（应为 3 位） | tongjian, shiji-kb | 零填充：`025-220` | `RE_SHORT_CHAPTER` |
| F2 | `（001-23）` 段落部分不足 3 位 | 段落编号未零填充（应 3-4 位） | shiji-kb | 零填充：`001-023` | `RE_SHORT_PARAGRAPH` |
| F3 | `（001-12345）` 段落部分超 4 位 | 段落编号超过 4 位 | 偶发 | 检查是否误拼接 | `RE_LONG_PARAGRAPH` |
| H | `\| 001-032 \|` 表格单元格裸 PN | PN 直接出现在表格单元格中，无括号包裹 | ai-history | 确认是否需要括号包裹 | `RE_TABLE_BARE_PN` |
| I | `description: 详见（005-002）` frontmatter 含 PN | 文档 frontmatter 的 description 字段包含 PN 引用 | ai-history | 将 PN 引用移至正文 | `RE_FM_DESCRIPTION_PN` |
| J | `003-042` 裸 PN 独立成行 | 整行仅一个 PN 无括号包裹 | 偶发 | 补全括号或检查是否误删 | `RE_BARE_PN_LINE` |
| K | `[003-042]` 非章节页使用方括号 PN | 在非章节页面用 `[NNN-PPP]` 代替 `（NNN-PPP）` | ggs | 替换为全角括号引用 | `RE_SQUARE_BRACKET_PN` |
| C | `> （006-001）` 引用块 PN 与引文同行 | 引用块末尾的 PN 引用（应与引文同行则正常，单独占行才异常） | ai-history: 2585 处 | 同行属正常，仅检测纯 PN 行 | `RE_BQ_PN_LINE` |

> 各 wiki 的完整 Lint 报告存放在 `logs/butler/pn-lint/` 目录中。

### 7.2 公式 OCR 错误

Corpus 中的数学公式来自 OCR，常见识别错误如下（以第 2 章 PM 记法为主）：

| OCR 错误 | 正确形式 | 说明 |
|---------|---------|------|
| `卡` | `⊢`（`\vdash`）| 断言符，PM 记法 |
| 数字 `3` | `∃`（`\exists`）| 存在量词，字形相近 |
| `⊇` / `\supseteq` | `⊃`（`\supset`）| PM 用 `⊃` 表蕴含，非集合包含 |
| `\lnot` | `\sim`（`~`）| PM 否定用波浪线 |
| `\lor` | `\mid`（`\|`）| PM 子句析取用竖线 |
| 上标 `[Exist…]` | `\exists [Exist…]`（行内）| OCR 丢掉 `∃`，把后续方括号识别为上标 |
| 上标 `§` | `$`（美元符号）| Otter 系统前缀，OCR 混淆 `§` 与 `$` |
| 点记法顺序错乱 | 按 PM 原书核对 | 如 `⊢.:` 可能误排为 `⊢:.` |

核查方法：对照 PDF 原书逐一比对，PDF 页码与 corpus 行号的对应关系见各章编号指引。

### 7.3 MathJax 渲染陷阱

| 问题 | 原因 | 解决方案 |
|------|------|---------|
| `&` 显示为 `&amp;` 或不渲染 | HTML 管道将 `&` 转义为 `&amp;`，MathJax 无法解析 | 合取用 `\wedge`，不用 `\&`、`\text{\&}` 或 `\mathbf{\&}` |
| `\begin{aligned}` 中 `&` 被误判为字面 `&` | `&` 在对齐环境中是 KaTeX 对齐分隔符，非字面字符 | `\begin{aligned}` 内的 `&` 无需修改，渲染正常 |
| `:::image`（无空格）不渲染 | 解析器要求 `:::` 后必须有空格 | 改为 `::: image pn=…` |

---

> 各 wiki 的 PN 实施记录（章节断行修复、公式修复、图片 PN 等）存放在各 wiki 的 `ref/pn-chapter-logs.md`。
> 参见：`ai-history/ref/pn-chapter-logs.md`

<!--REMOVED-SECTIONS-8-13-moved-to-ai-history/ref/pn-chapter-logs.md-->

