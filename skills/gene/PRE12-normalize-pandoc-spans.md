---
id: PRE12-normalize-pandoc-spans
group: PRE
wu: 10
diff_limit: 每轮一个 wiki 全部页面
sources: [aima]
scope: general
applicable: true
origin: RFC-aima-0003；Pandoc epub→Markdown 生成 {.class} span 语法，markdown-it 不支持，渲染为原始文本；2026-05 提炼
tags: []
born: 2026-05-15
---

# PRE12 normalize-pandoc-spans — Pandoc span 规范化

**定义**：将 Pandoc epub→Markdown 生成的扩展 span 语法转为 CommonMark，使 markdown-it 能正确渲染。是 epub 导入流水线的第一步。

## 转换表

| Pandoc span | 输出 | 说明 |
|-------------|------|------|
| `[text]{.italic}` | `*text*` | |
| `[text]{.bold}` | `**text**` | |
| `[text]{.underline}` / `{.under}` | `<u>text</u>` | |
| `[[n](url)]{.superscript}` | `<sup>n</sup>` | 剥离 epub 死链 |
| `[text]{.superscript}` | `<sup>text</sup>` | |
| `[text]{.subscript}` | `<sub>text</sub>` | |
| `[text]{.program}` | `` `text` `` | |
| `[text]{.small}` | `<small>text</small>` | |
| `[text]{.}` | `text` | 空 class，剥除包装 |
| `[text](url){.inherit}` | `[text](url)` | 剥除链接属性 |
| `[text](url){#id}` | `[text](url)` | 剥除链接属性 |
| `[text]{.fig-num}` | *原样保留* | 由 PRE13 处理 |

## 算法特性

- **平衡括号扫描**（非正则）：正确处理嵌套 span（如 `[[n](#url)]{.bold}`）
- **递归规范化**：内层 span 先于外层处理
- **代码块保护**：frontmatter 和 fenced code block 内容不修改
- **转义处理**：跳过 `\[` 转义括号

## 脚本

```bash
python3 wiki/scripts/normalize_pandoc_spans.py docs/wiki/pages/
python3 wiki/scripts/normalize_pandoc_spans.py $(find docs/wiki/pages -name "Chapter-1.md" | head -1)
```

## 在流水线中的位置

```
build_chapter_pages.py          # corpus → wiki pages
normalize_pandoc_spans.py       # ← 本动作（第一步）
normalize_fig_blocks.py         # {.fig-num} → ::: image
normalize_table_blocks.py       # 表格 → ::: table
lint_list_spacing.py            # 列表标记空格
normalize_xhtml_links.py        # epub 跨章节 xhtml 链接 → wiki 内链
```

## 幂等性

已规范化的页面再次运行产生 0 处修改。

## WU 说明

10 WU（全库扫描 3 WU + span 识别与替换 5 WU + 写入 2 WU）。
