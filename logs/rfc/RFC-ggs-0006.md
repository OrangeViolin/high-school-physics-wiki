# RFC-ggs-0006: 建立插图 caption 完整性基因（IMG11）并集成至 /comply

- **RFC ID**: RFC-ggs-0006
- **来源 wiki**: ggs
- **创建日期**: 2026-05-24
- **GitHub issue**: https://github.com/baojie/memex/issues/132

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 31 幅图中 21 幅缺 caption、2 处 :::: 语法错误，有具体案例 |
| R 根因准确性 | 2/2 | 无自动化检查 + 未查阅 epub imagenote，根因清晰 |
| S 方案正确性 | 1/2 | C1/C2 方向正确但代码有 bug；frontmatter 用 id: 应改为 name: |
| I 影响范围   | 1/2 | 仅对含 ::: image 块的 wiki 有意义，并非所有 wiki 受益 |
| X 变更风险   | 2/2 | 新增基因 + 扩展 comply 输出，低风险 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 问题真实，方案方向正确。ADM2 修正代码 bug 和 frontmatter 字段名，comply 集成追加到 wiki 页面节（CHK6 之后），C3 标记为可选。
**规范预检**: OK（IMG11 编号可用）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/132
