---
id: LNT7-quote-break-repair
group: LNT
wu: 10
diff_limit: 每页 ≤5 行变动
sources: [honglou, aima]
scope: general
applicable: true
origin: honglou fix_quote_breaks.py，agent 切分章节时在段落边界产生 」 碎片。2026-05 移植；2026-05 扩展支持英文右引号 "/’
tags: [fix, format, content]
born: 2026-05-16
---

# LNT7 quote-break-repair — 段首引号碎片修复

**定义**：扫描页面，找出因 agent 切分导致的段首右引号碎片，合并回上一段。支持中文（`」`/`』`）和英文（`"`/`'`）右引号。适用于任何经过 agent 分段处理的 wiki 页面。

## 背景

Agent 在切分章节内容时，有时将引号内文本分割到不同段落，导致段落以右引号开头。中英文均可能出现：

**中文场景：**
```markdown
……众人听了，都点头称是。

」黛玉又问道："舅舅可曾说起什么？"
```

**英文场景：**
```markdown
He said, "The meeting will start soon.

" She nodded and left the room.
```

正确形式均为合并到上一段末尾：

```markdown
……众人听了，都点头称是。」黛玉又问道："舅舅可曾说起什么？"

He said, "The meeting will start soon." She nodded and left the room.
```

## 右引号字符集

| 字符 | Unicode | 说明 |
|------|---------|------|
| `」` | U+300D | 日式右方括弧（中日通用） |
| `』` | U+300F | 日式右双方括弧 |
| `"` | U+201D | 英文弯右双引号 |
| `'` | U+2019 | 英文弯右单引号 |

> **不处理** ASCII 直引号 `"` 和 `'`——它们同时充当左右引号，无法判断是碎片还是新引号的开始。

## 安全过滤（英文专用）

英文右引号 `"` 和 `'` 独立成段时，需排除以下误判场景：

```python
ENGLISH_QUOTE_FALSE_POSITIVES = [
    # 1. 右引号后紧跟大写字母开头的完整句子（更可能是新段落的对话引用）
    #    例：" The answer is no." → 可能是新发言人，不合并
    lambda rest: rest and rest[0].isupper() and rest.endswith(('.', '!', '?', '"', "'")),
    # 2. 右引号后内容长度超过 60 字（完整段落，非碎片）
    lambda rest: len(rest.strip()) > 60,
]
```

仅当右引号后剩余内容 **≤ 60 字且不以大写字母开头** 时，才判定为碎片并合并。

## 检测规则

```python
import re

# 目标右引号：中文全部收录，英文仅弯引号
CLOSING_QUOTES = '」』”’'  # 」』"'

def detect_fragments(content: str) -> list[tuple[int, str]]:
    """返回 [(行号, 碎片行内容), ...]"""
    lines = content.split('\n')
    issues = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped or stripped[0] not in CLOSING_QUOTES:
            continue
        if i > 0 and lines[i - 1].strip() == '':
            quote_char = stripped[0]
            rest = stripped[1:].strip()
            if _is_fragment(quote_char, rest):
                issues.append((i + 1, line))
    return issues

def _is_fragment(quote_char: str, rest: str) -> bool:
    """判断是否为真正的碎片（而非新段落）"""
    if quote_char in '」』':
        return True  # 中文右引号独立成段必为碎片
    # 英文弯引号：短内容且非大写开头才合并
    if len(rest) > 60:
        return False
    if rest and rest[0].isupper():
        return False
    return True
```

## 修复算法

```python
def fix_file(filepath: str) -> bool:
    with open(filepath) as f:
        content = f.read()
    original = content

    lines = content.split('\n')
    result = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if (line == '' or line.strip() == '') and i + 1 < len(lines):
            next_line = lines[i + 1]
            stripped = next_line.lstrip()
            if stripped and stripped[0] in CLOSING_QUOTES:
                rest = stripped[1:].strip()
                if _is_fragment(stripped[0], rest):
                    # 合并：去掉空行，右引号归还给上一段，剩余文字续接
                    if result:
                        result[-1] += stripped[0] + (' ' if stripped[0] in '”’' else '') + rest
                    else:
                        result.append(rest)
                    i += 2
                    continue
        result.append(line)
        i += 1

    new_content = '\n'.join(result)
    if new_content != original:
        with open(filepath, 'w') as f:
            f.write(new_content)
        return True
    return False
```

**要点**：
- 中文右引号独立成段，一律合并
- 英文弯右引号：仅短内容（≤60字）且非大写开头时合并
- ASCII 直引号 `"` `'` 完全跳过
- 合并时英文引号后补一个空格，中文不补

## 脚本

```bash
# 修复（原地写入）
python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/

# 预览（不写入）
python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/ --dry-run

# 验证：返回 0 表示无残余碎片
python3 wiki/scripts/fix_quote_breaks.py docs/wiki/pages/ --verify
```

脚本位于 `$MEMEX_ROOT/wiki/scripts/fix_quote_breaks.py`，从 honglou 泛化移植，支持任意页面目录。

## WU 说明

10 WU（全库扫描 3 WU + 修复 5 WU + 验证 2 WU）。
