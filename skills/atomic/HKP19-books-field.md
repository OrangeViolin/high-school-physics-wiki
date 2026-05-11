---
id: HKP19-books-field
group: H
wu: 5
diff_limit: 1行
sources: [three-body, honglou]
applicable: false
---

# HKP19 books-field — 补出场书册字段

**定义**：为 `books` 字段缺失或为空的页面，从语料判断词条出场的书册，写入 frontmatter。

## ⚠️ 本项目不适用

`books` 字段专为多卷本小说 wiki 设计（如三体三部曲、红楼梦）——记录词条出场于哪一卷。

ai-history wiki 不使用 `books` 字段，此动作不适用。

## 参考（供多卷本 wiki）

```yaml
books: [三体I, 三体II]   # 三体 wiki
books: [红楼梦]          # 红楼梦 wiki
```

判断方法：`corpus_search.py` 输出的 PN 前缀（如 `1-`、`2-`、`3-`）即表示书册号。
