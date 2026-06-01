# RFC-memex-0036 处理日志

**RFC 标题**: v2_history._apply_delta 与 JS applyDelta 语义不一致
**Source wiki**: memex
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | liangjing 6040 delta 5149 不一致（85.2%）；最小复现 case 明确触发；用户实际遭遇 |
| R 根因准确性 | 2/2 | 定位 `v2_history.py:127-141` 排序批量执行；解释 `_compute_delta` reversed 设计原意；JS line-resolver.js 顺序 splice 是对的 |
| S 方案正确性 | 2/2 | 一函数替换；8 case round-trip 已验证闭合；Alternatives 充分排除 |
| I 影响范围   | 2/2 | 所有 wiki 受益；前后端 reconstruct 从此一致 |
| X 变更风险   | 1/2 | 历史 dl 在新版下重建结果会变（但跟 frontend 一致——其实是修对）；需 grep 所有 `_apply_delta` 调用方确认 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: bug 范围 85% 极广；修复方案干净；测试已先验证；唯一风险是"修对而非修坏"。
**GitHub issue**: https://github.com/baojie/memex/issues/241

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| A | `_apply_delta` 改 JS 顺序 splice 语义 | ✅ | v2_history.py:127-141 重写，保留越界保护 |
| B | round-trip 单元测试 | ✅ | test_apply_delta.py 含 9 case + 200 轮 fuzz |
| C | Python/JS parity 测试 | ✅ | `js_apply_reference` 精确复刻 JS 算法做参照 |

**附加**: backfill_recent.py 加 `--only-page` 参数（不在 RFC 范围，但 ADM2 测试需要）

**单元测试**：
```
=== Round-trip 测试 === 9/9 ✓
=== Python/JS 行为一致性测试 === 9/9 ✓
=== 随机 fuzz 200 轮 (seed=42) ===
  round-trip 失败: 0/200
  parity 失败:     0/200
=== 验证 dl 顺序敏感 ===
  ✓ 顺序执行: [A,X,C,Y,E] (正确)
  ✓ 旧排序版: [A,X,C,E,Y] (错乱，证 RFC 描述的 bug 存在)
```

**RFC-0035 测试回归**：test_revision_collision.py 全过 ✓

**端到端测试 1（diff UI 在 liangjing）**：
- 创建 `_test_rfc_0036` 页面，A→B→A revert
- rev_1=`V8UbsD` / rev_2=`hmCK80` / rev_3=`V8UbsD.2`
- 新 `_apply_delta` 重建 `V8UbsD.2` 内容 = 原始 v1 markdown（100% 一致）
- diff UI（http://localhost:1425/#?diff=_test_rfc_0036&rev=V8UbsD.2）显示完美：
  - frontmatter 大段 same
  - `- # 第二版完全不同` / `+ # 第一版`
  - `- 新的第一段。` / `+ 第一段文字。`
  - `- 新的第二段，多了一行。` / `+ 第二段文字。`
  - `- 完全不同的第三段内容。` / `+ 第三段文字。`
  - `- 新增第四段。`（独立删，无对应 add）
  - 字符级高亮准确

**端到端测试 2（backfill 兼容性，liangjing 汶水）**：
- dedup 正确：content=latest 时跳过 ✓
- 写入：内容修改后写入新 delta ✓
- 幂等：重复跑不重复写 ✓
- 不破坏：旧 history（含已有重复 ID）全保留 ✓
- snap path old_content 修复确认（前面 record_revision e2e 已测）

**Commits**:
- `12414e9`: implement RFC-memex-0036: _apply_delta 改为 JS 顺序 splice 语义
- `ecf5b77`: feat(backfill): 加 --only-page 参数支持单页回填

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无；§A-C 全部按 RFC 落地。附加 backfill `--only-page` 为 ADM2 测试需要新增（用户认可）。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
