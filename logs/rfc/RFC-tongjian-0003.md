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

---

## ADM2 实施（2026-05-20）

**ADM1 调整方向**（accept-modified）：

- 放弃 `periodic_tracker.json` + `productive_round_counter` 方案（实现过于复杂）
- 改用更简洁的 session stop 机制：空闲时写 `stop-<id>.flag`，cron 检测 flag 后跳过领锁
- `round % N` 周期任务逻辑保持不变（因为空闲时不领锁，计数器不递增）

**实施清单**：

| 项目 | 状态 |
|------|------|
| 新建 `wiki/scripts/butler/check_work.py` | ✅ |
| 新建 `wiki/scripts/butler/stop_session.py` | ✅ |
| 修改 `.claude/skills/butler/SKILL.md`（Step 0 + Step 8 idle 处理） | ✅ |
| 修改 `.claude/settings.json`（allow check_work.py + stop_session.py） | ✅ |
| 更新 `memex/skills/SKILL_W0_Butler管家总则.md`（Step 0 + §六注释） | ✅ |
| 更新 `tongjian/ref/rfc/rfc-tongjian-0003-*.md` Status → implemented | ✅ |

**未实施**（ADM1 accept-modified 明确跳过）：

- `periodic_tracker.json` 创建
- `record_action.py` 更新 tracker
- P5 历史 idle 记录清理

**Commits**:
- `baojie/memex@458a6fd`: Butler 总则 Step 0 + ADM1 日志
- `tongjian@c3ad7a57d8`: check_work.py + stop_session.py + SKILL.md + settings.json

---

## ADM3 Review（2026-05-20）

**实施忠实度**: faithful（针对 accept-modified 调整后范围）

**逐项核查**：

| RFC 要求（accept-modified 调整后） | 实施 | 符合 |
|-----------------------------------|------|------|
| check_work.py：检测 stop flag，exit 0/1 | ✅ 已实现，逻辑与设计一致 | ✓ |
| stop_session.py：idle 后写 stop-<id>.flag | ✅ 已实现，含 instance/session/reason/ts | ✓ |
| SKILL.md Step 0：cron 前检测 stop flag | ✅ Step 0 新增 check_work.py 前导检测 | ✓ |
| SKILL.md idle 路径：调用 stop_session.py | ✅ Step 4 所有空 → stop_session | ✓ |
| settings.json allow 两个新脚本 | ✅ 已追加 | ✓ |
| SKILL_W0 更新 Step 0 + §六注释 | ✅ 已更新 | ✓ |
| periodic_tracker.json（RFC 原始方案） | 跳过（accept-modified 明确放弃） | N/A |

**结论**: faithful（按 accept-modified 调整后范围全部落地）
