# RFC-aima-0001 处理日志

**RFC 标题**: Remove `data/` from `.gitignore.example` template
**Source wiki**: aima
**创建日期**: 2026-05-15

---

## ADM1 评审（2026-05-15）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | `data/chapter_map.json` 无法提交，有明确 incident |
| R 根因准确性 | 2/2 | 根因是模板中的 blanket ignore 规则，定位准确 |
| S 方案正确性 | 2/2 | 删除两行，简洁有效，wikis 可按需自行添加细粒度规则 |
| I 影响范围   | 2/2 | 影响所有新建 wiki（均从此模板复制） |
| X 变更风险   | 2/2 | 低风险：只删两行，不影响现有 wiki 的 .gitignore |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确，方案最简，影响所有 wiki，风险极低。
**GitHub issue**: https://github.com/baojie/memex/issues/1

---

## ADM2 实施（2026-05-15）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 从 `.gitignore.example` 删除 `data/` 和注释行 | ✅ | 两行已删除 |

**Commits**:
- `c84a3d9`: fix: remove blanket `data/` ignore from .gitignore.example（RFC-aima-0001）

---

## ADM3 Review（2026-05-15）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
