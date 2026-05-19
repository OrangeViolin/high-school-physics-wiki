---
id: SCN20-chapter-scan-progress
group: SCN
wu: 10
diff_limit: 每轮一次
sources: [three-body]
scope: general
applicable: true
origin: three-body wiki/scripts/chapter_scan.py——逐章扫描进度追踪；2026-05 移植
tags: [discover, scan, coverage]
born: 2026-05-17
---

# SCN20 chapter-scan-progress — 逐章扫描进度追踪

**定义**：管理按章节系统扫描的知识发现工作流。自动检测章节 → 扫描（输出已有/缺失实体） → 推进 → 记录统计的完整闭环。支持断点续扫。

与 SCN2 的分工：SCN2 是单章深度扫描方法论，本动作提供跨章扫描的进度管理和工作流编排工具。

## 脚本

```bash
# 查看进度
python3 wiki/scripts/chapter_scan_progress.py status

# 查看下一章
python3 wiki/scripts/chapter_scan_progress.py next

# 扫描当前章节（输出章节文本 + 已知/断裂 wikilink）
python3 wiki/scripts/chapter_scan_progress.py scan

# 扫描指定章节
python3 wiki/scripts/chapter_scan_progress.py scan --chapter 三体I-05

# 推进到下一章
python3 wiki/scripts/chapter_scan_progress.py advance

# 记录本轮发现
python3 wiki/scripts/chapter_scan_progress.py record-found --found 5 --queued 3

# 重置进度
python3 wiki/scripts/chapter_scan_progress.py reset
```

## WU 说明

10 WU（设置与章节检测 2 WU + 扫描编排 3 WU + 进度管理 2 WU + 统计分析 2 WU + 审查 1 WU）。实际扫描每章约需额外 5–8 WU（由 SCN2 覆盖）。
