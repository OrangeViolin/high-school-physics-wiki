# RFC-aima-0016 处理日志

**RFC 标题**: init_security.py 应生成 PreToolUse hook，限制 Edit/Write 只能操作项目目录内文件
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 真实安全事件（aima agent 直接 Edit 写入 CONSTITUTION.md） |
| R 根因准确性 | 2/2 | 根因精准：permissions deny vs PreToolUse hook 机制差异 |
| S 方案正确性 | 2/2 | 方案简洁完整：hook 脚本 + init_security.py 模板化 |
| I 影响范围   | 2/2 | 影响所有 wiki |
| X 变更风险   | 2/2 | 低风险，只拦截越界写入 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: Edit/Write 绕过 Bash deny 是真实安全漏洞，PreToolUse hook 是正确机制。
**规范预检**: OK
**安全预检**: OK（修复安全漏洞）
**GitHub issue**: https://github.com/baojie/memex/issues/17

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 创建 hook 脚本模板 | ✅ | wiki/scripts/hook_restrict_to_project.py |
| 2 | init_security.py 写入 hook + PreToolUse 注册 | ✅ | shutil.copy2, 幂等合并, --no-hook |

**Commits**:
- `c73820e`: implement RFC-aima-0016 (PreToolUse hook 拦截 Edit/Write 越界)

---

## ADM3 Review（2026-05-16）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
