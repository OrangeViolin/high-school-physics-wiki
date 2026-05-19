---
id: IMG1-fetch-image
group: IMG
wu: 5
diff_limit: 3-4行 frontmatter
sources: [shiji-kb]
scope: general
applicable: partial
tags: []
born: 2026-05-10
---

# G1 fetch-image — 获取配图

**定义**：为 featured/premium 级页面从 Wikimedia Commons 获取相关图片，写入 frontmatter。

## 前置条件

- 页面 `quality=featured` 或 `quality=premium`
- frontmatter 无 `image` 字段
- stub/basic/standard 页面不做此动作

## 执行步骤

1. 运行 fetch_image.py（见 local/）
2. **found=true**：用编辑脚本在 frontmatter 追加 `image`/`image_caption`/`image_credit`
3. **found=false**：触发 G2 gen-image-prompt

## frontmatter 追加字段

```yaml
image: images/词条名.jpg
image_caption: 图注文字
image_credit: 来源（Wikimedia Commons 等）
```

## 后置检查

- `image` 字段存在
- 图片文件实际存在于 `docs/wiki/images/`

## 本项目适用性

ai-history 的 AI 先驱人物（麦卡锡、图灵、明斯基等）在 Wikimedia 有大量公开图片，featured 级人物页配图价值高。
