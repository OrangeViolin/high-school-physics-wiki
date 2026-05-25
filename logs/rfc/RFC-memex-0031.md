# RFC-memex-0031 处理日志

**RFC 标题**: BIRTH hero 初始化添加 BOOK_DISPLAY 和内联 SVG favicon
**Source wiki**: memex
**创建日期**: 2026-05-26

---

## ADM1 评审（2026-05-26）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | BOOK_DISPLAY 缺失致 4 wiki 白屏；favicon 404 影响所有新 wiki |
| R 根因准确性 | 2/2 | 模板未同步 home 插件后增配置项；favicon 为初始化遗漏 |
| S 方案正确性 | 2/2 | BOOK_DISPLAY 导出 + 注释规则；{{FAVICON_SVG}} 与现有机制一致 |
| I 影响范围 | 2/2 | 仅 BIRTH 初始化流程，不涉及存量 wiki |
| X 变更风险 | 2/2 | 纯增量，零回滚风险 |
| **总分** | **10/10** | |

**决策**: accept
**理由**: 问题真实影响面广，方案简洁，纯增量无风险。

**规范预检**: OK
**安全预检**: OK

**GitHub issue**: https://github.com/baojie/memex/issues/171

---

## ADM2 实施（2026-05-26）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | zh hero.js 模板加 BOOK_DISPLAY | ✅ | export BOOK_DISPLAY = 'strip' + 注释 |
| 2 | en hero.js 模板加 BOOK_DISPLAY | ✅ | export BOOK_DISPLAY = 'card' + 注释 |
| 3 | index.html.template 加 {{FAVICON_SVG}} | ✅ | 占位符置于 <title> 之后 |
| 4 | Phase 1-B favicon 生成步骤 | ✅ | 读取 PRIMARY_COLOR/WIKI_NAME → 生成 SVG → 替换 |

**变更文件**：
- `BIRTH.spec.md`：Phase 2-A hero.js zh/en 模板加 BOOK_DISPLAY；Phase 1-B 加 favicon 生成步骤
- `wiki/public/index.html.template`：加 {{FAVICON_SVG}} 占位符

---

## ADM3 Review（2026-05-26）

**结论**: faithful
**差异说明**: 无
**Issue 关闭**: 是
**RFC Status 更新**: implemented
