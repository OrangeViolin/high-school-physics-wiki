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

---

## ADM2 实施（2026-05-24）

**实施清单**：

| 项 | 内容 | 状态 |
|----|------|------|
| 1 | 新增 `skills/gene/IMG11-image-caption-qa.md` | ✅ 完成 |
| 2 | 更新 `.claude/skills/comply/SKILL.md` 追加 IMG11 节 | ✅ 完成 |
| 3 | 创建日志 `logs/rfc/RFC-ggs-0006.md` | ✅ 完成 |

**修正**（accept-modified 调整）：
- RFC 草稿 frontmatter 用 `id:` → 改为 `name:`
- C2 代码中 `m.group(1)` 未定义 → 改为正确提取 `fig_id`
- C3 标记为可选，C5/C6 标注为全 wiki 级（不集成单文件 comply）

**commit**: `0071813ff6556043eb4adae146525187e606bc4e`

---

## ADM3 Review（2026-05-24）

**对照 RFC Proposed change 逐项核查**：

| RFC 要求 | 实施 | 结论 |
|----------|------|------|
| 建立 IMG11 基因（C1–C6 六类检查） | `skills/gene/IMG11-image-caption-qa.md` 含全部 6 项 | ✅ |
| 在 /comply 中集成（CHK6 之后）| comply SKILL.md 追加 IMG11 节，条件：wiki 页面且含 ::: image | ✅ |
| 修正代码 bug + frontmatter | `name:` 字段、C2 fix 均已落地 | ✅ |

**结论**: faithful
**issue**: #132 → 已关闭
