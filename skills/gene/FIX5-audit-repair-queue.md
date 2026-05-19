---
id: FIX5-audit-repair-queue
group: FIX
wu: 1
diff_limit: 0行（只扫描不修改）
sources: [shiji-kb]
scope: general
applicable: true
trigger: 每11轮或手动触发
tags: [detect, audit, size, batch]
born: 2026-05-17
---

# R5 audit-repair-queue — 内容损失扫描

**定义**：对最近 N 轮 expand/enrich 操作的页面批量运行 `check_size_loss.py`，将 critical 结果写入 housekeeping_queue.md 的 `[repair]` 队列。

## 触发条件

- 每 11 轮（与健康度快照同步）
- 或手动触发（当怀疑某轮操作有内容损失时）

## 执行步骤

1. 从 actions.jsonl 找最近 N 轮的写入操作页面列表
2. 对每页运行 `check_size_loss.py`
3. critical 结果 → 追加到 housekeeping_queue.md：
   ```markdown
   - [ ] [repair] R3 revert-expand-loss | [[页面名]] | check_size_loss: critical
   ```
4. **不修改任何页面**（此动作只发现，不修复）

## 后置检查

- `housekeeping_queue.md` 有新增 `[repair]` 条目（若有 critical）
- 没有修改任何 wiki 页面
