---
id: SCN24-coverage-scan
group: SCN
wu: 200
diff_limit: 只写 queue.md
sources: [three-body]
applicable: true
priority: H-P3（每37轮）
scope: general
tags: [discover, scan, coverage]
born: 2026-05-17---

# SCN24 coverage-scan — 语料覆盖扫描

**定义**：扫描全部语料章节，检查每章节关键词条是否已建立页面，缺失词条写入 queue.md。

## 与 D2 chapter-scan 的区别

- D2 chapter-scan：精读某单章，发现章内所有未建页实体（单次任务）
- SCN24 coverage-scan：周期性全库扫描，重点检查"已有一定页面数但仍有缺口"的章节

## 前置条件

无（周期任务，每 37 轮）

## 执行步骤

1. 按章节遍历所有原文内容
2. 重点章节（核心章节，见 local/）：检查关键词条是否有对应页面
3. 缺失词条写入 queue.md P2：
   ```markdown
   - [ ] P2 create | 词条名 | type | QLT3扫描：第N章提及但无页面
   ```
4. 记录扫描进度到 actions.jsonl

## 后置检查

- queue.md 有新增条目
- 没有修改任何 wiki 页面
