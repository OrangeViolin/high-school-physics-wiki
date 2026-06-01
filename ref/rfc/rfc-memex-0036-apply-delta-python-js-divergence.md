# RFC-memex-0036: v2_history._apply_delta 与 JS applyDelta 语义不一致

- **Status**: implemented
- **Date**: 2026-06-01
- **Issue**: https://github.com/baojie/memex/issues/241
- **Source wiki**: memex
- **Target**: `wiki/scripts/v2_history.py`

---

## Problem

`v2_history.py` 的 Python `_apply_delta` 与 `wiki/public/plugins/recent/line-resolver.js` 的 JS `applyDelta` 在同一 `dl` 数组上**输出不一致**。

`_compute_delta` 输出的 dl 按 `reversed(sm.get_opcodes())` 反向生成，每个 op 用 parent_ln 中的原位置 `i1` 作 index。这种 dl 必须按数组顺序逐 op 应用、且每个 op 执行时 result 的状态恰好让 index 有效——这正是 JS `applyDelta` 的做法（line-resolver.js）：

```js
for (const op of dl) {
  if (op[0] === 'del') result.splice(op[1], 1);
  else if (op[0] === 'ins') result.splice(op[1], 0, op[2]);
}
```

Python 版（v2_history.py:127-141）反而把 ops 排序后批量执行：

```python
del_ops = sorted([op for op in dl if op[0] == "del"], key=lambda x: -x[1])
ins_ops = sorted([op for op in dl if op[0] == "ins"], key=lambda x: -x[1])
for op in del_ops: ...
for op in ins_ops: ...
```

这种排序破坏了 dl 的有序设计：当 del 集中执行后，result 长度缩短；后续 ins 的 `i1` 若超出 result 长度，`list.insert(n, x)` 退化为 `append`，导致**行序混乱**。

### 量化影响（liangjing 全 wiki）

| 指标 | 数据 |
|---|---|
| 总页面 | 691 |
| 总 delta | 6040 |
| Python/JS 输出不一致的 delta | **5149 (85.2%)** |
| 含不一致 delta 的页面 | **588 / 691 (85%)** |

最小复现：parent `[A,B,C,D,E]` → current `[A,X,C,Y,E]`（双 replace 分散）：

```
dl = [['del', 3], ['ins', 3, 'Y'], ['del', 1], ['ins', 1, 'X']]

JS 顺序 splice:
  del 3:  [A, B, C, E]
  ins 3 Y: [A, B, C, Y, E]
  del 1:  [A, C, Y, E]
  ins 1 X: [A, X, C, Y, E]  ✓ 正确

Python 排序批量:
  del 3:  [A, B, C, E]
  del 1:  [A, C, E]            ← 此时只剩 3 元素
  ins 3 Y: insert(3) on len=3 → append → [A, C, E, Y]
  ins 1 X: [A, X, C, E, Y]  ✗ 错位
```

## Root cause

`_compute_delta` 的 dl 是"流式"指令集（每条按顺序执行时 index 都对应"当前 result"的位置）。Python `_apply_delta` 误以为"批量分类执行更高效"，没意识到批量执行会破坏 index 语义。

注释 line 128-129 显式说"Sorts del ops in DESCENDING order so deleting a high index doesn't shift lower ones" — 设计意图是想做 "**先 del 大 idx 不影响 del 小 idx**"，但忽略了"del 完后 ins 的 idx 还在原 parent 坐标系里"的事实。

JS 实现是对的；Python 是错的。

### 连锁影响

1. **`record_revision.py` 写入的 dl 全部基于"错乱"的 parent_ln 算**
   - line 215-218 重建 parent_ln 用 `_apply_delta`
   - 重建结果跟 frontend JS 看到的内容不一致
   - `_compute_delta(错乱_parent_ln, current_ln)` 算出来的 dl 只在 Python 视角下自洽，JS 重建会跑出不同内容

2. **`backfill_recent.py`（RFC-0035 修复后）用 `_rebuild_parent_content` 算 old_content**
   - 内部用 `_apply_delta`
   - 算出来的 old_content 跟 frontend 看到的"上版"不一致 → diff 仍可能错

3. **`reconstructContentV2` (JS) 重建的内容跟 record 内部假设的不一致**
   - 用户在浏览器看到的 diff 永远跟"真实历史"有偏差

## Proposed change

### A. 改 `_apply_delta` 为 JS 风格顺序 splice

```python
def _apply_delta(ln: list[str], dl: list[list]) -> list[str]:
    """Apply delta operations in dl order (matches JS applyDelta semantics)."""
    result = list(ln)
    for op in dl:
        if op[0] == "del":
            if op[1] < len(result):
                del result[op[1]]
        elif op[0] == "ins":
            idx = min(op[1], len(result))
            result.insert(idx, op[2])
    return result
```

### B. 新增 round-trip 单元测试

`wiki/scripts/test_apply_delta_roundtrip.py`：8+ 个测试用例覆盖：
- 单 replace 扩张/收缩
- 双 replace 分散（触发 bug 的典型场景）
- 全替换、全删、全增、整段重写
- 与 `_compute_delta` round-trip：`_apply_delta(parent, _compute_delta(parent, current)) == current`

已验证全部 case 闭合（见调查日志）。

### C. 新增"与 JS 行为一致性"端到端测试

`wiki/scripts/test_apply_delta_js_parity.py`：用 Python 子进程跑 Node.js（或 puppeteer）调用 `applyDelta`，对随机生成的 (parent, dl) 二者结果必须相等。

或简化版：在 Python 里精确复刻 JS 算法（见 §A），作为参照实现。

## Alternatives

- **A1**：让 JS `applyDelta` 改成 Python 排序风格。**不可取**——Python 排序版逻辑有 bug（已证）；JS 顺序 splice 才符合 `_compute_delta` 设计。
- **A2**：改 `_compute_delta` 输出不同 dl 格式（如 `j1` 取代 `i1`）。**不可取**——会破坏所有现存 dl 数据；前后端都要改。
- **A3**：保留两个版本（Python 兼容旧版、JS 兼容旧版分支）。**不可取**——维护负担、未来谁也对不上。

## Risks

1. **历史数据语义改变**：现存所有 dl 是基于旧错版 `_apply_delta` 算的；新版 `_apply_delta` 重建它们会得到**不一样**的内容。但因为 frontend JS 一直用顺序 splice，新版 Python 重建的内容跟 frontend 看到的一致——这反而是"修对"，不是"修坏"。
2. **record_revision 写入新 dl 与已有 dl 混用**：旧 dl 在 history 文件里不动；新 dl 用新 `_apply_delta` 算的 parent_ln 生成。两者都是"按顺序 splice 还原"，前后兼容。
3. **`/tmp/check_size_loss.py` 等使用 `_apply_delta` 的工具**：需要 grep 找出所有依赖，确认行为变化不会破坏它们。

## Test case

见 §B、§C。已用 8 个 round-trip case 验证修复方案闭合。已用 liangjing 全 wiki 6040 个 delta 扫描确认问题范围（85%）。

## References

- 端到端发现日志：会话 2026-06-01，RFC-memex-0035 ADM2 端到端测试时遭遇
- liangjing 受影响数据：会话 2026-06-01 扫描结果（5149/6040 delta）
- 相关 RFC：[RFC-memex-0035](rfc-memex-0035-revision-id-collision-on-revert.md)（rev_id 防碰撞，与本 RFC 是两个独立 bug）

## Implementation

**Commit**: `12414e9` implement RFC-memex-0036: _apply_delta 改为 JS 顺序 splice 语义
**附加**: `ecf5b77` feat(backfill): 加 --only-page 参数支持单页回填（测试需要）

按 RFC §A-C 全部 faithful 实施：
- A. `_apply_delta` 改为按 dl 顺序逐 op splice（与 JS applyDelta 字节一致）
- B. 9 round-trip case + 200 轮随机 fuzz 全过
- C. Python/JS parity 测试用 `js_apply_reference`（JS 算法精确复刻）做参照

ADM2 端到端验证（在 liangjing 上）：
- 新 `_apply_delta` 重建 revert 后的 page → 与原始 markdown 100% 一致
- diff UI 显示完美 line-level diff（无错位、字符级高亮准确，见会话截图 Image #5）

backfill_recent.py 兼容性验证（在 liangjing 汶水页面）：
- dedup 正确（content=latest 时跳过）
- 幂等（重复跑无重复写）
- 不破坏现有 history（写入只 append，含旧重复 ID 的 entries 全保留）
- snap path old_content 修复确认（不再"整页全 +"）
