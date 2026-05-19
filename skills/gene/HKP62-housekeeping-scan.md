---
id: HKP62-housekeeping-scan
wu: 60
diff_limit: 只写 housekeeping_queue.md
sources: [shiji-kb]
applicable: true
priority: H-P3（每11轮）
scope: general
tags: [detect, audit, quality, scan]
born: 2026-05-17
---

# HKP62 housekeeping-scan — 全库健康扫描

**定义**：全库健康检查，发现质量问题并写入 housekeeping_queue.md。不修改任何页面。

## 触发时机

- 每 11 轮自动触发（`round % 11 == 0`）
- 或队列为空时手动触发

## 检测项

| 问题类型 | 检测方式 | 写入优先级 |
|----------|----------|-----------|
| broken wikilink（≥3次引用） | discover_wanted.py | H-P1（HKP1） |
| broken wikilink（1–2次） | discover_wanted.py | H-P2（HKP5/C2） |
| stub 页超 30 天未更新 | mtime + quality | H-P2（HKP2） |
| description 为空/占位 | frontmatter 检查 | H-P2（HKP9） |
| 无 PN 引注 | grep 计数 | H-P2（B2/HKP3） |
| 无相关词条节 | grep `^## 参见` | H-P2（HKP5） |
| 单字页面（id 长度=1） | id 长度检查 | H-P1 |

## 执行步骤（见 local/）

1. 运行 discover_wanted.py 找 broken links
2. 运行 compute_quality.py --report 看质量分布
3. 检查各问题类型，去重写入 housekeeping_queue.md

## 后置检查

- housekeeping_queue.md 有更新
- 没有修改任何 wiki 页面
