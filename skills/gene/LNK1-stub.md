---
id: LNK1-stub
group: LNK
wu: 40
diff_limit: 12行
sources: [shiji-kb]
applicable: true
scope: general
tags: []
born: 2026-05-10
---

# LNK1-stub — 建存根

**定义**：为 broken wikilink 或低频词条建立最小化存根，让断链变为有效页面。

## 前置条件

- 页面文件不存在
- 词条在语料中可检索到至少 1 处上下文

## 执行步骤

1. 用语料搜索获取最多 3 条命中，提炼 1 句描述
2. 按最小 frontmatter 模板创建（见 local/）
3. 更新注册表

## 最小模板（通用）

```markdown
---
id: 词条名
type: [type]
label: 显示名
description: 一句话描述（含来源依据）。
quality: stub
---

# 显示名

一句简介。

## 参见

- [[相关词条]]
```

## 关键规则

- 正文 < 100 字（超出则改用 NEW1-create-page）
- 描述必须有语料依据，不得凭空编造
- 不得写总结式 blockquote（应是真实原文引用）

## 后置检查

- 文件存在，frontmatter 含 type + description
- quality: stub
