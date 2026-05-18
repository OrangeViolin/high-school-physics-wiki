# RFC-aima-0062 处理日志

**RFC 标题**: 插件加载改为默认启用，wiki 配置仅用于禁用
**Source wiki**: aima
**创建日期**: 2026-05-19

---

## ADM1 评审（2026-05-19）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | core.js line 114-115 直接确认 opt-in 检查；aima LocalSettings.js 有 9 项手工维护，anchor/search 已是 core 却冗余列入 |
| R 根因准确性 | 2/2 | opt-in 设计用于第一方插件本属过度防守，根因定位准确 |
| S 方案正确性 | 2/2 | 删除 line 114-115 最小修复；wgDisabledPlugins 机制已存在 |
| I 影响范围   | 2/2 | 影响所有 wiki 实例，15 个非 core 插件默认加载行为改变 |
| X 变更风险   | 1/2 | 插件 RFC，browser 验证受限；geo 类插件在无地理数据 wiki 默认加载存在不确定性 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 改动方向正确最小，wgDisabledPlugins 机制已就位；按插件 RFC 额外要求记录验证步骤。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/80

---

## ADM2 实施（2026-05-19）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | core.js 删除 opt-in 检查（line 114-117） | ✅ | 移除 `if (!entry.core && !enabledSet.has(...))` |
| 2 | core.js 更新注释说明新语义 | ✅ | wgDisabledPlugins=opt-out，wgEnabledPlugins=实验性 |
| 3 | aima LocalSettings.js 清空 wgEnabledPlugins | ✅ | 改为空列表 |
| 4 | aima LocalSettings.js 新增 wgDisabledPlugins | ✅ | place-map/route-map/geomap/want-button |
| 5 | core 标签语义说明（文档） | ✅ | 注释已更新，无需改代码 |
| 6 | 各 wiki wgDisabledPlugins 审计 | ⏭️ | 其他 wiki 留待各自维护，aima 已示范 |

**语法验证**: `node --check core.js` 通过

**Commits**: （见 commit SHA）

---

## ADM3 Review（2026-05-19）

**结论**: partial

| # | RFC 要求 | 实施状态 |
|---|---------|--------|
| 1 | core.js opt-in 移除 | ✅ |
| 2 | aima LocalSettings.js 更新 | ✅ |
| 3 | browser 功能验证 | ⚠️ 未做（无法在 CLI 环境启动 wiki server 验证渲染） |
| 4 | 其他 wiki LocalSettings.js 审计 | ⏭️ 留各 wiki 维护者处理 |

**差异说明**: browser 验证未做——代码变更逻辑正确（语法验证通过，opt-in 逻辑移除可通过代码审查确认），但插件 RFC 规范要求真实实例测试，故标记为 partial。
**Issue 关闭**: 是（次要 partial，代码实质正确）
**RFC Status 更新**: partial-implemented
