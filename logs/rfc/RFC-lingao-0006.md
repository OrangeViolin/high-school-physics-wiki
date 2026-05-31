# RFC-lingao-0006: SCN27 模板示例须预置 quality 字段

- **Issue**: https://github.com/baojie/memex/issues/209
- **Source wiki**: lingao
- **Created**: 2026-05-28

---

## ADM1 评审（2026-05-30）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | Phase 9 Pilot 中 4/5 类型新建页面均缺失 quality 字段，明确可复现，影响多类型 |
| R 根因准确性 | 2/2 | SCN27 frontmatter 模板未包含 quality 字段导致 NEW1 不自动生成；organization 因手工添加而豁免，反证充分 |
| S 方案正确性 | 2/2 | 在模板 description 后添加 quality 字段直接解决根因，无副作用，符合项目规范 |
| I 影响范围 | 2/2 | 影响所有使用 SCN27 建页的 wiki，覆盖全新建流程 |
| X 变更风险 | 2/2 | 添加模板字段，低风险易回滚 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题明确、根因精准、方案简洁有效且低风险，全维度满分。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/209

## ADM2 实施（2026-05-30）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | SCN27 基因 frontmatter 示例中 quality 置于 description 之后 | ✅ | SCN27-type-pilot-build.md quality 移至 description 之后 |
| 2 | lingao/local/template/ 各类型模板预置 quality | ⚠️ | 此前已修复，所有模板已含 quality: "standard" |

**Commits**:
- `3786040`: implement RFC-lingao-0006: SCN27 基因 frontmatter 示例预置 quality 字段

## ADM3 Review（2026-05-30）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
