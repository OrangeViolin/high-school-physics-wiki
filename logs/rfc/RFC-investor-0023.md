# RFC-investor-0023 处理日志

**RFC 标题**: 事故报告 — index.html 实例化时写入错误路径导致本地 dev 静默回退 CDN
**Source wiki**: investor
**创建日期**: 2026-05-22

---

## ADM1 评审（2026-05-22）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor wiki 实际发生，本地 dev 静默回退 CDN，所有本地配置失效，排查路径极长 |
| R 根因准确性 | 2/2 | memex.min.* 名称像生产产物，模板无禁止说明，AI/手动编辑均易写错 |
| S 方案正确性 | 2/2 | 模板加警告注释 + BIRTH Phase 1 加 bash 验收，在错误写入前阻断 |
| I 影响范围   | 2/2 | 所有新建 wiki 均从此模板实例化，全局防护 |
| X 变更风险   | 2/2 | 仅加注释和 checklist，零运行时风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 真实事故，高影响，修复成本为零，属必要防护。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/121

---

## ADM2 实施（2026-05-22）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | index.html.template CSS 行加警告注释 | ✅ | 禁止 memex.min.css，说明后果 |
| 2 | index.html.template JS 行加警告注释 | ✅ | 禁止 memex.min.js |
| 3 | BIRTH.spec.md Phase 1-B 末尾加 bash 验收 | ✅ | grep 检查两行路径 |
| 4 | 现有 wiki 实例排查建议 | ⚠️ 跳过 | 建议性操作，非规范文件修改 |

**Commits**:
- `b7359d2`: implement RFC-investor-0023: index.html 路径防误写保护

---

## ADM3 Review（2026-05-22）

**结论**: faithful（第 4 项为建议性操作，非规范要求，合理跳过）
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
