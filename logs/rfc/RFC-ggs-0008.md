# RFC-ggs-0008: BIRTH 脚本应通过 pages.json path 字段定位页面文件

- **RFC ID**: RFC-ggs-0008
- **来源 Wiki**: ggs
- **创建日期**: 2026-05-24
- **GitHub Issue**: https://github.com/baojie/memex/issues/134

---

## ADM1 评审（2026-05-24）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 明确可复现；memex/wiki/scripts/chapter_integrity.py 已证实 `pid[:2]` 写法存在于共享脚本，问题不只限于 ggs |
| R 根因准确性 | 2/2 | 定位精准：BIRTH.md 无路径定位约束 + pages.json.path 已存在但未被引导使用 |
| S 方案正确性 | 1/2 | 方案本身简洁有效；RFC 缺少 `## Test case` 节，ADM2 实施时需补充验证记录 |
| I 影响范围   | 2/2 | 影响所有 wiki 的 BIRTH Phase 5-B 实施；memex 共享脚本审查属全局级别 |
| X 变更风险   | 1/2 | 修改 BIRTH.md 低风险；审查并修改共享脚本需逐个验证，属中等风险 |
| **总分**     | **8/10** | |

**决策**: accept ✅
**理由**: 问题真实（共享脚本已证实），根因清晰，方案有效，总分 8/10 符合 accept 门槛。
**规范预检**: RFC 缺少 `## Test case` 节，ADM2 实施时需补充验证记录（S 扣 1 分）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/134

## ADM2 实施（2026-05-24）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | BIRTH.spec.md Phase 5-B 新增约束 | ✅ | 铁律 + 代码示例写入 Phase 5-B"编写批量脚本"步骤 |
| 2 | 审查 memex 共享脚本并修复 | ✅ | `chapter_integrity.py` C07 改为读 `pages[pid]['path']`，兜底保留旧逻辑 |
| 3 | CONSTITUTION.md 加技术约定（可选） | ✅ | 新增 §十九 |

**Commits**:
- `dc0cf7fae97e7cba0f33b35ab51004406a9c6ce5`: implement RFC-ggs-0008: 批量脚本必须通过 pages.json path 定位页面文件

## ADM3 Review（2026-05-24）

**结论**: faithful ✅
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
