---
id: BLK2-wikify-chapters
group: E
wu: 500
diff_limit: 批量章节文件
sources: [three-body]
scope: sci-fi
applicable: false
---

# E2 wikify-chapters — 章节原文批量链接化

**定义**：每次新增实体页后，对章节原文页做全量链接化（幂等操作）。

## ⚠️ 本项目不适用

此动作专为 three-body wiki 设计：该项目将三部曲原文分章存储为 wiki 页面，新建实体后需批量在章节页中补充 wikilink。

ai-history wiki 的 corpus 是只读文本（不是 wiki 页面），不需要对语料做链接化。`wiki/data/sentence_index/` 存储的是书本原文，同样禁止 wikify，必须保持纯文本。

## 锚点法（名场面链接）

three-body 特有技术：将名场面的原文标志性短语加入 aliases 字段，`wikify_chapters.py` 自动将该短语渲染为 `[[词条名|原始短语]]`，可见文字不变。

## 参考

若将来 ai-history 将章节内容结构化为 wiki 页面，参考 three-body 的 E1 + wikify_chapters.py 实现。
