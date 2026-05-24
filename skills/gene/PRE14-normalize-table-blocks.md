---
id: PRE14-normalize-table-blocks
group: PRE
wu: 10
diff_limit: 每轮一个 wiki 全部页面
sources: [aima]
scope: general
applicable: true
origin: RFC-aima-0005；Pandoc 生成 grid table（markdown-it 无法渲染），且所有表格缺少语义容器；2026-05 提炼
tags: []
born: 2026-05-15
---

# PRE14 normalize-table-blocks — 表格语义块规范化

**定义**：将 Pandoc epub→Markdown 输出的 grid table 转为 pipe table，并将所有表格（pipe table 和 grid table）包装为 `:::table` 语义块。

## 处理的表格类型

**1. Pipe table（markdown-it 可渲染，直接包装）：**
```markdown
| col A | col B |
|-------|-------|
| val   | val   |
```

**2. Grid table（Pandoc 专有，markdown-it 无法渲染，先转换再包装）：**
```
+-------+-------+
| col A | col B |
+=======+=======+
| val   | val   |
+-------+-------+
```

## 输出格式

```markdown
::: table caption="Table N.M Caption."
| col A | col B |
|-------|-------|
| val   | val   |
:::
```

## 算法

1. 检测 grid table（`+---+` 格式）和 pipe table（`|col|` 格式）
2. Grid table 转换：解析行，合并多行单元格，生成等价 pipe table
3. Caption 检测：表格前匹配 `Table N.M ...` 或 `**Table N.M** ...` 模式
4. 包装为 `:::table` 块，有 caption 时加 `caption=` 属性
5. 跳过 frontmatter 和 fenced code block

## 脚本

```bash
python3 wiki/scripts/normalize_table_blocks.py docs/wiki/pages/
python3 wiki/scripts/normalize_table_blocks.py $(find docs/wiki/pages -name "Chapter-1.md" | head -1)
```

## 在流水线中的位置

```
normalize_pandoc_spans.py       # inline span 规范化
normalize_fig_blocks.py         # 图注语义块
normalize_table_blocks.py       # ← 本动作
lint_list_spacing.py            # 列表标记空格
```

## 注意事项

- 含 spanning cell 的复杂 grid table 使用启发式合并，脚本会打印警告，需人工复查
- `:::table` 块由 `semantic-block` 插件渲染为 `<figure class="wiki-table"><figcaption>...</figcaption></figure>`
- Caption 是可选的；无 caption 的表格包装为 `::: table`（无属性）

## 幂等性

已处理的页面（已含 `:::table` 块）再次运行产生 0 处修改。

## WU 说明

10 WU（扫描检测 3 WU + grid→pipe 转换 4 WU + 包装写入 3 WU）。
