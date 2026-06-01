# RFC-memex-0042 处理日志

**RFC 标题**: [dskb→memex] BIRTH.spec Phase 1-A 指示子 wiki 写入 $MEMEX_ROOT（违反禁令）
**Source issue**: https://github.com/baojie/memex/issues/255（标题缺 RFC- 前缀，用户授权按 RFC 处理，编号顺延 0042）
**报告者 wiki**: dskb
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-02）

### 事实复核

- `BIRTH.spec.md:253`：「用户确认后，将 `端口 | Wiki名 | 理由` 追加到 `ref/spec/sys-ports.md` 的『已分配』表」——指令子 wiki 修改 `$MEMEX_ROOT/ref/spec/sys-ports.md`
- `CLAUDE.md` 项目级规则：「任何涉及 `~/memex/` 或 `$MEMEX_ROOT` 路径的文件操作，**必须先提 RFC**」（引用 CONSTITUTION §0.5）
- 同 spec 行 11 已要求："发现偏差应立即补做或提 RFC"，与 1-A 自相矛盾

### 五维评分

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 真实矛盾：spec 让子 wiki 做 spec/约束本身禁止的事 |
| R 根因准确性 | 2/2 | spec 历史遗留：sys-ports.md 集中维护，但忽视了"集中"=只能由 memex 写 |
| S 方案正确性 | 2/2 | 改为提 RFC 登记，与 §0.5 一致；与 spec 其它行的 RFC 路径一致 |
| I 影响范围   | 2/2 | 只改 BIRTH.spec.md 一行 + sys-ports.md 表头注释 |
| X 变更风险   | 2/2 | 文档级变更，无代码、无回归 |
| **总分**     | **10/10** | |

**决策**: accept
**GitHub issue**: https://github.com/baojie/memex/issues/255

---

## ADM2 实施（2026-06-02）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIRTH.spec.md Phase 1-A 改为提 RFC 登记 | ✅ | 251 行加「只读」、新增本地 `PORT=` 写入步、原直写步改为 `/rfc 登记端口` |
| 2 | sys-ports.md 表头注释「子 wiki 不可直接写」 | ✅ | 表尾注释升级，明确路径与依据 |

**规范检查**: OK（纯文档变更，无脚本）
**安全检查**: OK

**Commits**:
- `9c41662`: docs(spec): Phase 1-A 端口登记改为提 RFC，禁止子 wiki 直写 sys-ports.md（RFC-memex-0042）

---

## ADM3 Review（2026-06-02）

**结论**: faithful
**差异说明**: 无。两处变更与 RFC 提案完全对齐。
**RFC Status 更新**: implemented（无独立 RFC 文件，仅日志）
**Issue 关闭**: 是

