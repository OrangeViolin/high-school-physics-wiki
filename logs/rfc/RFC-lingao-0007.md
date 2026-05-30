# RFC-lingao-0007: BIRTH Phase 10 引用的 lint_bucket_structure.py 脚本缺失

- **Issue**: https://github.com/baojie/memex/issues/210
- **Source wiki**: lingao
- **Created**: 2026-05-28

---

## ADM1 评审（2026-05-30）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 子 wiki 运行 BIRTH Phase 10 时 `python3 wiki/scripts/lint_bucket_structure.py --fix` 确实报错，可复现 |
| R 根因准确性 | 1/2 | RFC 称"memex 未建脚本"不准确——脚本已于 2026-05-25 在 memex 创建；真实根因是子 wiki 缺少脚本访问机制 |
| S 方案正确性 | 1/2 | "补建脚本"方向正确，但脚本已在 memex 存在，不需要重复创建 |
| I 影响范围 | 1/2 | 影响使用 BIRTH Phase 10 的子 wiki（lingao 等） |
| X 变更风险 | 2/2 | 低风险——添加 symlink/copy 到子 wiki，不修改 memex 现有代码 |
| **总分** | **7/10** | |

**决策**: accept-modified
**理由**: 问题存在且明确，但根因定位和解决方案需修正方向。脚本已在 memex（commit d4ab831）存在，ADM2 调整为在子 wiki 中添加脚本访问。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/210

## ADM2 实施（2026-05-30）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | lingao 子 wiki 可调用 lint_bucket_structure.py | ✅ | 创建 symlink → memex 源脚本，已验证执行通过 |
| 2 | 处理依赖（page_bucket.py, page_utils.py） | ✅ | 同时创建 symlink |
| └ | memex 已有脚本 | ⚠️ | 脚本已在 memex 存在（commit d4ab831），无需重复创建 |

**Commits**:
- `f4c0b113` (lingao): implement RFC-lingao-0007: 子 wiki 添加 lint_bucket_structure.py symlink

## ADM3 Review（2026-05-30）

**结论**: faithful
**差异说明**: 按 ADM1 accept-modified 调整方向，memex 原脚本已存在，改在子 wiki 添加 symlink
**Issue 关闭**: 是
**RFC Status 更新**: implemented
