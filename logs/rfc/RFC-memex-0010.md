# RFC-memex-0010 处理日志

**RFC 标题**: 新增 SRH1-build-fts-index 原子动作 — FTS 全文索引统一构建
**Source wiki**: memex
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 四个 Wiki 脚本碎片化可验证，memex FTS 为空是具体可复现问题 |
| R 根因准确性 | 1/2 | 缺少独立 `## Root cause` 节，根因隐含在问题描述中 |
| S 方案正确性 | 2/2 | 统一脚本 + config 驱动，输出格式兼容，方法简洁有效 |
| I 影响范围 | 2/2 | 影响三个生产 Wiki + 新 Wiki BIOS 流程，新增 SRH 前缀体系 |
| X 变更风险 | 2/2 | 输出格式不变，前端零改动，可逐个 Wiki 迁移 |
| **总分** | **9/10** | |

**决策**: accept
**理由**: FTS 脚本碎片化是真实问题，config-driven 统一方案简洁低风险，SRH 前缀预留扩展空间。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/45

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 SRH1-build-fts-index 原子动作 | ✅ | skills/atomic/SRH1-build-fts-index.md |
| 2 | 重写 build_fts_index.py 为通用脚本 | ✅ | wiki/scripts/build_fts_index.py，config-driven |
| 3 | 创建 local 覆盖模板 | ✅ | skills/atomic/local/SRH1-build-fts-index.md |
| 4 | 更新 README.md 前缀注册表 + 动作索引 | ✅ | 新增 SRH 前缀，1 个动作 |
| 5 | publish.sh 接入 | ⚠️ | 已记录到 local 模板，各 Wiki 自行启用 |

**Commits**:
- d182825752a59f1ac53cb44930c3ebfd3c00c82d: implement RFC-memex-0010

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 无偏差。config 使用 JSON 而非 JS（与 Python 构建脚本更匹配），输出格式完全兼容。
**Issue 关闭**: 是
**RFC Status 更新**: proposed → accepted → implemented
