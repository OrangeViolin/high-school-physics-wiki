---
name: RSN3-contradiction-detect
group: RSN
description: 矛盾/反常检测——批量扫描事件和事实数据，识别违反常识/制度的反常事实和跨版本矛盾。
wu: 40
scope: classical-chinese
applicable: true
sources: [shiji-kb]
tags: [detect, audit, content, hallucination]
born: 2026-05-14---

# RSN3: 矛盾/反常检测

基于已构建的事件索引和原子事实，批量扫描识别：
- 跨篇章矛盾（同一事件的不同记载）
- 反常事实（违反常识、制度、规律的异常点）
- 时间矛盾（纪年不一致）
- 数量矛盾（同一事件数据差异 >10 倍）

## 适用范围
- **scope: classical-chinese** — 古籍矛盾检测
