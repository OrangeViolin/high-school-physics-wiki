# RFC-investor-0025 处理日志

**RFC 标题**: page-footer 插件将 entity-tags 注入 `<footer>` 导致类型/标签显示极小且居中
**Source wiki**: investor
**创建日期**: 2026-05-22

---

## ADM1 评审（2026-05-22）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | CSS 继承导致字号 ≈0.71em + 居中，实际可见问题 |
| R 根因准确性 | 2/2 | 注入到 `footer` 而非 `#article`，定位精准 |
| S 方案正确性 | 2/2 | 改为 `getElementById('article')` + `insertAdjacentHTML('beforeend')` |
| I 影响范围   | 2/2 | 影响所有 wiki entity-tags 显示，属跨实例核心问题 |
| X 变更风险   | 1/2 | 改动注入位置，需验证各 wiki 渲染正常 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 明确 CSS 继承 bug，方案干净，investor workaround 证明思路正确。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/124

---

## ADM2 实施（2026-05-22）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 注入目标改为 `document.getElementById('article')` | ✅ | `const article = document.getElementById('article')` |
| 2 | 守卫 `if (!article) return;` | ✅ | 已添加 |
| 3 | 清除逻辑改为在 article 中查找旧标签 | ✅ | `article.querySelector('.entity-tags')` |
| 4 | 简化注入：`article.insertAdjacentHTML('beforeend', html)` | ✅ | 移除 footer-license 定位逻辑 |
| 5 | 更新文件头 JSDoc 注释 | ✅ | 同步描述注入位置为 #article |

**Commits**:
- `57d6ec9`: fix(page-footer): entity-tags 注入目标从 `<footer>` 改为 `#article`（RFC-investor-0025）

---

## ADM3 Review（2026-05-22）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是（#124）
**RFC Status 更新**: implemented
