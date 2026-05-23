# RFC-memex-0020: BIRTH 初始化 publish 脚本时在 wiki 根目录创建 publish.sh 快捷方式

- **Source wiki**: memex
- **Created**: 2026-05-24
- **Issue**: https://github.com/baojie/memex/issues/135

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | BIRTH.spec.md 第147行 "bash publish.sh --push" 暗示根目录用法，但实际创建路径为 wiki/scripts/publish.sh，每个新建 wiki 均受影响 |
| R 根因准确性 | 2/2 | BIRTH 基因在 cp publish.sh.template 后无后续步骤创建根目录快捷入口，根因定位准确 |
| S 方案正确性 | 2/2 | 包装脚本 exec "$(dirname "$0")/wiki/scripts/publish.sh" "$@" 简洁有效，传参透明，无副作用 |
| I 影响范围   | 2/2 | 影响所有通过 BIRTH 新建的 wiki，覆盖新建流程 |
| X 变更风险   | 2/2 | 仅新增文件，不修改已有脚本，易回滚 |
| **总分**     | **10/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案简洁，影响所有新建 wiki，低风险。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/135

## ADM2 实施（2026-05-24）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIRTH Phase 0-D 方案 B/C 完成后新增创建 publish.sh 步骤 | ✅ | 新增 "方案 B/C 完成后" checkbox，含 cat heredoc + chmod +x |
| 2 | 脚本内容为 exec 包装，透明传参 | ✅ | 原样落地 exec "$(dirname "$0")/wiki/scripts/publish.sh" "$@" |
| 3 | chmod +x | ✅ | 已包含 |
| 4 | 纳入版本控制 | ✅ | 0-E 提交步骤追加 git add publish.sh（方案 A 兼容处理） |

**Commits**:
- `636801a6e50d416f3cef2661baeed21910991633`: implement RFC-memex-0020: BIRTH Phase 0-D 新增根目录 publish.sh 快捷方式

## ADM3 Review（2026-05-24）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
