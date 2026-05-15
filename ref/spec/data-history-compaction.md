# Revision History 存储优化

> History 以 JSONL 逐条存储每页修订历史。每条同时保存全文快照和行 diff 导致严重冗余。
> 本文档定义周期快照 + 增量 Patch 的存储方案。
> 基于资治通鉴 Wiki（125,633 条修订）的实践提炼，另有更极致的行 hash 方案见 `line-hash-compaction.md`。

---

## 1. 问题

当前 history 存储格式中，每条 entry 同时保存 `content`（全文快照）和 `diff`（行级变化）。对于有 N 个 revision 的页面，相当于存了 N 份完整正文，第 2–N 份是纯粹冗余。

典型数据（125,633 条修订）：

| 字段 | 大小 | 占比 |
|------|------|------|
| `content`（全文） | 407.5 MB | 58.7% |
| 其中非初始 rev | 372.9 MB | 53.7%（可优化） |
| `diff`（行 diff） | 240.5 MB | 34.7% |
| 元数据 | 45.8 MB | 6.6% |

---

## 2. 方案：周期快照 + 增量 Patch

### 核心思路

- **满存 + 增量交替**：初始 rev 和周期性 rev 存完整 content（snapshot），中间 rev 只存 unified diff（patch）
- **纯文本**：所有 diff 用 unified diff 文本格式存储，gzip 友好
- **Append-Only**：history 文件仍只追加，不修改已有 entry

### Schema

```jsonl
# 初始/周期快照（snap）
{"v":1,"t":"snap","id":"YYYYMMDD-HHMMSS-sha6","ts":"2026-05-05T20:47:13Z",
 "au":"author","su":"summary","sz":1715,"content":"全文 markdown..."}

# 增量 patch
{"v":1,"t":"patch","id":"YYYYMMDD-HHMMSS-sha6","ts":"2026-05-05T21:12:17Z",
 "au":"author","su":"summary","parent":"prev_id","sz":1743,"szb":1715,
 "diff":"  id: 标题\n+new_field: value\n-old_field: old"}
```

| 字段 | 含义 | 出现于 |
|------|------|--------|
| `v` | Schema 版本（当前 = 1） | 全部 |
| `t` | 类型：`snap` / `patch` | 全部 |
| `id` | rev_id，格式 `YYYYMMDD-HHMMSS-sha6` | 全部 |
| `ts` | ISO 8601 时间戳 | 全部 |
| `au` | author | 全部 |
| `su` | summary | 全部 |
| `sz` | 此版本大小（bytes） | 全部 |
| `szb` | 前一版大小（bytes） | patch |
| `parent` | 上一版 id | patch |
| `content` | 全文 markdown | snap |
| `diff` | Unified diff 文本 | patch |

### Snapshot 间隔

**每 25 个 patch 后插入一个 snapshot**。

对最坏情况（109 revs 的文件）：5 个 snapshot + 104 个 patch 即可重建，而优化前存了 109 份全文。

对 98% 的文件（≤20 revs），只有初始 snapshot + 若干 patch，无需周期 snapshot。

---

## 3. 重建算法

```python
def reconstruct(target_rev_id, history_entries):
    """
    从近到远扫描 history 文件，找最近的 snapshot，
    从该 snapshot 的 content 开始，顺序 apply 其后 patch。
    """
    # 1. 找到最近的 snapshot（含目标 rev 之前的）
    snap_idx = find_nearest_snapshot(history_entries, target_rev_id)
    
    # 2. 从 snapshot 的 content 开始
    content = history_entries[snap_idx]["content"]
    
    # 3. 顺序 apply 后续 patch
    for entry in history_entries[snap_idx + 1:]:
        if entry["id"] == target_rev_id:
            break
        if entry["t"] == "patch":
            content = apply_unified_diff(content, entry["diff"])
        # snap 在重建链中直接跳过（已包含完整 content）
    
    return content

def apply_unified_diff(source, diff_text):
    """遍历 unified diff：
      ' ' + text → 从 source 取一行输出
      '-' + text → 跳过 source 一行
      '+' + text → 直接输出
    """
    ...
```

---

## 4. 实施清单

### 迁移

- [ ] 迁移脚本：遍历全部 history 文件，按新 schema 重写
- [ ] 验证：重建一致性检查（所有 revision 重建后与原内容对比）

### 写入

- [ ] `record_revision.py`：新 entry 按 snap/patch schema 写入
- [ ] `record_revision.py`：追踪当前文件中的 patch 计数，到 25 时写 snap

### 前端

- [ ] `renderer.js`：实现 `apply_unified_diff` 函数
- [ ] `renderer.js`：实现 `reconstruct_content`（找到最近 snap → apply patches）
- [ ] 替换原有直接读 `content` 字段的逻辑

---

## 5. 预期收益

| 指标 | 优化前 | 优化后 | 变化 |
|------|--------|--------|------|
| 总磁盘占用 | 100% | ~76% | −24% |
| Revision 总数 | N | N | 不变 |
| 其中 snap | — | ~N/26 | 新增 |
| 其中 patch | — | ~N×25/26 | 新增 |

实际收益取决于 patch 与 content 的大小比。patch 中每行保留 unified diff 的 context，避免频繁 snapshot 带来的存储膨胀。

---

## 6. 替代方案：Line-Hash 存储

对于更大规模的 Wiki（数十万 revision），可考虑更极致的 **Line-Hash 存储**方案：

- 每行内容用 hash 标识，版本只存 hash 数组
- 行索引全局共享，相同行只存一次
- 实测 693 MB → 129.5 MB（−81.3%）

详见 `ref/spec/line-hash-compaction.md`。

---

## 参考来源

- tongjian `ref/spec/history-compaction.md`
- tongjian `ref/spec/line-hash-compaction.md`
- `wiki/scripts/record_revision.py`
