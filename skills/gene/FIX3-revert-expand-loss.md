---
id: FIX3-revert-expand-loss
group: FIX
wu: 3
diff_limit: 5-40行
sources: [shiji-kb]
scope: general
applicable: true
priority: P0
tags: [fix, content, rollback, batch]
born: 2026-05-17
---

# R3 revert-expand-loss — 恢复 expand 操作导致的内容丢失

**定义**：当 expand/enrich 操作导致内容丢失（整页覆盖时误删已有节）时，批量恢复所有缺失节。

## 触发条件

- `check_size_loss.py <slug>` 输出 critical
- 最近一次操作为 expand/enrich 类型
- 历史版本包含当前版本缺失的节

## 执行步骤

1. 运行 `check_size_loss.py <slug>` 确认 critical 和 `lost_sections` 列表
2. 对每个缺失节，执行 R1 restore-lost-section
3. 保留 expand 写入的新内容，仅追加缺失节

## 后置检查

- `check_size_loss.py` 返回 safe
- 所有历史节均存在于当前页面
- expand 新增的内容保留（不回滚新内容，只补回丢失内容）

## 辅助脚本

```bash
python3 wiki/scripts/butler/check_size_loss.py <slug>
```
