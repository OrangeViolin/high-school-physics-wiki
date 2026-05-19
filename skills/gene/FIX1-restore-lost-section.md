---
id: FIX1-restore-lost-section
group: FIX
wu: 2
diff_limit: 5-30行
sources: [shiji-kb]
scope: general
applicable: true
priority: P0（最高优先级）
tags: [fix, content, history]
born: 2026-05-10
---

# R1 restore-lost-section — 恢复丢失节

**定义**：当前页面缺少历史版本中存在的节时，从 history JSON 中提取并恢复。

## 触发条件

- 页面缺少某节（`## 引文`、`## 背景`等）
- `docs/wiki/history/<slug>.json` 的历史版本含该节
- `check_size_loss.py` 可辅助确认

## 执行步骤

1. 确认历史版本中含目标节
2. 从 history JSON 提取最近包含该节的版本内容
3. 用编辑脚本将节插回当前页（插入位置：`## 参见` / `## 相关词条` 之前）
4. 运行 `check_size_loss.py` 确认恢复后状态

## 后置检查

- 目标节在写入后存在
- `check_size_loss.py` 返回 safe（若有此脚本）
- append-only：不得在恢复节的同时删除其他内容
