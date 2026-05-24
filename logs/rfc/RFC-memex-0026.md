# RFC-memex-0026 处理日志

**RFC 标题**: 导出按钮从 topnav 移至页面 h1 工具栏
**Source wiki**: memex
**创建日期**: 2026-05-24

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 按钮位置不一致（topnav vs h1）是明确的 UI 问题，固定文件名也是实际可用性缺陷 |
| R 根因准确性 | 2/2 | 精准定位：`addExportButton()` 注入 topnav，而 Source/History 通过 `h1.appendChild(mkTab(...))` 注入 h1 |
| S 方案正确性 | 1/2 | 方案简洁有效，但缺少 `## Test case` 节，按 workflow 要求扣 1 分 |
| I 影响范围   | 1/2 | 影响 2-3 个有导出插件的 wiki，不涉及核心框架或新建流程 |
| X 变更风险   | 2/2 | 低风险：仅 UI 位置调整和文件名变更，数据管道不变，易回滚 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 问题真实可复现，根因分析准确，方案直接有效且风险低。ADM2 实施时需补充 Test case 和真实实例测试。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/148

---

## ADM2 实施（2026-05-24）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 移动注入点：topnav → h1 | ✅ | 移除 spacer 查询，改为 articleEl.querySelector('h1') + h1.appendChild(wrap) |
| 2 | 页面 slug 命名导出文件 | ✅ | download(pid + ext)，a.download = filename |
| 3 | 导出数据逻辑正常 | ✅ | 格式函数不变；修复 fn() 返回值未传入 Blob 的 pre-existing bug |
| 4 | 注入方式 | ✅ | 方案 A 变体，自包含于 export 插件，不修改 renderer.js |

**Commits**:
- `de28edabb9d890f0697089b00e644403491e21bc`: implement RFC-memex-0026

---

## ADM3 Review（2026-05-24）

**结论**: faithful
**差异说明**: 无（faithful）。额外修复旧代码数据管道 bug。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
