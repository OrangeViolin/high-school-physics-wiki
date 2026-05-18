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

**落地位置说明（wiki agent 如何知道）**：
- aima CLAUDE.md 第 3 行：`首先阅读宪法：$MEMEX_ROOT/CONSTITUTION.md`
- 所有 wiki 实例 agent 启动时必读 CONSTITUTION.md，§2.2 即在其中
- butler 通过 SKILL.md 读取 W0-W10 规范，W6 等也引用 CONSTITUTION
- CHK5 G8 在 gene 质检时提供机械检测

**落地位置决策**:
- **主**：`CONSTITUTION.md §2.2`（新节） — wiki agent 通过 CLAUDE.md 必读
- **副**：`semantic-block/README.md` — 插件技术文档
- **检测**：`CHK5` 新增 G8 — lint 防复发
- **质检**：`BIOS.spec.md` — 存量扫描命令

---

## ADM2 实施（2026-05-19）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 语法规范文档化 | ✅ | CONSTITUTION.md §2.2 新节 + semantic-block README |
| 2 | 生成侧约束 | ✅ | CHK5 G8 lint 检测 :::type 无空格 |
| 3 | BIOS 检查项 | ✅ | BIOS.spec.md 4-D 加入 grep 扫描命令 |
| 4 | 其他 wiki 存量扫描 | ✅ | ai-history/tongjian 0 处；three-body 6 处已修复 |

**Commits**: memex `c875e66`，three-body `57ed8c3`，aima RFC `7c61152`

---

## ADM3 Review（2026-05-19）

**结论**: faithful

| # | RFC 要求 | 实施状态 |
|---|---------|--------|
| 1 | 规范文档化（CONSTITUTION §2.2 + README） | ✅ |
| 2 | CHK5 G8 生成侧约束 | ✅ |
| 3 | BIOS.spec.md 4-D 扫描命令 | ✅ |
| 4 | 其他 wiki 存量修复 | ✅ |

**Issue 关闭**: 是（faithful）
**RFC Status 更新**: implemented

---
