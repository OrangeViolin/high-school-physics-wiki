# RFC-buffett-0001 处理日志

**RFC 标题**: 正式定义 VVV 卷号前缀 PN 格式并同步正则以支持非数字卷号
**Source wiki**: buffett
**创建日期**: 2026-05-25

---

## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 4 个具体问题均有代码位置和示例，影响面广 |
| R 根因准确性 | 2/2 | 根因精准：单卷设计→multi-volume ad-hoc→未上升为共享规范 |
| S 方案正确性 | 2/2 | 方案全面、向后兼容（PN_SCHEME 默认 standard）、无副作用 |
| I 影响范围   | 2/2 | 影响 buffett/three-body + memex 共享规范 + 8+ 脚本 + 技能文件 |
| X 变更风险   | 2/2 | 默认 standard 向后兼容，可逐步验证，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 方案精准解决了多卷 wiki 的 PN 格式碎片化问题，向后兼容，实施路径清晰。

**规范预检**: OK
**安全预检**: OK

**ADM2 注意事项**: 
- 前端插件（`wiki/public/plugins/`）也需要同步支持 VVV 卷号前缀
- 插件 RFC 变更需满足额外验收门槛：真实实例测试 + 测试记录随 commit 提交

**GitHub issue**: https://github.com/baojie/memex/issues/165

---

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | data-pn.md 定义 VVV | ✅ | 概述节扩展为卷号+子段+PN_SCHEME三段定义 |
| 2 | pn_patterns.py 更新 | ✅ | VOL/FIRST/_LINT_CH 新增，所有模式更新 |
| 3 | 依赖脚本同步 | ✅ | 7 个脚本已更新/验证 |
| 4 | PN_SCHEME 配置读取 | ✅ | page_utils.get_pn_scheme() + --scheme CLI |
| 5 | data-pn.md 概述更新 | ✅ | 正式格式定义 |
| 6 | 前端插件 | ✅ | pn-citation/index.js VOL 正则 |

**Commits**:
- 07f8d34: implement RFC-buffett-0001: VVV 卷号前缀 PN 格式扩展

---

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
