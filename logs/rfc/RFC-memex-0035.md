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
