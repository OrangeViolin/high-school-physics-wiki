# RFC-investor-0017: add_page.py 应使用 page_bucket() 而非 slug[:2]

- **来源 wiki**: investor
- **创建日期**: 2026-05-21
- **GitHub issue**: https://github.com/baojie/memex/issues/113

---

## ADM1 评审（2026-05-21）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | investor wiki 16个中文 slug 产生中文桶名，实测证明；§15.1 有明确规范 |
| R 根因准确性 | 2/2 | add_page.py 早于 page_bucket.py 存在，未同步更新 |
| S 方案正确性 | 2/2 | 两行改动（import + 调用替换），page_bucket.py 已是共享模块 |
| I 影响范围   | 2/2 | 所有 wiki 的 add_page.py 调用路径均受影响 |
| X 变更风险   | 2/2 | 仅替换桶名计算逻辑，无向后兼容问题 |
| **总分**     | **10/10** | |

**决策**: accept
**规范预检**: OK — Target `wiki/scripts/add_page.py`，第 20/73 行。
**安全预检**: OK — 无安全风险。
**GitHub issue**: https://github.com/baojie/memex/issues/113

---

## ADM2 实施（2026-05-21）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | import page_bucket | ✅ | 第 21 行追加 `from page_bucket import page_bucket` |
| 2 | 替换 `slug[:2].lower()` 为 `page_bucket(args.slug)` | ✅ | 第 73 行，同时删除 `bucket` 变量 |
| 3 | 测试文件更新 | N/A | `test_add_page.py` 不存在，跳过 |

**Commits**:
- `01f0151`: fix(add_page): 使用 page_bucket() 替代 slug[:2] 计算分桶目录

---

## ADM3 Review（2026-05-21）

**结论**: faithful
**差异说明**: 测试文件不存在（RFC 中注明"若存在"），跳过属于正常情况。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
