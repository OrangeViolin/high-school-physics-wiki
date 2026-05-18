# RFC-aima-0065 处理日志

**RFC 标题**: ::: 块语法强制空格：生成规范与存量修复
**Source wiki**: aima
**创建日期**: 2026-05-19

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 插件正则 `[ \t]+` 有据可查；15 个 person 页面静默失效，问题真实 |
| R 根因准确性 | 2/2 | 生成侧未加空格 + 文档未说明此要求；根因定位准确 |
| S 方案正确性 | 2/2 | 规范写 CONSTITUTION.md §2（wiki agent 必读路径）；CHK5 G8 防复发；存量修复已做 |
| I 影响范围   | 2/2 | 影响所有使用 semantic-block 的 wiki；修复后 query 块正常渲染 |
| X 变更风险   | 1/2 | CONSTITUTION 改动影响所有 wiki agent；其他 wiki 存量扫描受环境限制 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 规范写 CONSTITUTION.md §2 是 wiki agent 必读路径（CLAUDE.md `首先阅读宪法：$MEMEX_ROOT/CONSTITUTION.md`）；CHK5 G8 提供检测；存量已修复。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/83

**落地位置决策**:
- **主**：`CONSTITUTION.md §2.2`（新节） — wiki agent 通过 CLAUDE.md 必读
- **副**：`semantic-block/README.md` — 插件技术文档
- **检测**：`CHK5` 新增 G8 — lint 防复发
- **质检**：`BIOS.spec.md` — 存量扫描命令

---
