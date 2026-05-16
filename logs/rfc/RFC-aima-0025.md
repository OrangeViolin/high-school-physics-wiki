# RFC-aima-0025 处理日志

**RFC 标题**: math-array 插件扩展 — 识别裸 LaTeX 环境块并渲染
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | PDF→Markdown 转换可能遗漏 `$` 定界符，产生裸 LaTeX 环境块 |
| R 根因准确性 | 2/2 | math 插件仅识别 `$...$`/`$$...$$`，裸 `\begin{env}` 不被识别 |
| S 方案正确性 | 2/2 | 分阶段处理；范围检测防御性实现 |
| I 影响范围   | 2/2 | 所有包含裸 LaTeX 环境的 wiki 受益 |
| X 变更风险   | 2/2 | 防御性修复，幂等；无裸 env 时零改动 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 低风险防御性增强，与 math-array 现有职责高度一致。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/26

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| A | Phase 2：裸 `\begin{env}...\end{env}` 检测 | ✅ | `RE_BARE_ENV` 覆盖 matrix/pmatrix/bmatrix/vmatrix/Vmatrix/array/align/align*/alignat/alignat*/gather/gather*/cases/equation/equation* |
| B | Dollar 范围保护（不重复包裹已位于 $...$ 内的环境） | ✅ | `collectDollarRanges()` + `isInsideRanges()` 在 `wrapBareEnvs()` 中使用 |
| C | 插件 description 同步更新 | ✅ | `"Promote $...$ to $$...$$ for \\\\ / env blocks; auto-wrap bare \\begin{env}...\\end{env} in $$...$$"` |
| D | 版本号递增 | ✅ | 1.0.0 → 1.1.0 |

**说明**：
- 正则 `RE_BARE_ENV` 使用 `\1` backreference 匹配正确的 end 标签
- Phase 1（含 `\\` 的 `$...$` 提升为 `$$...$$`）保持不变
- Phase 2 在 Phase 1 之后执行，确保 Phase 1 提升后的 `$$...$$` 范围也被保护
- `console.log` 输出 Phase 2 包裹的每个裸环境块（含 env 名称）

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无。实现完全遵循 RFC Proposed change。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
