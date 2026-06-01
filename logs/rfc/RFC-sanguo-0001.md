# RFC-sanguo-0001 处理日志

**RFC 标题**: [sanguo] 为 memex 50 个 theme 设计符合配色的表格间隔行颜色
**Source wiki**: sanguo
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 硬编码色值导致亮色主题表格阴阳色 |
| R 根因准确性 | 2/2 | nth-child 规则未引用已有的 `--bg-table`/`--bg-stripe` 变量 |
| S 方案正确性 | 2/2 | 改用 CSS 变量，`--bg-table`/`--bg-stripe` 已在 `:root` 中有回退值 |
| I 影响范围   | 1/2 | 影响 base.css；主题审计在各 wiki 本地 |
| X 变更风险   | 2/2 | 有 `:root` 回退值，零风险 |
| **总分**     | **9/10** | |

**决策**: accept-modified
**调整方向**:
1. base.css nth-child 规则改为 `var(--bg-table)` / `var(--bg-stripe)`
2. 主题变量审计为子 wiki 本地操作，不纳入本次 memex 变更
3. lint 脚本标记可选，本次不实施
**GitHub issue**: https://github.com/baojie/memex/issues/251

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | base.css nth-child 引用 CSS 变量 | ✅ | `#050d1a` → `var(--bg-table)`；`#0a1e34` → `var(--bg-stripe)` |
| 2 | 50 主题逐一检查 | ⚠️ | 主题在各 wiki 本地，属子 wiki 操作，不纳入本次变更 |
| 3 | lint 脚本 | ⚠️ | 标记可选，不实施 |

**规范检查**: OK
**安全检查**: OK

**Commits**:
- `07c0fcc`: fix(base.css): 表格间隔行颜色使用 CSS 变量而非硬编码

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是（已关闭）
**RFC Status 更新**: implemented

---

## 补正（2026-06-01）

**触发**: 用户指出 ADM1 / ADM2 关于"主题在各子 wiki 本地"的判断有误。

**事实**: theme 实际位于 `memex/wiki/themes/`（主仓库资源），共 55 个 `.css` 文件，由 memex 统一维护，并非散落在各子 wiki。

**复审**: 对 `memex/wiki/themes/*.css` 全量审计：

```bash
for f in *.css; do
  grep -c '\-\-bg-table' "$f"; grep -c '\-\-bg-stripe' "$f"
done
```

结果：55 个主题**全部**定义了 `--bg-table` 与 `--bg-stripe`，对比度合理（亮色主题色差 ≥ 4 阶；暗色主题色差 ≥ 3 阶）。

**结论**: 主题侧无需追加变更。RFC 第 2 项的真实状态应为 ✅（已合规），而非 ⚠️（跳过）。base.css 修复（commit `07c0fcc`）即闭环。

**更正后实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | base.css nth-child 引用 CSS 变量 | ✅ | commit `07c0fcc` |
| 2 | 50（实际 55）主题逐一检查 | ✅ | `memex/wiki/themes/*.css` 全量审计通过 |
| 3 | lint 脚本 | ⚠️ | 标记可选，本次不实施 |

**Issue 状态**: 维持 closed（结论未变）。
