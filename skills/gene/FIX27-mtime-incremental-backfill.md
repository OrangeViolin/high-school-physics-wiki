---
id: FIX27-mtime-incremental-backfill
group: FIX
wu: 15
diff_limit: 每轮全库扫描（增量去重）
sources: [shiji-kb]
scope: general
applicable: true
origin: 文件 mtime 模式增量回填修订历史；与 FIX12（git log 全量回填）互补，适用于日常增量维护和 git 历史不可用场景；RFC-lingao-0003；2026-05 实践
tags: [fix, history, recent, mtime, incremental, backfill]
born: 2026-05-31
---

# FIX27 mtime-incremental-backfill — 基于文件 mtime 的增量修订回填

**定义**：通过扫描页面文件的修改时间（mtime），与已有 history 记录比对，仅对内容发生变化的页面增量生成 `recent/` 和 `history/` 修订条目。与 FIX12（git log 全量回填）互补——FIX12 一次性回填历史缺口，FIX27 用于日常增量维护。

## 问题背景

FIX12 基于 git log 全量回填，适用于首次建立修订历史的场景。但日常运行中存在以下局限：

- **git 历史不可用**：文件通过 rsync/scp 直接部署、工作树 detached HEAD、或仓库不在本地时，git log 无法提供准确的提交序列
- **增量效率**：全量解析 git log 随提交数增长而变慢，而大多数页面并未变化
- **mtime 天然增量**：文件系统的 mtime 属性直接反映"哪些文件被修改过"，无需遍历全部 git 历史

## 执行方式

### 标准模式（mtime）

```bash
python3 wiki/scripts/backfill_recent.py --mode mtime
```

扫描 `wiki/public/pages/` 全部分桶，按 mtime 升序遍历，与已有 history 记录比对 SHA256 内容哈希。跳过内容未变的页面。

### 只跑模式（dry-run）

```bash
python3 wiki/scripts/backfill_recent.py --mode mtime --dry-run
```

仅打印将要回填的页面和记录数，不写入任何文件。

### 混合模式（hybrid）

```bash
python3 wiki/scripts/backfill_recent.py --mode hybrid
```

先以 git log 全量导入，再以 mtime 增量补漏。适用于首次运行时同时覆盖两个数据源。

## 工作流程

### 步骤 1 · mtime 扫描

遍历 `wiki/public/pages/` 下所有 `.md` 文件，提取：
- 相对路径（保持分桶结构）
- 页面 slug（文件名去后缀）
- 文件 mtime

按 mtime 升序排列（模拟 git log --reverse 时序）。

### 步骤 2 · 内容去重

对每个页面：
1. 读取当前文件内容，计算 SHA256 → 截取 6 字节 base62 作为 rev_id
2. 读取已有 history 文件，取最后一条 rev_id：相同则跳过（内容未变）
3. 检查 recent.lite.jsonl / recent.diff.jsonl 中是否已有该 (page, rev_id)：有则跳过

### 步骤 3 · 生成修订记录

对内容有变化的页面，以 v2 格式写入：
- **history/\<page\>.jsonl**：追加一条 snap（满 SNAP_INTERVAL 条后）或 delta 记录
- **recent.lite.jsonl**：追加轻量日志条目（滚动窗口 1000 条）
- **recent.diff.jsonl**：追加行哈希 diff 条目（滚动窗口 1000 条）
- **line_index/**：追加新出现的行哈希（按桶归并）

归档机制：窗口超过 1000 条时，每满 500 条自动归档到 `logs/recent/recent.lite.{n}.jsonl` 和 `logs/recent/recent.diff.{n}.jsonl`。

### 步骤 4 · 并发安全

使用 `logs/recent/recent.lock` 文件锁（flock），确保并发写入时 recent 文件不错乱。

## 与 FIX12 的区别

| 维度 | FIX12（git log） | FIX27（mtime） |
|------|------------------|----------------|
| 数据源 | git log -- pages/ | 文件系统 mtime |
| 适用场景 | 首次全量建历史 | 日常增量维护 |
| 时序精度 | 精确到 commit 时间戳 | 使用当前时间（无历史时间） |
| diff 质量 | 基于 parent commit 的精确 diff | 基于已存快照重建的近似 diff |
| author | 来自 git commit 作者 | 标记为 backfill |
| 速度 | 随提交数增长变慢 | 与文件数线性，不受 git 历史影响 |
| git 依赖 | 必需 | 不需要 |

## 调用时机

- **butler 周期维护**：在 housekeeping scan 中定期调用，确保 recent 记录完整
- **手动编辑后**：当编辑操作未触发实时记录时，运行此命令补录
- **灾备恢复**：页面文件通过非 git 方式恢复后，重建修订历史

## WU 说明

15 WU（mtime 扫描 3 WU + 内容哈希去重 5 WU + history 写入 4 WU + recent 写入 3 WU）。全库全量首次回填每 500 页 +5 WU。
