---
id: LNT5-table-format-lint
group: LNT
wu: 5
diff_limit: 每轮可选
sources: [shiji-kb]
scope: general
applicable: true
origin: shiji-kb scripts/fmt_md_tables.py——Markdown 表格 CJK 宽字符感知对齐格式化；2026-05 移植
tags: [fix, format]
born: 2026-05-17
---

# LNT5 table-format-lint — Markdown 表格列对齐格式化

**定义**：将 Markdown pipe table 的列宽对齐到视觉等宽，使源文件在等宽字体下可读。
核心难点：CJK 字符（汉字/假名/韩文）占 2 个显示宽度，ASCII 字符占 1 个，
对齐时必须以"显示宽度"而非"字符数"计算 padding，否则中英混排的列会错位。

> **不影响渲染**：对齐格式化是纯空格调整，不改变单元格内容，Markdown 渲染结果完全一致。
> **幂等**：已对齐的表格再次运行产生 0 处修改。

## 问题示例

### 修复前（源文件中列宽不一致）

```markdown
| 字段 | 类型 | 说明 |
|---|---|---|
| id | string | 唯一标识符 |
| label | string | 显示名称（支持中文） |
| born | string | 出生日期，格式 YYYY-MM-DD |
```

在等宽字体下，第三列因 CJK 字符导致视觉错位，`---` 分隔线与内容不对齐。

### 修复后（CJK 宽字符感知对齐）

```markdown
| 字段  | 类型   | 说明                       |
|-------|--------|----------------------------|
| id    | string | 唯一标识符                 |
| label | string | 显示名称（支持中文）       |
| born  | string | 出生日期，格式 YYYY-MM-DD  |
```

每列的 `|` 符号在等宽字体下竖直对齐；`---` 分隔线长度与列宽匹配。

## 对齐算法核心

```python
import unicodedata

def display_width(text: str) -> int:
    """计算字符串的显示宽度（CJK 字符算 2，其余算 1）"""
    width = 0
    for ch in text:
        eaw = unicodedata.east_asian_width(ch)
        width += 2 if eaw in ('W', 'F') else 1
    return width

def pad_cell(text: str, target_width: int) -> str:
    """按显示宽度 padding 到 target_width"""
    return text + ' ' * (target_width - display_width(text))

def format_table(lines: list[str]) -> list[str]:
    """
    1. 解析表格各列，计算每列的最大显示宽度
    2. 重新生成每行，各列统一 padding
    3. 分隔线行（|---|）长度与列宽对齐
    """
    ...
```

## 跳过规则

以下内容不处理：

- frontmatter（`---` 与 `---` 之间）
- fenced code block（` ``` ` 与 ` ``` ` 之间）
- `:::` 语义块内部的非 pipe table 内容
- 单行表格（无分隔线行，不是合法 pipe table）

## 脚本

```bash
# 原地格式化一个文件
python3 wiki/scripts/fmt_md_tables.py file.md

# 预览差异（不写入）
python3 wiki/scripts/fmt_md_tables.py file.md --dry-run

# 批量格式化整个页面目录
find docs/wiki/pages -name "*.md" | xargs python3 wiki/scripts/fmt_md_tables.py
```

## WU 说明

5 WU（文件扫描 1 WU + 格式化 3 WU + 验证 1 WU）。
