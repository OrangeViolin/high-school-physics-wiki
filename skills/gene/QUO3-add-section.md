---
id: QUO3-add-section
group: QUO
wu: 30
diff_limit: 20行
sources: [shiji-kb]
applicable: true
scope: general
tags: []
born: 2026-05-10
---

# B3 add-section — 补主题节

**定义**：针对某一主题，从语料提取多条引文，整体追加为新的 h2 节。

## 与 B1/A2 的区别

- B1 add-quote：追加单条 blockquote 到已有节
- RCH1-enrich-content：追加一个完整叙述性新节
- B3 add-section：追加一个以引文为主体的新节（引文 + 简短叙述）

## 前置条件

- 页面已存在
- 目标主题对应节不存在
- 语料有 ≥ 2 条同主题引文

## 执行步骤

1. 确定节名和节的主题范围
2. 搜索同主题语料段落
3. 起草节：节标题 + 2–4 条 blockquote + 简短叙述串联
4. 追加到页面末尾（不插入已有节中间）

## 后置检查

- 新节不与已有节重名
- 所有引文有 PN
