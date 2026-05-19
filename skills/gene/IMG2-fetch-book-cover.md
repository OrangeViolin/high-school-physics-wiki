---
id: IMG2-fetch-book-cover
group: IMG
wu: 2
diff_limit: 1-2行 frontmatter
sources: [shiji-kb]
applicable: full
scope: general
tags: []
born: 2026-05-12
---

# G2 fetch-book-cover — 获取书籍封面

**定义**：为 type=reference 且 tag=book 的页面，从 Open Library / Google Books / Amazon 等渠道获取封面图像，写入 frontmatter。

## 前置条件

- 页面 `type=reference`，tags 含 `book`
- frontmatter 无 `image` 字段
- 页面非 stub（可选，优先高质量页面）

## 执行步骤

1. 用 ISBN（如有）或书名搜索 Open Library Covers API：`https://covers.openlibrary.org/b/isbn/{isbn}-L.jpg`
2. 未找到则搜索 Google Books API
3. 仍未找到则在 Amazon 手动搜索
4. 下载封面图到 `site/wiki/images/covers/{slug}.jpg`
5. 用编辑脚本在 frontmatter 追加 `image` 字段：
   ```yaml
   image: images/covers/{slug}.jpg
   image_credit: Amazon / Google Books / Open Library
   ```

## 图片命名规范

```
images/covers/{page-slug}.jpg
```

所有封面统一放在 `images/covers/` 子目录下，以页面 slug 命名，jpg 格式。

## 后置检查

- `image` 字段存在
- 文件实际存在于 `site/wiki/images/covers/`
- 图片宽高比 ≈ 2:3（典型书籍封面比例）
- 图片分辨率 ≥ 200px × 300px

## 批量执行建议

本动作设计为可批量执行（每次 10-20 本），通过脚本循环处理：

```
python3 wiki/scripts/butler/fetch_book_covers.py --batch 20
```

参见 local/IMG2-fetch-book-cover.md 获取本项目特定配置。
