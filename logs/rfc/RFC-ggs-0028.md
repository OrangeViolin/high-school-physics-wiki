# RFC-ggs-0028 处理日志

**RFC 标题**: wiki_commit.sh 提交前自动重建 pages.json + pages.lite.json
**Source wiki**: ggs
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 已造成 GGS 生产故障（315 页面无法加载），影响所有 memex wiki |
| R 根因准确性 | 2/2 | 根因链完整：registry 格式变更 → 提交前不重建 → server 不检测 |
| S 方案正确性 | 2/2 | 方案 A 零依赖低风险，B/C 补充合理 |
| I 影响范围 | 1/2 | 涉及多 wiki 的 wiki_commit.sh 修改及引擎模板新增 |
| X 变更风险 | 2/2 | 纯增量改动（bash 加 python3 调用 + 新模板文件） |
| **总分** | **9/10** | |

**决策**: accept
**理由**: 问题真实且已造成生产故障，方案 A 简洁零风险。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/170

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 方案 A: investor wiki_commit.sh | ✅ | 提交前重建 registry |
| 2 | 方案 A: aima wiki_commit.sh | ✅ | 同上 |
| 3 | 方案 B: _schema_version | ✅ | build_registry.py 输出加 _schema_version: 2 |
| 4 | 方案 C: 引擎模板 | ✅ | wiki/scripts/wiki_commit.template.sh 新增 |

**变更文件**：
- `wiki/scripts/build_registry.py`：全量 + lite 输出加 `_schema_version: 2`
- `wiki/scripts/wiki_commit.template.sh`：新增引擎标准 commit 模板
- `investor/wiki/scripts/wiki_commit.sh`：提交前重建 registry
- `aima/wiki/scripts/wiki_commit.sh`：提交前重建 registry

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
