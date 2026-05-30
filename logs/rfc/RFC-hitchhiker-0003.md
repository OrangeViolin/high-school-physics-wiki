# RFC-hitchhiker-0003: BIRTH.md 分桶规范缺陷修复与防线体系

- **Issue**: https://github.com/baojie/memex/issues/211
- **Source wiki**: hitchhiker
- **Created**: 2026-05-28

---

## ADM1 评审（2026-05-30）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 230 个文件落在错误桶中（39 实体 + 191 章节），数据明确、可复现 |
| R 根因准确性 | 2/2 | 三根因精准：Phase 4-A 缺算法约束、Phase 5-B 铁律只覆盖读路径、检查点位置靠前 |
| S 方案正确性 | 2/2 | 四修改直接对应三根因，每条均有具体改动位置与措辞 |
| I 影响范围 | 2/2 | 影响 BIRTH.spec.md 模板，所有子 wiki 统一受益 |
| X 变更风险 | 2/2 | 仅 spec 描述和检查点位置变更，无运行时代码改动，低风险可回滚 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题定义清晰量化、根因定位精准、四修改方案紧耦合三根因、风险极低。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/211

## ADM2 实施（2026-05-30）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | Phase 4-A 加 bucket 算法约束 | ✅ | build_chapter_pages.py 描述中追加 page_bucket() 要求 |
| 2 | Phase 5-B 铁律扩展覆盖写路径 | ✅ | 在现有读路径铁律后追加写路径铁律 |
| 3a | 检查点措辞全模板更新 | ✅ | 7 处 "一次" → "启动时 + 每个写 pages/ 步骤后" |
| 3b | Phase 4-A 后新增检查点 | ✅ | 章节导入完成后执行 |
| 3c | Phase 5-C 后新增检查点 | ✅ | PN 赋号完成后执行 |
| 4 | BIRTH.spec.md 模板同步 | ✅ | 修改 1-3 直接应用于模板 |

**Commits**:
- `ed8597d`: implement RFC-hitchhiker-0003: BIRTH.spec.md 分桶规范缺陷修复与防线体系

## ADM3 Review（2026-05-30）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
