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
consumes: data/scan_blacklist.txt
---

# SCN2 chapter-scan — 章节精读扫描

**定义**：精读某一章的全文，系统性发现章内遗漏的、与该 wiki 主题相关的实体页面。

## 与 SCN1-discover 的区别

SCN1 靠工具统计 broken links，SCN2 靠人工阅读语料发现未被引用的实体（无 broken link 但应该建页面的词条）。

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
3. 实体领域判别：对每个候选，判断是否与本 wiki 主题直接相关。不相关的直接跳过。
4. 执行 **SCN6 质量门控**：对候选执行红旗检验（过短/通用词/语料命中 0 次/已在黑名单等任一命中则跳过）
5. 与 existing pages 比对，找出缺口
6. 过滤规则（SCN6 通过后）：
   - 排除已在 queue.md 中的词条（去重）
   - 排除已有页面的词条
   - 排除 `data/scan_blacklist.txt` 非注释行中的 slug
   - broken link 引用次数 ≥ 3 → P1；1–2 次 → P2
7. 写入 queue.md，加章节标注：
   ```markdown
   - [ ] P1 create | 词条名 | type | 第N章核心实体，broken link × N
   ```
8. 在 actions.jsonl 记录本次扫描章节和发现数量

## 后置检查

- queue.md 有新增条目，无重复
- 未将已有页面或黑名单中的 slug 入队
- SCN6 过滤日志中记录被拒绝的候选数量
- 在 actions.jsonl 记录本次扫描章节和发现数量
