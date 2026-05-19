# RFC-aima-0071: Wiki 会话初始化必须加载 memex-shared 脚本路径并禁止直接 Edit

- **来源 wiki**: aima
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/91

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题真实：9 个页面在 2026-05-19 被直接 Edit 修改，全部未记录 wiki revision，四层断裂分析准确 |
| R 根因准确性 | 2/2 | 根因正确：CLAUDE.md 只声明"遵循 CONSTITUTION.md"，未将关键编辑规则复制到会话启动时可即时读取的位置 |
| S 方案正确性 | 1/2 | 方向正确，但 §0.6 命名冲突（§0.6 已为 CDN 分发条款）；CONSTITUTION.md §2 已有完整页面编辑规则，不需重复；ADM2 改为 §0.9 并聚焦 CLAUDE.md 增量与新建 session-init.md |
| I 影响范围   | 2/2 | 影响所有 wiki 实例，防止未来重蹈 2026-05-19 事故 |
| X 变更风险   | 2/2 | 文档变更为主，低风险 |
| **总分**     | **9/10** | |

**决策**: accept ✅
**理由**: 问题真实，CONSTITUTION.md §2 已有全局规则但各 wiki CLAUDE.md 未重申；ADM2 应新建 session-init.md 并在各 wiki CLAUDE.md 明确复述，§0.6 命名冲突修正为 §0.9。
**规范预检**: 需注意——§0.6 命名冲突，ADM2 改为 §0.9
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/91

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | CONSTITUTION.md 增加 §0.6 共享脚本约定 | ⚠️ 调整 | §0.6 命名冲突（已有"CDN 分发"条款）+ §2 已完整覆盖；跳过，避免重复 |
| 2 | 各 wiki CLAUDE.md 增加 wiki 页面编辑规则 | ✅ | `aima/CLAUDE.md` 安全规则区新增节，含脚本路径、禁止规则 |
| 3 | 新建 `$MEMEX_ROOT/wiki/session-init.md` | ✅ | 已创建，含环境检查、编辑协议、语义约定、绕过路径、补救方案 |

**Commits**:
- `05a2efb` (memex): implement RFC-aima-0071: wiki session-init.md + aima CLAUDE.md edit rule

---

## ADM3 Review（2026-05-20）

**结果**: faithful ✅

| 要求 | 检查 |
|------|------|
| CLAUDE.md 明确编辑规则 | ✅ aima CLAUDE.md 已补充 wiki 页面编辑规则节 |
| session-init.md 新建 | ✅ 内容完整，含 RFC 要求的所有要素 |
| CONSTITUTION.md 跳过 | ✅ 有据（§0.6 冲突 + §2 已覆盖），无遗漏 |

**issue #91**: 已关闭
