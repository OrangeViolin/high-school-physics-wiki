# RFC-buffett-0008 处理日志

**RFC 标题**: pn-citation 插件正则不支持 VVV-NNN-PPP 三段式 PN
**Source wiki**: buffett
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三段式 PN 导致段落锚点和引文链接均不渲染 |
| R 根因准确性 | 2/2 | `_FIRST` 只匹配单段，`BH` 后第二段 `-002` 处失配 |
| S 方案正确性 | 2/2 | 提取 `_CH_ID` 层，与 RFC-buffett-0007 统一的正则策略 |
| I 影响范围 | 2/2 | 单文件一个常量 + 三处正则替换 |
| X 变更风险 | 2/2 | alternation 回溯保持向后兼容，零逻辑变更 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 与 RFC-buffett-0007 同类的零风险正则扩展，实现已就绪。

**GitHub issue**: https://github.com/baojie/memex/issues/181

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新增 `_CH_ID` 常量 | ✅ | `(?:[A-Z][A-Z0-9]{0,3}-\d{3,4}|[1-9]\d?|P0[1-9]|\d{3,4})` |
| 2 | `RE_PN_TAG` 切换 `_FIRST` → `_CH_ID` | ✅ | |
| 3 | `RE_CITATION_PLAIN` 切换 `_FIRST` → `_CH_ID` | ✅ | |
| 4 | `RE_CITATION_WIKILINK` 切换 `_FIRST` → `_CH_ID` | ✅ | |

**变更文件**：
- `wiki/public/plugins/pn-citation/index.js`：新增 `_CH_ID` + 三处正则替换

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
