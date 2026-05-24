---
id: LNT10-footnote-position-lint
group: LNT
wu: 12
diff_limit: 每轮一个 wiki 全部章节页面
sources: [aima, shiji-kb]
scope: general
applicable: true
origin: BIRTH Phase 4-D PN 前 lint 流水线——epub/Pandoc 导入后 <sup> 式脚注内容常散落在段间而非章末；原生 Markdown [^N] 脚注定义亦需验证位置与配对；2026-05 新建
tags: [detect, fix, format]
born: 2026-05-16
---

# LNT10 footnote-position-lint — 脚注位置与配对检查

**定义**：扫描章节页面，检查并修复两类脚注问题：
1. **epub/Pandoc 来源**：`<sup>` 标记的脚注正文（`<sup>注释内容</sup>`）散落在段间，应移至章末脚注区
2. **原生 Markdown**：`[^N]` 引用与 `[^N]:` 定义不配对、定义位置不在章末

是 PRE7（PN 段落编号）的前置步骤：脚注乱序会导致 PN 分配给脚注而非正文。

## 两类脚注及其特征

### 类型 A：epub/Pandoc 导入脚注

Pandoc 将 epub 尾注/脚注转为行内 `<sup>` 标记，在 PRE12 处理后呈现为：

```markdown
这是正文文本。[1]{.superscript} 下一句继续。

<!-- PRE12 处理后 -->
这是正文文本。<sup>1</sup> 下一句继续。
```

但部分 epub 结构会把脚注 **内容** 也提取为独立段落，夹在正文段落之间：

```markdown
这是正文文本。<sup>1</sup> 下一句继续。

<sup>1</sup> 这是脚注的具体内容，不属于正文。

接下来的正文段落……
```

**识别特征**：段落以 `<sup>数字</sup>` 开头，后跟脚注文本（非正文句）。

### 类型 B：原生 Markdown 脚注

```markdown
这是正文[^1]，另一处引用[^2]。

[^1]: 第一条脚注定义——应在章末，不应在段间。

接下来的正文……

[^2]: 第二条脚注定义。
```

**问题**：
- 定义散落在正文中间（`[^N]:` 不在文件末尾脚注区）
- 引用和定义数量不匹配（悬挂引用或悬挂定义）

## 检测规则

```python
import re

# --- 类型 A：epub <sup> 脚注内容段落检测 ---

EPUB_FOOTNOTE_PARA_RE = re.compile(
    r'^\s*<sup>\d+</sup>\s*\S',  # 段落以 <sup>N</sup> 文字开头
    re.MULTILINE
)

def detect_epub_footnote_paras(content: str) -> list[tuple[int, str]]:
    """返回 [(段落起始行号, 段落前50字), ...]"""
    issues = []
    paragraphs = content.split('\n\n')
    for i, para in enumerate(paragraphs):
        if EPUB_FOOTNOTE_PARA_RE.match(para.strip()):
            issues.append((i, para.strip()[:60]))
    return issues

# --- 类型 B：原生 Markdown 脚注配对检查 ---

FOOTNOTE_REF_RE  = re.compile(r'\[\^([^\]]+)\](?!:)')   # [^N] 引用
FOOTNOTE_DEF_RE  = re.compile(r'^\[\^([^\]]+)\]:', re.MULTILINE)  # [^N]: 定义

def check_footnote_pairing(content: str) -> dict:
    """返回配对检查结果"""
    refs = set(FOOTNOTE_REF_RE.findall(content))
    defs = set(FOOTNOTE_DEF_RE.findall(content))
    return {
        'dangling_refs':  refs - defs,   # 有引用无定义
        'dangling_defs':  defs - refs,   # 有定义无引用
        'matched': refs & defs,
    }

def detect_inline_footnote_defs(content: str) -> list[int]:
    """
    检测定义是否在正文中间（而非章末脚注区）。
    策略：文件末尾连续的 [^N]: 行 = 合法脚注区；
    出现在最后一个双空行之前的 [^N]: = 内嵌定义（违规）。
    """
    lines = content.split('\n')
    # 找最后一个空行之前的 [^]: 定义行
    last_blank = max((i for i, l in enumerate(lines) if l.strip() == ''), default=0)
    violations = []
    for i, line in enumerate(lines):
        if i < last_blank and FOOTNOTE_DEF_RE.match(line):
            violations.append(i + 1)  # 1-indexed 行号
    return violations
```

## 修复算法

### 类型 A 修复：提取 epub 脚注段落到章末

```python
def repair_epub_footnotes(content: str) -> tuple[str, int]:
    """
    将散落的 <sup>N</sup> 脚注段落提取到章末，
    返回 (修复后内容, 移动段落数)
    """
    paragraphs = content.split('\n\n')
    footnote_paras = []
    normal_paras = []
    
    for para in paragraphs:
        if EPUB_FOOTNOTE_PARA_RE.match(para.strip()):
            footnote_paras.append(para)
        else:
            normal_paras.append(para)
    
    if not footnote_paras:
        return content, 0
    
    # 脚注区追加到章末，用 --- 分隔（若已有分隔线则不重复）
    footnote_section = '\n\n'.join(footnote_paras)
    last_para = normal_paras[-1] if normal_paras else ''
    if not last_para.startswith('---'):
        normal_paras.append('---\n\n**注释**')
    normal_paras.append(footnote_section)
    
    return '\n\n'.join(normal_paras), len(footnote_paras)

def repair_inline_markdown_footnotes(content: str) -> tuple[str, int]:
    """
    将散落在正文中的 [^N]: 定义移至章末，
    返回 (修复后内容, 移动定义数)
    """
    lines = content.split('\n')
    inline_defs = []
    clean_lines = []
    moved = 0
    i = 0
    while i < len(lines):
        line = lines[i]
        if FOOTNOTE_DEF_RE.match(line):
            # 收集多行定义（缩进续行）
            block = [line]
            while i + 1 < len(lines) and lines[i+1].startswith('    '):
                i += 1
                block.append(lines[i])
            inline_defs.append('\n'.join(block))
            moved += 1
        else:
            clean_lines.append(line)
        i += 1
    
    if not inline_defs:
        return content, 0
    
    result = '\n'.join(clean_lines).rstrip()
    result += '\n\n' + '\n\n'.join(inline_defs) + '\n'
    return result, moved
```

## 运行步骤

```bash
# 检查（不修复）
python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/ --check-only

# 修复（类型 A + B）
python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/

# 仅处理单章节
python3 wiki/scripts/lint_footnote_position.py $(find docs/wiki/pages -name "Chapter-1.md" | head -1)

# 仅检查配对
python3 wiki/scripts/lint_footnote_position.py docs/wiki/pages/ --pairing-only
```

## 在 4-D lint 流水线中的位置

```
LNT7  — 段首引号碎片修复
LNT2  — 标点格式检查（CJK 专用）
LNT10 — 脚注位置与配对检查  ← 本动作
```

在 PRE7（PN 赋号）之前运行：脚注段落若带入 PN 赋号，会让 PN 锚定在脚注而非正文。

脚本位于 `$MEMEX_ROOT/wiki/scripts/lint_footnote_position.py`。

## 不处理的情况

- `<sup>` 用于数学上标（如 `x<sup>2</sup>`）：通过"上标内容为数字且前有字母"模式排除
- 章末已有合规脚注区的页面：幂等，再次运行 0 修改
- 内嵌在 frontmatter 或代码块中的 `[^N]` 字符串：跳过

## 输出格式

```
LNT10 报告：脚注位置检查 — YYYY-MM-DD
────────────────────────────────────────
扫描页面: N

类型 A（epub 散落脚注段落）：
  发现: N 段落，移至章末: N 段落
  页面: Chapter-3.md（2处），Chapter-7.md（1处）

类型 B（Markdown 脚注）：
  内嵌定义移至章末: N 处
  悬挂引用（有引用无定义）: N 处 → [具体引用列表]
  悬挂定义（有定义无引用）: N 处 → [具体定义列表]

需人工确认: N 处（上标内容歧义）
────────────────────────────────────────
```

## 幂等性

已处理的页面（脚注在章末、配对完整）再次运行产生 0 处修改。

## WU 说明

12 WU（全库扫描 3 WU + 类型A检测修复 3 WU + 类型B配对检查 3 WU + 定义重排 2 WU + 报告 1 WU）。
