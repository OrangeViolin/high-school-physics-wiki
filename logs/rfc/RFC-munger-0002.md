# RFC-munger-0002 处理日志

**RFC 标题**: BIRTH 初始化时让用户选择 Python 环境（uv 虚拟环境 / 全局）
**Source wiki**: munger
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-04）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现。munger wiki 实际踩坑（ModuleNotFoundError，wiki-daemon.sh 调裸 python3 找不到 .venv），新依赖出问题需重新发现 |
| R 根因准确性 | 2/2 | 三层缺失分析精准：BIRTH 未显式处理解释器选择 → config 无字段 → CLAUDE.md 无启动钩子 |
| S 方案正确性 | 2/2 | 方案系统完整：BIRTH 交互节点 + config 字段 + CLAUDE.md 钩子 + 老 wiki 兼容，治标治本 |
| I 影响范围   | 1/2 | 直接影响所有新建 wiki 的 BIRTH 流程；现有 wiki 可自行添加字段受益 |
| X 变更风险   | 2/2 | 低风险。无 PYTHON_ENV 字段时默认 system 行为不变，新流程仅加交互节点 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题明确、根因精准、方案系统完整，且 RFC 已考虑老 wiki 兼容性。

**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/261

---

## ADM2 实施（2026-06-04）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIRTH 增加 Python 环境交互节点 | ✅ | BIRTH.spec.md 0-A 新增确认步骤，含选项表 + uv 安装指引 + config 写入 |
| 2 | local/config.md 字段: PYTHON_ENV/PYTHON_BIN/PIP_CMD | ✅ | BIRTH 交互确认后写入 local/config.md |
| 3 | CLAUDE.md 启动钩子约定 | ✅ | CLAUDE.spec.md 新增 Python 环境节 |

**Commits**:
- [3303c42](https://github.com/baojie/memex/commit/3303c42): implement RFC-munger-0002

---

## ADM3 Review（2026-06-04）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
