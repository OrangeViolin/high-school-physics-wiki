# RFC-liangjing-0007 处理日志

**RFC 标题**: 项目初始化时应将默认分支设为 master 而非 main
**Source wiki**: liangjing
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 不同环境默认分支 main/master 不一致 |
| R 根因准确性 | 2/2 | git init 未指定 --initial-branch |
| S 方案正确性 | 2/2 | 加 --initial-branch=master 简洁无副作用 |
| I 影响范围   | 2/2 | 影响所有通过 /egg 初始化的新项目 |
| X 变更风险   | 2/2 | 极低风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确，方案简洁，统一分支名约定
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/221

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | EGG.spec.md Step 0-A: git init → git init --initial-branch=master | ✅ | 显式指定分支名 |
| 2 | egg SKILL.md 同步更新 | ✅ | 统一命令行指引 |

**Commits**:
- `f43ecd5`: implement RFC-liangjing-0007

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
