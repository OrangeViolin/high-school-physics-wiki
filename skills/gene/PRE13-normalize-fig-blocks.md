---
id: PRE13-normalize-fig-blocks
group: PRE
wu: 8
diff_limit: 每轮一个 wiki 全部页面
sources: [aima]
scope: general
applicable: true
origin: RFC-aima-0004；Pandoc 用 {.fig-num} 标记图注，需转为 :::image 语义块以携带结构化元数据（图号、标题）；2026-05 提炼
tags: []
born: 2026-05-15
---

# PRE13 normalize-fig-blocks — 图注语义块规范化

**定义**：将 Pandoc epub→Markdown 生成的 `{.fig-num}` 图注标记转换为 `:::image` 语义块，使图号和标题成为可查询的结构化元数据。

## 转换格式

**输入（Pandoc 输出）：**
```markdown
![alt text](images/xxx.jpg)

Description paragraph.

Accessibility description paragraph.

[Figure N.M]{.fig-num}Caption text.
```

**输出（:::image 语义块）：**
```markdown
::: image fig="N.M" caption="Caption text."
![alt text](images/xxx.jpg)
:::

Description paragraph.

Accessibility description paragraph.
```

## 算法

1. 找到所有 `[Figure N.M]{.fig-num}Caption` 行
2. 向上扫描 ≤20 行，找最近的 `![...]` 图片行
3. 提取 `fig` 编号（如 `"19.1"`）和 `caption` 文本
4. 将图片行包入 `:::image` 块；中间内容（描述段落）移至块后
5. 删除原 `{.fig-num}` 行
6. 从后向前处理（避免行号偏移影响后续索引）

## 脚本

```bash
python3 wiki/scripts/normalize_fig_blocks.py docs/wiki/pages/
python3 wiki/scripts/normalize_fig_blocks.py $(find docs/wiki/pages -name "Chapter-1.md" | head -1)
```

## 在流水线中的位置

```
normalize_pandoc_spans.py       # inline span（保留 {.fig-num}）
normalize_fig_blocks.py         # ← 本动作
normalize_table_blocks.py       # 表格 → ::: table
lint_list_spacing.py            # 列表标记空格
```

必须在 PRE12 之后运行：PRE12 会跳过 `{.fig-num}` 保留给本动作处理。

## 语义块元数据

| 属性 | 含义 |
|------|------|
| `fig` | 图号字符串（如 `"19.1"`），用作显示标签和将来的 PN 引用锚 |
| `caption` | 图标题文本（可含 Markdown inline 格式） |

## 幂等性

已处理的页面（已含 `:::image` 块、无 `{.fig-num}` 行）再次运行产生 0 处修改。

## WU 说明

8 WU（扫描 2 WU + 逆向处理 3 WU + 写入 3 WU）。
