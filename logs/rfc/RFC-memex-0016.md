# RFC-memex-0016: gene-lookup 优先级强制执行

- **来源 wiki**: memex
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/101

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 问题可复现且有明确代码证据：W10、butler/SKILL.md 直接 cat skills/gene/，W2 规则在 context 压缩后必然失效，影响所有使用 butler 的 wiki |
| R 根因准确性 | 2/2 | 根因定位精准：规则只存在于单一提示词文件，无执行层保障 |
| S 方案正确性 | 2/2 | 脚本（代码层）+ W0 铁律（最高权威提示词层）双重保障，组合覆盖了所有漏洞路径 |
| I 影响范围 | 2/2 | 所有 wiki 实例均使用同一套基因体系，修复在 memex 主库生效后立即惠及所有下游 |
| X 变更风险 | 2/2 | 纯新增脚本 + 文档修改，无破坏性变更，易回滚 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实、根因准确、方案最小有效，W0（必读）+ 脚本（代码）双保险是该问题的最优解，风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/101

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 `wiki/scripts/gene_lookup.sh` | ✅ | 三级查找逻辑，返回路径，测试通过 |
| 2 | W0 加入铁律 | ✅ | 严禁行为表第 7 条 |
| 3 | W2 示例片段替换 | ✅ | 旧三段 ls/cat 替换为 gene_lookup.sh 调用 |
| 4 | W10、butler/SKILL.md 替换 | ✅ | 可选项也一并完成 |

**Commits**:
- `6daab07`: implement RFC-memex-0016: gene-lookup 优先级强制执行

## ADM3 Review（2026-05-20）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
