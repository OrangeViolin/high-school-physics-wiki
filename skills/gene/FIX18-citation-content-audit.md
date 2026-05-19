---
id: FIX18-citation-content-audit
group: FIX
wu: 30
diff_limit: 审计报告最多 20 行
sources: [shiji-kb]
applicable: true
priority: F-P0
scope: general
tags: [detect, fix, citation, pn]
born: 2026-05-17
---

# FIX18 citation-content-audit — 引文语义级精确审计

**定义**：引文内容与原文对齐审计——检查 PN 引用的文本是否与 corpus 实际段落一致、引文边界是否切割句子、引文是否包含正确标点边界。

## 前置条件

- wiki 已构建且 corpus 段落可检索
- PN（段落编号）已在页面中使用
- corpus 原文文件可访问

## 执行步骤

1. 随机抽取 N 个包含 PN 引用的页面（N ≥ 5）
2. 对每页逐条引文执行：
   - 取出引文标注的 PN，到 corpus 中定位对应段落原文
   - 比对引文截取的文本是否与原文一致（逐字对齐）
   - 检查截取边界是否为句子边界（非句中截断）
   - 检查引文首尾是否包含正确标点（句号/引号/括号配对）
   - 记录不匹配的实例
3. 统计正确率，归纳典型错误模式（如跨句截断、标点缺失、文本错位）
4. 对边界违规实例执行批量修复
5. 输出审计报告（含正确率百分比、错误模式分布、修复建议）

## 后置检查

- 修复后重新抽检，正确率 ≥ 95%
- 审计报告已存档供下次对比
