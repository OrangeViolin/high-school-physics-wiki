# RFC-munger-0004 处理日志

**RFC 标题**: 要求 pypinyin 在 egg 阶段安装，否则 BIRTH/GROW/Butler 拒绝执行
**Source wiki**: munger
**创建日期**: 2026-06-02

---

## ADM1 评审（2026-06-04）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现。munger wiki 实际损害：37 个中文词条被错误分配为 UTF-8 hex 分桶（如 `e883/能力圈`），且 fallback 行为静默，比直接报错更难排查 |
| R 根因准确性 | 2/2 | 根因精准：可选依赖 + 静默 fallback + 缺少前置验证，三层缺失层叠导致问题 |
| S 方案正确性 | 2/2 | 方案层次完整：入口前置检查（防运行） + egg 阶段安装（防再发） + page_bucket.py 改为必要依赖（消除静默 fallback） |
| I 影响范围   | 2/2 | 影响所有使用中文分桶的 wiki（aima/munger/three-body/honglou 等）|
| X 变更风险   | 1/2 | 将 pypinyin 从可选改为必要依赖有行为变更风险：现有 wiki 升级后如环境缺 pypinyin 会报 ImportError。但 pypinyin 是轻量纯 Python 包（pip install 即装），风险可控 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 问题明确、方案完整、三层防御体系合理。X 风险可控（pip install 即可修复）。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/263

---

## ADM2 实施（2026-06-04）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | page_bucket.py 改为必要依赖 | ✅ | CJK slug 遇缺失 pypinyin → raise ImportError(安装指引) |
| 2 | egg 阶段安装 pypinyin | ✅ | EGG.spec.md 0-D 增强说明，CJK wiki 必须有 pypinyin |
| 3 | boot/grow/butler 入口检查 | ✅ | 三个 skill 入口添加 pypinyin 门控 |

**Commits**:
- [568c9e7](https://github.com/baojie/memex/commit/568c9e7): implement RFC-munger-0004

---

## ADM3 Review（2026-06-04）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
