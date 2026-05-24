
## ADM1 评审（2026-05-25）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三个问题均可复现：publish.sh.template 与实况脚本 divergence、symlink 因 dirname "$0" 解析错误不可行、各 wiki 维护负担 |
| R 根因准确性 | 2/2 | cp 模板后各副本冻结无法接收上游更新，定位精准 |
| S 方案正确性 | 2/2 | --wiki-root 参数 + wrapper 委托，最小改动，向后兼容，无副作用 |
| I 影响范围 | 2/2 | 影响所有子 wiki + BIRTH 新 wiki 创建流程 |
| X 变更风险 | 2/2 | 无参时完全向后兼容，已有 wiki 不强制迁移，wrapper 创建可逆 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 方案清晰简洁，向后兼容，直接进入 ADM2 实施。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/160

## ADM2 实施（2026-05-25）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | memex publish.sh 增加 --wiki-root 参数 | ✅ | readlink -f + --wiki-root 处理，向后兼容 |
| 2 | BIRTH.spec.md §0-D 方案 B/C 改为 wrapper 创建 | ✅ | cp template 替换为 wrapper 代码块 + 引用 |
| 3 | publish.sh.template 标记 deprecated | ✅ | 文件头添加 DEPRECATED 标记 |

**Commits**:
- 2da1a28175750cb2a83afcbf4dfedba3e3308537: feat(publish): 实现 RFC-investor-0028——publish.sh 增加 --wiki-root 参数，BIRTH 改用 wrapper

## ADM3 Review（2026-05-25）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: proposed → accepted → implemented
