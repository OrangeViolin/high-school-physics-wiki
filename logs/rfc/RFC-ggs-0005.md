# RFC-ggs-0005: 建立章节完整性基因（CHK12）集成至 BIRTH.spec.md Phase 4-D

- **RFC ID**: RFC-ggs-0005
- **来源 wiki**: ggs
- **创建日期**: 2026-05-23
- **GitHub issue**: https://github.com/baojie/memex/issues/131

---

## ADM1 评审（2026-05-23）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 4 类问题均有具体案例（type=unknown、frontmatter 破坏等） |
| R 根因准确性 | 2/2 | BIRTH.spec.md Phase 4-D 仅有一行弱验证，无系统化检查 |
| S 方案正确性 | 1/2 | 方案正确，但 RFC 命名 CHK7 与现有 CHK7-new-page-system-check.md 冲突 |
| I 影响范围   | 2/2 | 脚本和基因供所有含 chapter 内容的 wiki 复用 |
| X 变更风险   | 2/2 | 新增脚本和基因，BIRTH.spec.md 加强验证，无破坏性变更 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题真实，方案完整，ggs 侧已验证通过。ADM2 编号纠正为 CHK12，脚本参数化支持不同 wiki。
**规范预检**: 需注意：RFC 中 CHK7 编号已被占用，ADM2 实施时改为 CHK12
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/131

---

## ADM2 实施（2026-05-23）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | wiki/scripts/chapter_integrity.py | ✅ | 参数化，从 local/chapter_list.py 加载章节列表 |
| 2 | 共享基因（CHK7→CHK12） | ✅ | skills/gene/CHK12-chapter-integrity-check.md |
| 3 | BIRTH.spec.md Phase 4-D 更新 | ✅ | 弱验证替换为 CHK12 调用（含 --fix） |
| 4 | ggs local/chapter_list.py | ✅ | ggs 专属章节列表迁入 local/ |

**Commits**:
- `7af72d2`: implement RFC-ggs-0005（memex）
- `c34aeb6`: rfc(ggs-0005): 创建 local/chapter_list.py（ggs）

---

## ADM3 Review（2026-05-23）

**结论**: faithful
**差异说明**: RFC 命名 CHK7 与现有基因冲突，ADM2 修正为 CHK12（规范预检指出的问题）
**Issue 关闭**: 是
**RFC Status 更新**: implemented
