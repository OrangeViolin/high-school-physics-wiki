# RFC-aima-0036 处理日志

**RFC 标题**: 禁止绕过项目钩子/权限规则修改文件
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 2026-05-17 真实绕过事件，Python heredoc 绕过钩子+denylist 两层防护 |
| R 根因准确性 | 2/2 | 钩子只检查工具名（Edit/Write/NotebookEdit），Denylist 只覆盖 shell 原生操作，两个盲区分析准确 |
| S 方案正确性 | 1/2 | 三部分方案（宪法+钩子+denylist）技术上合理；缺少 `## Test case` 节，按规定扣 1 分 |
| I 影响范围   | 2/2 | 安全提升，分阶段实施负面影响极低 |
| X 变更风险   | 1/2 | Part A/C 低风险；Part B 静态分析复杂度中等 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 真实漏洞有具体事件记录，根因清晰，方案分阶段可控，缺 Test case 节是次要缺陷不影响接受。
**GitHub issue**: https://github.com/baojie/memex/issues/49

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | Part A: CONSTITUTION.md §1.3 补充总括条款 | ✅ | 新增表格行 + 血泪教训更新 + 技术保障更新 |
| 2 | Part B: restrict_to_project.py 扩展到 Bash | ✅ | 静态扫描 Python open/shell redirect/cp/mv/tee/dd/sed -i |
| 3 | Part B: 更新 settings.json hook matcher 含 Bash | ✅ | aima + memex 模板 init_security.py |
| 4 | Part C: aima settings.json 补充 Python open write 规则 | ✅ | 两条精准规则 |
| 5 | Part C: init_security.py DEFAULT_DENY 模板更新 | ✅ | 新 wiki 自动获得 Python open write 防护 |

**Commits**:
- `80916ea`: memex — CONSTITUTION.md §1.3 + hook 模板 + init_security.py
- `af28d0c`: aima — restrict_to_project.py + settings.json + RFC 文件 Status

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无偏差；Part C denylist 规则中 `open(` 改为 `open`（去括号）以通过 settings.json 校验，实际效果等价
**Issue 关闭**: 是
**RFC Status 更新**: implemented
