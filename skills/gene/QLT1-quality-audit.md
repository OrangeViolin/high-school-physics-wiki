---
id: QLT1-quality-audit
group: QLT
wu: 100
diff_limit: 0行（只产出报告）
sources: [shiji-kb]
scope: general
applicable: true
priority: H-P3（每11轮）
tags: [detect, audit, quality, sample]
born: 2026-05-10---

# QLT1 quality-audit — 随机质量抽查

**定义**：随机抽取 5 个页面，逐项运行 Q-check，记录问题到 queue.md。

## 与 HKP62 的区别

- HKP62 housekeeping-scan：全库扫描，脚本驱动，找系统性问题
- QLT1 quality-audit：随机抽样，人工阅读，发现工具漏检的问题

## 执行步骤

1. 随机选 5 个页面（排除 stub 类型）
2. 对每页运行 Q-check（见 local/ 中的质量标准）：
   - frontmatter 字段完整？
   - 内容有语料依据？
   - PN 格式正确且可追溯？
   - blockquote 原文未被修改（surface form）？
   - 有无无据断言？
3. 发现问题 → 追加到 queue.md 对应优先级

> **PN 括号**：`WIKI_LANG=zh` 用全角 `（NNN-PPP）`，`WIKI_LANG=en` 用半角 `(NNN-PPP)`。


## 后置检查

- 5 页均已检查
- 问题已写入 queue.md（或记录"本轮无问题"）