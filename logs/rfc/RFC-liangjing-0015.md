# RFC-liangjing-0015 处理日志

**RFC 标题**: settings.json 必须用相对路径/环境变量
**Source wiki**: liangjing
**创建日期**: 2026-05-31

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 跨机硬编码路径致所有工具崩溃 |
| R 根因准确性 | 2/2 | init_security.py f-string 固化绝对路径 |
| S 方案正确性 | 2/2 | $MEMEX_ROOT + $CLAUDE_PROJECT_DIR |
| I 影响范围   | 2/2 | 影响所有 wiki |
| X 变更风险   | 2/2 | 低风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题严重，方案彻底
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/227

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | allow 列表 f-string → \$MEMEX_ROOT | ✅ | 跨机可移植 |
| 2 | hook command → \$CLAUDE_PROJECT_DIR | ✅ | 跨 cwd 稳定 |
| 3 | 可移植性自检 _has_absolute_path_issue | ✅ | 扫描 /Users/ 等路径 |
| 4 | BIRTH.spec.md 注释同步更新 | ✅ | |

**Commits**:
- `9da65c9`: implement RFC-liangjing-0015

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
