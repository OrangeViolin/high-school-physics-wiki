---
id: FIX2-restore-citation-body
group: FIX
wu: 3
diff_limit: 10-30行
sources: [shiji-kb]
scope: general
applicable: true
priority: P0
tags: [fix, citation, content]
born: 2026-05-10
---

# R2 restore-citation-body — 恢复空洞引文节内容

**定义**：引文节标题存在但内容空洞（只有标题+链接列表，无 blockquote 摘录）时，从历史版本恢复完整引文内容。

## 触发条件

- 引文节（如 `## 原文引文`、`## 语料引用`）存在但无 `> ` 开头的引文摘录
- 历史版本有完整引文内容

## 执行步骤

1. 从 history JSON 定位最近一个含 `> ` 引文的版本
2. 提取完整引文内容
3. 用编辑脚本替换当前空洞的引文节（需加 `--allow-citation-edit` 若脚本有此保护）

## 后置检查

- 节中含 `> ` blockquote 摘录 + PN 引注
- 字数大于前版（内容已恢复）
