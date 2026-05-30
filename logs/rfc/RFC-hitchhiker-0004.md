# RFC-hitchhiker-0004: publish.sh 恢复模板复制模式

- **Issue**: https://github.com/baojie/memex/issues/212
- **Source wiki**: hitchhiker
- **Created**: 2026-05-30

---

## ADM1 评审（2026-05-30）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | hitchhiker publish.sh 确为残缺版本，问题真实可复现 |
| R 根因准确性 | 2/2 | 时间线分析精准：ggs 在 RFC 前 cp 完整 template，hitchhiker 在 RFC 后得残缺 wrapper |
| S 方案正确性 | 1/2 | 恢复 publish.sh.template 方向正确；BIRTH.spec.md 已通过 fb2644a 修复内联模板 |
| I 影响范围 | 1/2 | 影响 RFC-investor-0028 之后启动的 wiki |
| X 变更风险 | 2/2 | 恢复 template，低风险 |
| **总分** | **8/10** | |

**决策**: accept
**理由**: 问题真实，BIRTH.spec.md 已通过 fb2644a 修复内联模板。ADM2 范围：恢复 publish.sh.template。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/212

## ADM2 实施（2026-05-30）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | publish.sh.template 移除 DEPRECATED | ✅ | 还原为活跃模板 |
| 2 | 追加 FTS 全文索引构建步骤 | ✅ | 新增 #3 FTS 步骤，顺延后续编号 |
| └ | BIRTH.spec.md 使用 cp template | ⚠️ | 按 ADM1 调整保持内联模板（fb2644a 已验证可用） |

**Commits**:
- `f930f35`: implement RFC-hitchhiker-0004: publish.sh.template 恢复并更新

## ADM3 Review（2026-05-30）

**结论**: faithful
**差异说明**: BIRTH.spec.md 保持内联模板（fb2644a 已修复），不改为 cp 模式
**Issue 关闭**: 是
**RFC Status 更新**: implemented
