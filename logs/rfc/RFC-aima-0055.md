# RFC-aima-0055 日志

**RFC ID**: RFC-aima-0055
**标题**: 标准化 restrict_to_project.py 安全钩子方案
**来源 Wiki**: aima
**创建日期**: 2026-05-18
**GitHub Issue**: https://github.com/baojie/memex/issues/73

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 跨项目污染风险真实；各 wiki 维护副本导致策略不统一是已知问题 |
| R 根因准确性 | 2/2 | 无集中维护的钩子脚本是根因，centralization 方向正确 |
| S 方案正确性 | 1/2 | 总体方案正确；但 `PROJECT_ROOT` 用 `os.path.realpath(__file__)` 计算，symlink 后 realpath 解析到 memex 路径，PROJECT_ROOT 将错误指向 memex 而非子 wiki |
| I 影响范围   | 2/2 | 各 wiki opt-in，不影响未采用的 wiki；改进集中受益 |
| X 变更风险   | 1/2 | PROJECT_ROOT 计算 bug 在 symlink 场景下会静默失效，高风险 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**调整方向**: ADM2 实施时将 `PROJECT_ROOT` 改为 `os.path.realpath(os.getcwd())`（hooks 执行时 cwd 为项目根目录，symlink 不影响 cwd）。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/73

---

## ADM2 实施（2026-05-18）

实施清单：

| 项 | 内容 | 状态 |
|----|------|------|
| A 新建标准化脚本 | `wiki/hooks/restrict_to_project.py`（含安装说明注释） | ✓ |
| ADM1 修复 | `PROJECT_ROOT = os.path.realpath(os.getcwd())`（替代原 `__file__` 方案） | ✓ |
| C 环境变量白名单 | `RESTRICT_HOOK_ALLOWED` 支持冒号分隔扩展 | ✓ |
| B/Migration aima symlink | `aima/.claude/hooks/restrict_to_project.py` → memex 标准版 | ✓ |

语法验证：`py_compile` 通过。

---

## ADM3 Review（2026-05-18）

**Commit**: 3976ce6

| 项 | RFC 要求 | 实际落地 | 结论 |
|----|----------|----------|------|
| A 标准化脚本 | `wiki/hooks/restrict_to_project.py` | 已创建，含安装说明注释 | ✓ |
| ADM1 修复 | `os.getcwd()` 替代 `__file__` | 第 37 行已修正 | ✓ |
| C 环境变量白名单 | `RESTRICT_HOOK_ALLOWED` | 已实现 | ✓ |
| B/Migration aima symlink | aima 副本替换为 symlink | 已完成 | ✓ |
| D Bash 静态检测 | 7 种写操作模式 | 完整保留 | ✓ |

**结论**: faithful
**RFC 状态**: implemented
