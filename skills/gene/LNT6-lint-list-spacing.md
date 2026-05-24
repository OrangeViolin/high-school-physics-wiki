---
id: LNT6-lint-list-spacing
group: LNT
wu: 5
diff_limit: 每轮一个 wiki 全部页面
sources: [aima]
scope: general
applicable: true
origin: RFC-aima-0002；epub→Pandoc 转换后列表标记（数字序号、节号、•）缺少空格，markdown-it 无法正确渲染有序列表；2026-05 提炼
tags: [fix, format]
born: 2026-05-15
---

# LNT6 lint-list-spacing — 列表标记空格修复

**定义**：扫描 wiki 页面，修复 epub→Pandoc 转换产生的列表标记后缺少空格的问题，使 markdown-it 能正确渲染有序列表。

## 修复规则

仅匹配行首，frontmatter 和代码块内跳过：

| 模式 | 规则 | 示例 |
|------|------|------|
| `^(\s*)(\d+\.)([A-Za-z\[])` | 数字列表标记后加空格 | `1.Apply` → `1. Apply` |
| `^(\s*)(\d+\.\d[\d.]*)([^\s\d\n.])` | 节号后加空格 | `1.1[text]` → `1.1 [text]` |
| `^(\s*)(•)([^ \n])` | 实心点后加空格 | `•item` → `• item` |

注：`*text*` 为 Pandoc 斜体输出，排除 `*` 以保护章节引言的斜体文本。

## 脚本

```bash
python3 wiki/scripts/lint_list_spacing.py docs/wiki/pages/
python3 wiki/scripts/lint_list_spacing.py $(find docs/wiki/pages -name "Chapter-1.md" | head -1)
```

## 在流水线中的位置

```
normalize_pandoc_spans.py       # inline span 规范化
normalize_fig_blocks.py         # {.fig-num} → ::: image
normalize_table_blocks.py       # 表格 → ::: table
lint_list_spacing.py            # ← 本动作：修复列表标记空格（最后运行）
```

`lint_list_spacing` 最后运行，因为前面的规范化步骤可能引入新的列表行。

## 幂等性

已修复的页面再次运行产生 0 处修改（safe to re-run）。

## WU 说明

5 WU（全库扫描 2 WU + 规则替换 2 WU + 写入 1 WU）。
