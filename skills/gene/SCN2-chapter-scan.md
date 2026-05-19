---
id: SCN2-chapter-scan
group: SCN
wu: 120
diff_limit: queue.md 若干行
sources: [shiji-kb]
scope: general
applicable: true
tags: [discover, scan, coverage]
born: 2026-05-10
---

# D2 chapter-scan — 章节精读扫描

**定义**：精读某一章的全文，系统性发现章内遗漏的实体页面。

## 与 D1 的区别

D1 靠工具统计 broken links，D2 靠人工阅读语料发现未被引用的实体（无 broken link 但应该建页面的词条）。

## 前置条件

- 明确指定章节编号
- 该章上次扫描距今 > 50 轮，或从未扫描

## 执行步骤

1. 读取该章全部内容（用 corpus_search.py `--chapter N`）
2. 提取所有：
   - 专有人名（中文/英文）
   - 系统/程序名
   - 机构名
   - 重要概念/理论
3. 与 existing pages 比对，找出缺口
4. 按 D1 规则写入 queue.md，加章节标注：
   ```markdown
   - [ ] P1 create | 词条名 | type | 第N章核心实体，broken link × N
   ```
5. 在 actions.jsonl 记录本次扫描章节和发现数量

## 后置检查

```
[D2 章节扫描] 第N章：发现X个未建页实体，写入queue.md P1=A, P2=B
```
