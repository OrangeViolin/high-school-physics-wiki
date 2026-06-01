# RFC-memex-0035: rev_id 在 revert / 内容重复时碰撞，diff 数据写坏

- **Status**: implemented
- **Date**: 2026-06-01
- **Issue**: https://github.com/baojie/memex/issues/240
- **Source wiki**: memex
- **Target**: `wiki/scripts/record_revision.py`、`wiki/scripts/backfill_recent.py`

---

## Problem

浏览 liangjing wiki diff（如 `#?diff=尾声&rev=2iDxfZ`）发现大量异常：
- 内容完全相同的行（如「[031-001][[年号|宣德]]元年八月壬午。」）被显示为 `del+add`
- 不相关的行被字符级 diff 强行配对（如「[031-026]陆武所撰《病逸漫记》」配「[031-001]宣德元年八月壬午」）

调查发现根因不在前端 diff 渲染，而在 **history 数据本身写坏了**：

| Wiki | 受影响页面 | 比例 |
|---|---|---|
| **liangjing** | 609/690 | **88%** |
| **hitchhiker** | 287/544 | **53%** |
| investor | 5/837 | 0.6% |
| ggs | 1/1352 | 0.07% |
| aima | 0/2700 | ✓ 干净 |

具体表现：同一页的 `history/<bucket>/<page>.jsonl` 中**同一 rev_id 出现多次**，parent 完全不同。例：

```
liangjing/docs/wiki/history/we/尾声.jsonl
  oxzPEn  ts=...659  parent=None    (snap)
  ...
  2iDxfZ  ts=...836  parent=H1C7GQ  (delta dl_len=108)
  wAEcmz  ts=...930  parent=2iDxfZ  ← ts 比 idx 0 还早
  ...
  2iDxfZ  ts=...894  parent=BL2kpV  (delta dl_len=10755)  ← 重复 ID
```

aima 干净 + liangjing/hitchhiker 严重，关联因素是「是否跑过 backfill_recent.py mtime 模式」。

## Root cause

### 1. rev_id 完全由内容 sha 决定

`wiki/scripts/record_revision.py:186`：

```python
rev_id = _base62_id(sha)   # base62(sha256(content)[:6])
```

**内容相同 → rev_id 相同**。revert / 巧合恢复 / A→B→A 都产生相同 rev_id。

### 2. dedup 只看 last 一条

`record_revision.py:167`：

```python
if last and last.get("id") == _base62_id(sha):
    return 0   # 跳过
```

中间隔了改动后再 revert，本检查通不过 → 同 rev_id 被 append 第二次。

### 3. backfill_recent.py mtime 模式 snap 路径 `old_content` 永远空

`backfill_recent.py:178-184`：

```python
if last and last.get("v") == 2:
    if last.get("t") == "snap":
        old_content = ""
    else:
        old_content = ""   # "delta 重建较复杂，从空开始"
else:
    old_content = ""
```

三个分支全是空。snap 分支后续 `_diff(old_content, content)` → 整页被记成全新增。
注释自欺欺人地写"较复杂从空开始"。

### 4. backfill_recent.py 两种模式的 dedup 都不扫 history 文件

- mtime 模式 line 173-175 只查 `existing_recent` set（recent.* 当前窗口）
- git 模式 line 421-422 同样

→ revert 改动既会丢失到 recent.\*，又会跟 history 文件里同 rid 的旧记录冲突。

### 5. git 模式 parent_hash 用 `commit^` 取第一父

`backfill_recent.py:426`：

```python
parent_hash = git("rev-parse", f"{c['hash']}^").strip()
```

merge commit 时不对；跨多个不修改该文件的 commit 时错位。应改用
`git log --format=%H -2 -- <rel>` 取真正"上一次修改该文件的 commit"。

### 6. 重建后的 delta 链不可信

backfill 多次运行 + revert，history 文件里同 rid 多次出现、ts 不单调、parent 指向歧义。
`reconstructContentV2` 按 entries[] 数组顺序 apply delta，但每条 delta 的 `dl` 是基于
**它写入时的 parent_ln** 算的，跟「按 idx 顺序累积应用」得到的 ln 完全不一致 →
重建出来的 content 不是该 rev 的真实内容 → diff 一路错。

**结论**：现有 history 数据已是「不可逆债务」，重命名 ID 不能修好 delta 语义。本 RFC 只
保证**未来不再坏**；历史数据不动（liangjing/hitchhiker 等用户接受现状）。

## Proposed change

### A. `record_revision.py` —— rev_id 防碰撞 + 全量 dedup

dedup 改为扫全 history：

```python
existing_ids = {e.get("id") for e in entries}
base_id = _base62_id(sha)
if last and last.get("id") == base_id:
    print(f"= {page} 内容与 latest 相同，跳过")
    return 0
if base_id in existing_ids:
    # revert / 内容重复：生成唯一后缀 rev_id
    n = 2
    while f"{base_id}.{n}" in existing_ids:
        n += 1
    rev_id = f"{base_id}.{n}"
else:
    rev_id = base_id
```

新形态 rev_id：`<base>.<n>` 或保留 6 字符 base。URL 兼容性不破。

### B. `backfill_recent.py` —— 同步修 dedup 逻辑

抽出公共函数 `_unique_rev_id(base_id, existing_ids, last_id)` 在 record/backfill 共享。

### C. `backfill_recent.py` —— 修复 mtime snap 路径 `old_content`

抽出 `_rebuild_parent_content(entries, regs)` 工具函数（沿用 record_revision.py
现有 line 207-220 的 snap 路径逻辑），让 mtime 模式调用：

```python
old_content = _rebuild_parent_content(hist_entries, regs)
```

消除"整页全 +"现象。

### D. `backfill_recent.py` —— 修复 git 模式 parent_hash

```python
prev = git("log", "--format=%H", "-2", c["hash"], "--", rel).splitlines()
parent_hash = prev[1] if len(prev) > 1 else None
old_content = git_file_at(parent_hash, rel) if parent_hash else ""
```

### E. 测试

新增 `wiki/scripts/test/test_revision_collision.py`：

1. 临时 wiki 结构，初始为空
2. 写入内容 A → rev `aaaaaa`
3. 改成 B → rev `bbbbbb`
4. 改回 A → 应当产生 `aaaaaa.2`，**而非重复 `aaaaaa`**
5. 验证 history 文件无重复 ID
6. 验证 recent.diff.jsonl 的每条 rev_id 唯一
7. 再改回 A.modified → 应当生成新唯一 ID
8. 再 revert 到 A → 应当生成 `aaaaaa.3`

测试已经手动验证过 bug 存在（commit log 中的 `FoLo4D` 复现），实施后必须通过。

## Alternatives

- **A1**：rev_id 加时间戳前缀（如 `20260601-2iDxfZ`）。完全消除碰撞但 URL 长度翻倍，
  已发布 6 字符短 ID 全失效。
- **A2**：rev_id sha 截断到 12 字节。内容完全相同（revert）时仍碰撞，**不解决问题**。
- **A3**：禁止内容完全 revert。改用户行为，不可取。

## Risks

1. `<base>.<n>` 形态后，前端 URL 路由、history 渲染、diff 渲染都需要兼容点号。
   需确认：`router.js`、`diff/index.js`、`recent/*.js`。
2. backfill_recent.py 改 parent_hash 算法可能改变历史回填顺序；dedup 兜底应能保证幂等。
3. 不修历史数据 → liangjing/hitchhiker 现有 diff 显示异常**永久存在**。需在 wiki
   层面给用户提示（或后续单开 RFC 做数据迁移，本 RFC 不含）。

## References

- 调查日志：会话 2026-06-01
- 影响范围扫描：本 RFC 表
- 已尝试的数据迁移脚本（弃用）：`/tmp/fix_dup_rev_ids.py`，证实"重命名 ID 不能修好
  delta 语义"
- 已 commit 相关：`6a08bd1` (diff/index.js fall-through)、`99dbc01` (dist rebuild)

## Implementation

**Commit**: `f3a3bf0` implement RFC-memex-0035: rev_id 防碰撞 + 修复 backfill old_content

按 RFC §A-E 全部 faithful 实施。端到端测试在 liangjing 真实环境跑 A→B→A 验证通过：
- rev_1=`spxEVV` / rev_2=`QXa6Ie` / rev_3=`spxEVV.2`
- history 三条 ID 全唯一，recent.diff 三条 ID 全唯一
- 单元测试三项（unique 后缀、多次 revert 后缀递增、连续相同跳过）全过

**遗留**（不属本 RFC 范围，已建议另起 RFC）：
- Python `v2_history._apply_delta` 排序批量 del+ins 与 JS `applyDelta` 顺序 splice
  语义不一致 → reconstruct 出错位（行序颠倒）。本 RFC 实施后的端到端测试在 diff UI
  上仍可见此症状，但不属于 rev_id 碰撞问题。
