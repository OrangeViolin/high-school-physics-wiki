# RFC-liangjing-0003 处理日志

**RFC 标题**: CJK 分桶依赖 pypinyin 缺失时静默降级致桶名混乱
**Source wiki**: liangjing
**创建日期**: 2026-05-30

---

## ADM1 评审（2026-06-01）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | pypinyin 缺失静默 hex fallback 导致桶名不一致 |
| R 根因准确性 | 2/2 | 精准：try/except ImportError 无任何警告 |
| S 方案正确性 | 1/2 | 方向正确但实施改为通用 requirements 机制 |
| I 影响范围   | 1/2 | 仅 CJK wiki |
| X 变更风险   | 2/2 | 低风险 |
| **总分**     | **8/10** | |

**决策**: accept-modified
**理由**: 采纳核心思路（依赖缺失应显式报错），但改用通用 requirements 机制
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/218

---

## ADM2 实施（2026-06-01）

**实施清单**：

| # | RFC 要求（修正方向） | 状态 | 说明 |
|---|---------|------|------|
| 1 | 新建 requirement.template.txt | ✅ | 通用依赖声明 |
| 2 | EGG.spec.md 0-D 新增步骤 | ✅ | 复制模板 + pip install |
| 3 | page_bucket.py pypinyin 缺失警告 | ✅ | RuntimeWarning |
| 4 | egg SKILL.md 首次运行自动复制 | ✅ | |

**Commits**:
- `ab9b940`: implement RFC-liangjing-0003

---

## ADM3 Review（2026-06-01）

**结论**: faithful
**差异说明**: 按 accept-modified 方向，原 RFC 的"BIRTH.spec.md 逐项登记"改为"通用 requirement.template.txt 机制"
**Issue 关闭**: 是
**RFC Status 更新**: implemented
