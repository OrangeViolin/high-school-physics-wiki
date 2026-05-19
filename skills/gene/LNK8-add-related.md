---
id: LNK8-add-related
group: LNK
wu: 10
diff_limit: 5行
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P2
tags: []
born: 2026-05-10
---

# LNK8 add-related — 补相关词条节

**定义**：为缺少"相关词条"节的页面补充该节，增加 wiki 导航价值。

## 前置条件

- 页面存在
- 页面无 `## 相关词条` / `## 参见` 节（或该节为空）
- 有 ≥ 2 个相关页面可链接

## 执行步骤

1. 根据页面内容和 wikilink，找出 3–6 个关联最强的词条
2. 追加节（节名见 local/，不同项目可能不同）：
   ```markdown
   ## 参见

   - [[词条A]]
   - [[词条B]]
   ```
3. 通过编辑脚本追加

## 后置检查

- 节存在且有 ≥ 2 条 wikilink
- 链接的目标页面均存在
