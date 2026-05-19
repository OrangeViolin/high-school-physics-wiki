---
id: FIX25-section-position-repair
group: FIX
wu: 15
diff_limit: 每文件 ≤5 处调整
sources: [shiji-kb]
scope: classical-chinese
applicable: true
origin: shiji-kb lint_section_position.py 检测出的分节位置错误，需手动或半自动修复。2026-05 移植
tags: [fix, format]
born: 2026-05-16
---

# FIX25 section-position-repair — 古籍分节位置修复

**定义**：修复古籍标注文件中标题出现在非顶级段落前的分节位置错误。适用于任何使用 PN 段落编号的古籍文本。

## 背景

古籍章节中，分节标题（`##`、`###`）必须出现在顶级段落（`[N]`）之前，不应该出现在子段落（`[N.M]`）之前。

错误示例：

```
[4] 黄帝二十五子，其得姓者十四人。
### 后裔与世系    ← 错误！### 不应该在非顶级段落 [4.1] 前
[4.1] 黄帝居轩辕之丘...
```

正确示例：

```
### 后裔与世系    ← 正确！### 在顶级段落前
[4] 黄帝二十五子，其得姓者十四人。
[4.1] 黄帝居轩辕之丘...
```

## 检测

```bash
# 全库检测
python3 wiki/scripts/lint_section_position.py

# 检测单个文件
python3 wiki/scripts/lint_section_position.py --file 章节文件.md
```

算法：

```python
def detect_errors(lines):
    """返回所有分节位置错误"""
    errors = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r'^#{2,3}\s', line.strip()):
            j = i + 1
            while j < len(lines):
                next_line = lines[j].strip()
                if not next_line or next_line == '---' or next_line.startswith(':::'):
                    j += 1
                    continue
                pn_match = re.match(r'^\[(\d+(?:\.\d+)*)\]', next_line)
                if pn_match:
                    if '.' in pn_match.group(1):  # 非顶级段落
                        errors.append((i + 1, line, j + 1, pn_match.group(1)))
                    break
                else:
                    break
        i += 1
    return errors
```

## 修复策略

| 情况 | 处理方式 |
|------|---------|
| 标题后面紧跟子段落 | 将标题移到上一个顶级段落之前 |
| 标题在章节中部 | 调整标题位置，使其位于最接近的前一个顶级段落之前 |
| 标题位于两个顶级段落之间但位置靠后 | 移到前一个顶级段落之前 |

**示例修复**：

原始（错误位置）：
```
[4] 黄帝二十五子，其得姓者十四人。
### 后裔与世系
[4.1] 黄帝居轩辕之丘...

[5] 嫘祖为黄帝正妃。
```

修复（标题移到 [4] 之前）：
```
### 后裔与世系
[4] 黄帝二十五子，其得姓者十四人。
[4.1] 黄帝居轩辕之丘...

[5] 嫘祖为黄帝正妃。
```

## 注意事项

- **只移动标题行**，不修改段落内容和编号
- **不得删减内容**——修复只是行序调整，零删减
- 修复后重新运行 `wiki/scripts/lint_section_position.py` 验证
- 常见的误报：标题本身就是段落内的副标题时，需要人工判断是否保留

## WU 说明

15 WU（全库扫描 4 WU + 错误定位 3 WU + 修复执行 6 WU + 验证 2 WU）。
