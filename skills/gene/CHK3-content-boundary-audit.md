---
id: CHK3-content-boundary-audit
group: CHK
wu: 25
diff_limit: 审计报告每页 5 行
sources: [shiji-kb]
applicable: true
priority: C-P1
scope: general
tags: [detect, audit, content]
born: 2026-05-14
---

# CHK3 content-boundary-audit — 内容边界/原创范围审计

**定义**：区分"书内原文"、"书外补充"、"洞察分析"三类内容——审计页面是否超出项目原始语料范围，管理书外/洞察标签，检查 append-only 合规。

## 前置条件

- 项目已明确界定原始语料范围
- append-only 规则已写入项目规范

## 执行步骤

1. 扫描全 wiki 页面，对每个页面内容进行三类判定：
   - **书内原文**：内容完全基于项目原始语料，无外部扩展
   - **书外补充**：包含超出原始语料的背景知识、相关概念、延伸介绍
   - **洞察分析**：包含编辑者的综合分析、对比、评论、观点提炼
2. 对书外补充类页面/章节标记 tag: book-external
3. 对洞察分析类页面/章节标记 tag: insight
4. 审计 append-only 规则合规性：
   - 是否有内容被删除或覆盖（违反 append-only）
   - 是否有页面被篡改而非追加
5. 列出超出项目原始语料范围的页面清单，供用户裁决（保留/降级/删除）
6. 输出审计报告

## 后置检查

- 书外/洞察标签已正确标记
- append-only 违规已报告并记录
- 用户已对越界页面做出裁决
