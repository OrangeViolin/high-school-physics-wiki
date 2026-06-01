# RFC-shanhaijing-0001 处理日志

**RFC 标题**: [shanhaijing] Hero 背景色应读取主题变量而非硬编码黑色
**Source wiki**: shanhaijing
**创建日期**: 2026-06-01

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | #000 硬编码使浅色主题 Hero 区域视觉突兀 |
| R 根因准确性 | 2/2 | home.css 未使用 CSS 变量接口，主题无法覆盖 |
| S 方案正确性 | 2/2 | var(--hero-bg, var(--bg-primary, #000)) 兼容回退 |
| I 影响范围   | 2/2 | 影响所有使用 memex home.css 的 wiki |
| X 变更风险   | 2/2 | 未定义变量时仍回退 #000，零风险 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题明确、方案简洁、向后兼容、零风险。规范/安全预检均 OK。
**GitHub issue**: https://github.com/baojie/memex/issues/245

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | home.css .home-hero background 使用 CSS 变量 | ✅ | `#000` → `var(--hero-bg, var(--bg-primary, #000))` |

**规范检查**: OK
**安全检查**: OK

**Commits**:
- `e966911`: fix(home.css): Hero 背景色使用 CSS 变量而非硬编码黑色

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是（已关闭）
**RFC Status 更新**: implemented（无独立 RFC 文件，仅记录日志）
