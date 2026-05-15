---
id: LNT7-quote-break-repair
group: LNT
wu: 10
diff_limit: 每页 ≤5 行变动
sources: [honglou]
scope: general
applicable: true
origin: honglou fix_quote_breaks.py，agent 切分章节时在段落边界产生 」 碎片。2026-05 移植
---

# LNT7 quote-break-repair — 段首引号碎片修复

**定义**：扫描页面，找出因 agent 切分导致的段首 `」`/`』` 碎片，合并回上一段。适用于任何经过 agent 分段处理的 wiki 页面。

## 背景

Agent 在切分章节内容时，有时会将引号内文本分割到不同段落，导致段落以 `」` 或 `』` 开头：

```markdown
……众人听了，都点头称是。

」黛玉又问道："舅舅可曾说起什么？"
```

正确形式应为合并到上一段末尾：

```markdown
……众人听了，都点头称是。」黛玉又问道："舅舅可曾说起什么？"
```

## 检测规则

### 规则 1：段首右引号检测

**条件**：空行后紧跟以 `」` 或 `』` 开头的行（允许前导空白）。

```python
import re

def detect_fragments(content: str) -> list[tuple[int, str]]:
    """返回 [(行号, 碎片行内容), ...]"""
    pattern = re.compile(r'\n\n\s*[」』]')
    lines = content.split('\n')
    issues = []
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped and stripped[0] in '」』':
            if i > 0 and lines[i - 1].strip() == '':
                issues.append((i + 1, line))
    return issues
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
            if stripped and stripped[0] in '」』':
                merged = stripped[1:].lstrip()
                if result:
                    result[-1] += merged
                else:
                    result.append(merged)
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
- 只移除空行和开头的 `」`/`』` 字符，不删减任何内容
- 碎片文本合并到前一段末尾（不插入空行）
- 剩余的 `」`/`』` 字符保留在文本中（只是去掉段首位置）

## 验证

```python
import re

def verify(filepath: str) -> int:
    """返回剩余段首碎片数，0 表示完全修复"""
    content = open(filepath).read()
    return len(re.findall(r'\n\n\s*[」』]', content))
```

## WU 说明

10 WU（全库扫描 3 WU + 修复 5 WU + 验证 2 WU）。
