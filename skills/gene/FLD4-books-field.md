---
id: FLD4-books-field
group: FLD
wu: 5
diff_limit: 1行
sources: [three-body]
scope: literary-fiction
applicable: true
tags: []
born: 2026-05-10---

# FLD4 books-field — 补出场书册字段

**定义**：为 `books` 字段缺失或为空的页面，从语料判断词条出场的书册/卷次，写入 frontmatter。

适用于多卷本作品（长篇小说三部曲、多卷史书、系列作品）的 wiki。

## 适用条件

| 条件 | 说明 |
|------|------|
| 多卷本结构 | 作品分多卷/多册/多部 |
| 章节编号含卷号 | PN 编号前缀可区分卷册（如第一册 PN 以 `1-` 开头） |
| 出卷号有信息价值 | 记录词条出现在哪一卷有助于检索 |

## Frontmatter 示例

```yaml
books: [卷一, 卷二]        # 示例：词条出现在卷一和卷二
books: [第一部]             # 示例：词条仅出现在第一部
```

## 检测方法

通过 `corpus_search.py` 输出的 PN 前缀（如 `1-`、`2-`、`3-`）判断词条出现的卷册，汇总后写入 frontmatter。

## WU 说明

5 WU（含语料扫描 3 WU + 字段写入 2 WU）。
