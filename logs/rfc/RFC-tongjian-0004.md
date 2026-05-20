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
