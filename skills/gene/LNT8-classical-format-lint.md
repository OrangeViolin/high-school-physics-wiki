---
id: LNT8-classical-format-lint
group: LNT
wu: 25
diff_limit: 每轮一个 wiki 全部章节文件
sources: [shiji-kb]
scope: classical-chinese
applicable: true
origin: shiji-kb lint_zan_format.py + lint_zan_in_chapters.py + lint_heading_numbers.py + lint_section_position.py 四合一，2026-05 移植
tags: [detect, lint, format]
born: 2026-05-17
---

# LNT8 classical-format-lint — 古籍格式专项检查

**定义**：检查古籍文本标注文件的四项格式规范——赞文格式、标题编号、分节位置、段落编号完整性。适用于任何含古籍标注文本的 wiki。

## 检查维度

```python
LINT_DIMENSIONS = {
    'zan_format': '赞文格式——去标注后每行 8 汉字、全角标点',
    'heading_number': '标题编号——二级/三级标题不应包含 PN 编号',
    'section_position': '分节位置——标题应在顶级段落前，非子段落前',
    'purple_number': '段落编号完整性——格式、连续性、父子关系',
}
```

## 检测规则

### 规则 1：赞文格式

**原则**：赞文（或任何四字格古诗体段落）去标注后每行应为 8 个汉字（两个四字句），使用全角标点。

```python
import re

def check_zan_format(text: str) -> list[str]:
    errors = []
    # 查找 ::: 赞 ... ::: 区块
    pattern = r'::: 赞\n(.*?)\n:::'
    matches = re.findall(pattern, text, re.DOTALL)
    
    for i, zan_text in enumerate(matches, 1):
        for j, line in enumerate(zan_text.strip().split('\n'), 1):
            # 去标注符号
            clean = re.sub(r'[〖〗⟦⟧〘〙\[\]]', '', line)
            clean = re.sub(r'\|[^ ]+\s?', '', clean)  # 消歧管道符
            hanzi = re.sub(r'[^一-鿿]', '', clean)
            
            if len(hanzi) != 8:
                errors.append(f'赞文段{i}行{j}: 应为8汉字，实为{len(hanzi)}')
            
            # 检查半角标点
            halfwidth = re.findall(r'[,;:!?]', line)
            if halfwidth:
                errors.append(f'赞文段{i}行{j}: 含半角标点 {halfwidth}')
    
    return errors
```

### 规则 2：标题编号

**原则**：二级（`##`）和三级（`###`）标题不应包含段落编号。

```python
def check_heading_number(lines: list[str]) -> list[str]:
    errors = []
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith('# '):  # 一级标题允许 [0]
            continue
        
        # 检测 ## [N] 标题 或 ### [N] 标题
        m = re.match(r'^(#{2,3})\s+\[(\d+(?:\.\d+)*)\]\s+(.+)$', stripped)
        if m:
            errors.append(f'行{i}: {"#"*len(m.group(1))}标题含编号 [{m.group(2)}]，应移除')
    return errors
```

### 规则 3：分节位置

**原则**：二级/三级标题必须出现在顶级段落（如 `[4]`）之前，不得出现在非顶级段落（如 `[4.1]`）之前。

```python
def check_section_position(lines: list[str]) -> list[str]:
    errors = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r'^#{2,3}\s', line.strip()):  # ## 或 ### 标题
            j = i + 1
            while j < len(lines):
                next_line = lines[j].strip()
                if not next_line or next_line == '---' or next_line.startswith(':::'):
                    j += 1
                    continue
                pn_match = re.match(r'^\[(\d+(?:\.\d+)*)\]', next_line)
                if pn_match:
                    if '.' in pn_match.group(1):  # 非顶级段落
                        errors.append(f'行{i+1}: 标题出现在非顶级段落 [{pn_match.group(1)}] 前')
                    break
                else:
                    break
        i += 1
    return errors
```

### 规则 4：段落编号完整性

**原则**：编号格式正确、同层连续、子有父篇。

```python
def check_pn_integrity(lines: list[str]) -> list[str]:
    errors = []
    pn_pattern = r'^\[(\d+(?:\.\d+)*)\]'
    paragraphs = []
    
    for i, line in enumerate(lines):
        m = re.match(pn_pattern, line.strip())
        if m:
            paragraphs.append((m.group(1), i + 1))
    
    # 格式检查
    for pn, lineno in paragraphs:
        if not re.match(r'^\d+(?:\.\d+)*$', pn):
            errors.append(f'行{lineno}: 编号格式错误 [{pn}]')
    
    # 连续性检查（一级编号）
    level1 = [(int(p), l) for p, l in paragraphs if '.' not in p]
    for i in range(len(level1) - 1):
        if level1[i + 1][0] != level1[i][0] + 1:
            errors.append(f'行{level1[i+1][1]}: 编号跳跃 [{level1[i][0]}] → [{level1[i+1][0]}]')
    
    # 父子关系检查
    parent_set = set(p for p, _ in paragraphs if '.' not in p)
    for pn, lineno in paragraphs:
        if '.' in pn:
            parent = pn.split('.')[0]
            if parent not in parent_set:
                errors.append(f'行{lineno}: 子编号 [{pn}] 缺少父编号 [{parent}]')
    
    return errors
```

## 输出格式

```
LNT8 报告：古籍格式 — YYYY-MM-DD
────────────────────────────────
扫描文件: N

赞文格式:
  行格式错误: N 处
  半角标点: N 处

标题编号:
  含编号的标题: N 处

分节位置:
  标题在非顶级段落前: N 处

段落编号:
  格式错误: N | 跳跃: N | 缺父编号: N
────────────────────────────────
```

## WU 说明

25 WU（全库扫描 8 WU + 四规则分析 12 WU + 报告生成 5 WU）。
