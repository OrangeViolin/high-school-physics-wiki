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

1. 扫描全 wiki 页面，对每页的**每个句子**进行三类判定（句子边界不清晰时退化到段落末尾，不以页面为颗粒度）：
   - **书内原文**：内容完全基于项目原始语料，无外部扩展
   - **书外补充**：超出原始语料的背景知识、相关概念、延伸介绍
   - **洞察分析**：编辑者的综合分析、对比、评论、观点提炼
2. 对含书外补充句子的页面标记 tag: book-external；若整页均为书内原文则不加标记
3. 对含洞察分析句子的页面标记 tag: insight；若整页均为书内原文则不加标记
4. 审计 append-only 规则合规性：
   - 是否有内容被删除或覆盖（违反 append-only）
   - 是否有页面被篡改而非追加
5. 列出包含书外/洞察**句子**的页面清单，标注具体句子位置，供用户裁决（保留/降级/删除）
6. 输出审计报告

## 后置检查

- 书外/洞察标签已正确标记
- append-only 违规已报告并记录
- 用户已对越界页面做出裁决
