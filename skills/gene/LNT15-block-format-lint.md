---
id: LNT15-block-format-lint
group: LNT
wu: 5
diff_limit: 每轮全量扫描
sources: [ggs]
scope: general
applicable: true
tags: [lint, format, fenced-div, block]
born: 2026-05-24
---

# LNT15 block-format-lint — `:::` 区块格式统一 lint

**定义**：扫描 wiki 页面中所有 `:::` fenced div（`::: table`、`::: image` 等），检查并自动修复区块周围空行和空格规范问题。

## 检查项

| # | 检查 | 正则/方法 | 自动修复 | 修复方式 |
|---|------|----------|---------|---------|
| 1 | 开启行前缺空行 | `[^\n]\n::: ` 且前一行非 `:::` | ✅ | 在 `:::` 前插入空行 |
| 2 | 闭合行后缺空行 | `:::\n[^\n]` 且后一行非 `:::` | ✅ | 在 `:::` 后插入空行 |
| 3 | `:::` 后缺空格 | `^:::[a-zA-Z]` | ✅ | `:::` → `::: ` |
| 4 | `:::` 后多余空格 | `^:::  `（两个以上空格） | ✅ | 压缩为单空格 |
| 5 | TYPE 后多余空格 | `::: table `（TYPE 后多于一个空格） | ✅ | 压缩为单空格 |
| 6 | 行末尾随空格 | `[^\s]\s+$` 匹配任意非空行 | ✅ | 去掉行末空白 |

### 例外规则

- 文件首行（frontmatter 结束后的首个 `:::` 前无需空行）
- 连续 `:::` 块（一个 `:::` 闭合后紧跟另一个 `:::` 开启，中间无需空行）
- 代码块内（`` ``` `` 与 `` ``` `` 之间）的 `:::` 不检查
- 表格行（`|` 开头）不检查行末空格（pipe table 对齐可能需要末尾空格）

## 检测脚本

```bash
python3 wiki/scripts/lint_block_format.py --dir docs/wiki/pages/
```

输出格式：

```
=== LNT15 报告 ===
扫描文件: 47

[1] 开启行前缺空行: 3 处
  - ch07-how-to-make-an-almond.md:120 (::: table)
  - ch08-apples-or-indians.md:96 (::: image)

[2] 闭合行后缺空行: 6 处
  - ch07-how-to-make-an-almond.md:119
  - ch09-zebras-unhappy-marriages-anna-karenina.md:65

[3] ::: 后缺空格: 0 处

[4] ::: 后多余空格: 1 处
  - ch05-historys-haves-and-have-nots.md:42 (:::  table)

[5] TYPE 后多余空格: 0 处

[6] 行末尾随空格: 12 处
  - ch01-up-to-the-starting-line.md:15
  - ch01-up-to-the-starting-line.md:33

总计: 22 处问题
```

### 自动修复

```bash
python3 wiki/scripts/lint_block_format.py --dir docs/wiki/pages/ --fix
```

## 与现有基因的关系

| 基因 | 关系 |
|------|------|
| FIX24-pn-structure-verify | 互补：FIX24 B1 仅检查 `:::` 后缺空格（PN 上下文），LNT15 覆盖更完整的区块格式 |
| PRE14-normalize-table-blocks | 前置：PRE14 将表格包装为 `::: table`，之后用 LNT15 统一格式化 |
| PRE13-normalize-fig-blocks | 前置：PRE13 生成 `::: image` 块，之后用 LNT15 统一格式化 |

## WU 说明

5 WU（全库扫描 2 WU + 自动修复 2 WU + 验证 1 WU）。
