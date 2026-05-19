---
id: IMG2-gen-image-prompt
group: IMG
wu: 3
diff_limit: 1-2行 frontmatter + 1行日志
sources: [shiji-kb]
scope: general
applicable: partial
tags: []
born: 2026-05-17
---

# G2 gen-image-prompt — 生成配图提示词

**定义**：当 G1 fetch-image 失败（Wikimedia 无合适来源）时，为页面生成 AI 生图提示词并写入队列。

## 触发条件

- G1 已执行但返回 found=false
- 或页面无图且确认公开来源不存在

## 执行步骤

1. 根据页面内容构造 AI 生图提示词（英文，包含风格/时代/人物特征）
2. 追加到 `wiki/logs/butler/image_prompts.md`：
   ```markdown
   - [ ] [[词条名]] (type) — 显示名
     prompt: <AI生图提示词>
     added: YYYY-MM-DD
   ```
3. 在页面 frontmatter 追加占位字段：`image_prompt: pending`

## 后置检查

- `image_prompts.md` 有新增条目
- 页面有 `image_prompt:` 字段

## 本项目适用性

对于概念类页面（如"感知机"、"反向传播"）无 Wikimedia 图片，可用此动作积累生图队列，待人工确认后生成。
