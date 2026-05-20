# RFC-tongjian-0003 处理日志

**RFC 标题**: 管家空闲轮次跳过 — 无产出轮次不递增计数器
**Source wiki**: tongjian
**创建日期**: 2026-05-20

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 数据证实：R32716-R32719 连续空转，round_counter=32719，queue.md 有 12596 条待办，idle 比例问题确凿 |
| R 根因准确性 | 2/2 | 三条根因均准确：① claim_round.py 无条件递增 ② cron 与 butler skill 解耦 ③ round%N 在跳过空闲轮后失效 |
| S 方案正确性 | 1/2 | 方向正确但有实现缺口：check_work.py 需要 "当前有效轮次" 判断周期任务，RFC 未定义其来源；需在 periodic_tracker.json 增加 productive_round_counter |
| I 影响范围   | 1/2 | 主要影响 tongjian wiki；memex 侧更新 SKILL_W0_Butler管家总则.md；其他 wiki 需各自提 RFC |
| X 变更风险   | 1/2 | 中等风险：修改调度 cron 命令如 check_work.py 有 bug 可能使 butler 停摆；初始化 periodic_tracker.json 需准确 |
| **总分**     | **7/10** | |

**决策**: accept-modified
**理由**: 问题清晰、根因准确、方案可行，但需补全 productive_round_counter 的追踪方式；P5 历史清理超出范围跳过。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/99
