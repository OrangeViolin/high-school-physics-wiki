# RFC-tongjian-0004 处理日志

**RFC 标题**: Butler Session ID 按启动时间戳生成 — 支持同名多实例并发
**Source wiki**: tongjian
**创建日期**: 2026-05-20

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三种失效模式（ID 覆盖、误停止、误继续）逻辑清晰，场景真实；RFC-0003 已知缺陷 |
| R 根因准确性 | 2/2 | `get_or_create_session()` 以实例名为键，session ID 粒度应为启动事件而非实例名，定位精准 |
| S 方案正确性 | 2/2 | `--session-id` 可选参数 + 向后兼容回退；`date +%s` 时间戳满足唯一性需求；P4 旧文件无需迁移合理 |
| I 影响范围   | 1/2 | 直接影响 tongjian + memex SKILL_W0；其他 wiki 需各自提 RFC |
| X 变更风险   | 2/2 | 低风险：`--session-id` 缺省回退旧行为，现有调度命令不受影响 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案简洁且向后兼容，影响范围合理，直接实施。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/100

---

## ADM2 实施（2026-05-20）

**实施清单**：

| 项目 | 状态 |
|------|------|
| `check_work.py` 增加 `--session-id` 可选参数（有则直接用，无则旧行为） | ✅ |
| `stop_session.py` 增加 `--session-id` 可选参数（同上） | ✅ |
| `SKILL.md` 补充 Step 3.5（export BUTLER_SESSION_ID）；cron 命令追加 `--session-id` | ✅ |
| `SKILL_W0_Butler管家总则.md` Step 0 拆分 + 多实例说明 | ✅ |
| `session-id-<instance>.txt` 旧文件保留（回退路径仍在 else 分支） | ✅ |

**Commits**:
- `memex@ec06ce4`: Butler 总则 Step 0 多实例支持 + ADM1 日志
- `tongjian@9b76006edd`: check_work.py + stop_session.py + SKILL.md + RFC 状态更新

---

## ADM3 Review（2026-05-20）

**实施忠实度**: faithful

**逐项核查**：

| RFC 要求 | 实施 | 符合 |
|---------|------|------|
| `check_work.py` 增加 `--session-id` 可选参数，有则直接用，无则旧行为 | ✅ args.session_id 分支 | ✓ |
| `stop_session.py` 增加 `--session-id` 可选参数，同上 | ✅ args.session_id 分支 | ✓ |
| SKILL.md Step 3.5（export BUTLER_SESSION_ID）+ cron 命令更新 | ✅ | ✓ |
| SKILL_W0 Step 0 注释补充多实例说明 | ✅ Step 0/0.5 拆分 | ✓ |
| `session-id-<instance>.txt` 保留降级为 else 分支 | ✅ | ✓ |

**结论**: faithful
