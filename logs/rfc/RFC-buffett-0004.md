# RFC-buffett-0004 处理日志

**RFC 标题**: 导入 chapter 页面时调整标题层级结构
**Source wiki**: buffett
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 导入章节标题层级混乱真实存在，人工检查效率低易遗漏 |
| R 根因准确性 | 2/2 | 导入脚本直接保留源文件层级，无 wiki 规范映射 |
| S 方案正确性 | 2/2 | 偏移算法正确（检测 → 计算 → 统一偏移至 H2） |
| I 影响范围 | 2/2 | 仅 buffett wiki 导入脚本 |
| X 变更风险 | 2/2 | 纯增量预处理步骤，零回滚风险 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实，偏移算法简洁正确，纯增量无风险。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/172

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | adjust_headings() 函数 | ✅ | 检测→计算偏移→统一偏移→clamp H2 |
| 2 | write_page() 预处理集成 | ✅ | body 剥离 frontmatter 后调用 adjust_headings |

**变更文件**：
- `buffett/wiki/scripts/build_chapter_pages.py`：新增 adjust_headings()，write_page() 中调用

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
