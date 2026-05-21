# RFC-investor-0024 处理日志

**RFC 标题**: BIRTH spec 漏洞——wgEnabledPlugins 模板为空，新建 wiki 所有插件默认不启用
**Source wiki**: investor
**创建日期**: 2026-05-22

---

## ADM1 评审（2026-05-22）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor wiki 完成 BIRTH 后 page-footer/sidebar/toc 等核心插件全部缺失，实际发生 |
| R 根因准确性 | 2/2 | 模板 wgEnabledPlugins 为空，BIRTH 2-A 节无启用策略指引，执行者按最小原则留空 |
| S 方案正确性 | 2/2 | 模板填入所有 localConfig:no 非地图插件 + BIRTH 2-A 补充策略说明，直接消除缺口 |
| I 影响范围   | 2/2 | 所有新建 wiki 均从此模板初始化，全局防护 |
| X 变更风险   | 2/2 | 只更新模板和 spec 文字，现有 wiki 不受影响 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 真实事故，高影响，修复成本极低。
**规范预检**: OK（core:true 插件写入 wgEnabledPlugins 为冗余但无害，保持可见性）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/122

---

## ADM2 实施（2026-05-22）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | LocalSettings.js 填入 localConfig:no 非地图插件（24个） | ✅ | 含分组注释 |
| 2 | optional 插件 category/chapter/hero 启用，地图保持注释 | ✅ | |
| 3 | BIRTH.spec.md 2-A 补充插件启用策略说明 | ✅ | 4 条分层规则 |

**Commits**:
- `f47de3b`: implement RFC-investor-0024: LocalSettings.js 模板补全插件启用列表

---

## ADM3 Review（2026-05-22）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
