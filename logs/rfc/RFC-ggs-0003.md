# RFC-ggs-0003: restrict_to_project.py 增加基因命名校验

- **RFC ID**: RFC-ggs-0003
- **来源 wiki**: ggs
- **创建日期**: 2026-05-23
- **GitHub issue**: https://github.com/baojie/memex/issues/129

---

## ADM1 评审（2026-05-23）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 有具体事故案例（PRE21-corpus-final-format-qa.md 违规创建） |
| R 根因准确性 | 2/2 | hook 只做路径边界检查，CONSTITUTION §3.1 命名规则无自动执行 |
| S 方案正确性 | 1/2 | 两条规则方向正确，但 RFC 伪代码逻辑有冲突，ADM2 重写实现 |
| I 影响范围   | 2/2 | 共享 hook 覆盖所有 wiki，惠及整个生态 |
| X 变更风险   | 2/2 | warn-level 非 block，不阻断任何操作，风险极低 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实有案可查，warn-only 设计风险可控。ADM2 实施时以两条清晰规则替换有逻辑冲突的伪代码。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/129

---

## ADM2 实施（2026-05-23）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 增加 validate_gene_naming() 函数 | ✅ | `_validate_gene_naming()` 实现两条规则 |
| 2 | local/gene/ 下文件必须用 LOCAL- 前缀 | ✅ | 规则 1 实现 |
| 3 | LOCAL- 前缀文件必须在 local/gene/ | ✅ | 规则 2 实现 |
| 4 | warn-level 不 block | ✅ | stderr 输出，exit 0 |
| 5 | 提示引用 CONSTITUTION §3.1 | ✅ | 警告消息含 §3.1 引用 |

**Commits**:
- `eddb102`: implement RFC-ggs-0003: hook 增加基因命名校验（warn-level）

---

## ADM3 Review（2026-05-23）

**结论**: faithful
**差异说明**: RFC 伪代码有逻辑冲突，ADM2 以更清晰的两条规则重写，语义完全一致
**Issue 关闭**: 是
**RFC Status 更新**: implemented
