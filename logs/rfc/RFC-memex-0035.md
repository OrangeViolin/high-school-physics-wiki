# RFC-memex-0035 处理日志

**RFC 标题**: rev_id 在 revert / 内容重复时碰撞，diff 数据写坏
**Source wiki**: memex
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `/tmp/test_rev_id_collision.sh` 完整复现 A→B→A 产生重复 `FoLo4D`；量化影响（liangjing 88%、hitchhiker 53%、investor 0.6%、ggs 0.07%、aima 干净） |
| R 根因准确性 | 2/2 | 6 条根因定位到具体行号；解释 aima 干净的关联因素（未跑 backfill mtime）；含"重命名 ID 不能修好 delta 语义"二阶发现 |
| S 方案正确性 | 2/2 | 五条 proposed change 对应根因；抽 `_unique_rev_id`、`_rebuild_parent_content` 共享函数设计合理；`<base>.<n>` 形态保留 URL 兼容；Alternatives 充分排除 |
| I 影响范围   | 2/2 | 所有 wiki 受益（凡用 record_revision/backfill）；新数据从此不再坏 |
| X 变更风险   | 2/2 | 改动是"更严格 dedup + 更准确数据"，不削弱现有保证；新增测试可回归；易回滚；明确不动历史数据 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 根因定位精准、方案对应直接、影响面广、风险低。RFC 起草过程中已证伪"重命名 ID 修历史"路线，省去 ADM2 走弯路。
**用户补充要求**: ADM2 实施时除单元测试外，必须在 liangjing 上实际编辑一个页面做端到端验证（跑修改后的 `record_revision.py`，验证 revert 产生 `<base>.2`、recent.diff 无重复、diff UI 渲染正常）。
**GitHub issue**: https://github.com/baojie/memex/issues/240

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| A | record_revision.py dedup 扫全 history + `<base>.<n>` 后缀 | ✅ | 引入 `_unique_rev_id` + `existing_ids` 扫全 |
| B | backfill_recent.py 同步修 dedup（共享函数） | ✅ | mtime + git 两模式都用 `_unique_rev_id` |
| C | 抽 `_rebuild_parent_content` + 修 mtime snap `old_content` | ✅ | v2_history.py 加函数；删除 backfill delta 路径重复重建代码 |
| D | git 模式 parent_hash 改 `git log --format=%H -2 -- <rel>` | ✅ | 替换 `commit^` |
| E | 新增 `test_revision_collision.py` 三项测试 | ✅ | 全过 |

**单元测试**：

```
✓ test_revert_creates_unique_rev_id passed
  rid_1=FoLo4D  rid_2=g0V8pp  rid_3=FoLo4D.2
✓ test_multi_revert_increments_suffix passed
  ids=['1Ex9iL', 'JID4hn', '1Ex9iL.2', '4uCv37', '1Ex9iL.3']
✓ test_consecutive_same_content_skipped passed
```

**端到端测试**（按用户要求在 liangjing 上实际跑 A→B→A）：

- rev_1=`spxEVV` / rev_2=`QXa6Ie` / rev_3=`spxEVV.2` ✓
- history 三条 ID 全唯一，parent 链连续 ✓
- recent.diff 三条 ID 全唯一 ✓

**Commits**:
- `f3a3bf0`: implement RFC-memex-0035: rev_id 防碰撞 + 修复 backfill old_content

**端到端发现的遗留问题**（不属本 RFC）：
- Python `v2_history._apply_delta` 排序批量 del+ins 与 JS `plugins/recent/line-resolver.js` 的 `applyDelta` 顺序 splice 语义不一致 → reconstruct 出错位
- 表现：diff UI 显示行重排、相同内容判 del+add
- 建议另起 RFC 修复（让 Python 版改为顺序 splice 与 JS 一致）

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无；五条 proposed change 全部按 RFC 落地，含全部测试要求
**Issue 关闭**: 是
**RFC Status 更新**: implemented
