# RFC-aima-0022 处理日志

**RFC 标题**: TOC 导航链接修复 — 默认目录页 ID 与 TOC.md 链接转换
**Source wiki**: aima
**创建日期**: 2026-05-16

---

## ADM1 评审（2026-05-16）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | Fix A: '目录' 硬编码导致英文 wiki 死链；Fix B: TOC.md 裸 xhtml 链接全部失效 |
| R 根因准确性 | 2/2 | Fix A: chapter/index.js 默认值 + plugins.json 缺声明；Fix B: pandoc 生成的 TOC 链接格式不被 normalize_xhtml_links 覆盖 |
| S 方案正确性 | 1/2 | Fix A 两处修改正确，A3 BIOS 配置步骤需验证 localConfig 机制；Fix B 依赖 RFC-0023，方案待定 |
| I 影响范围   | 2/2 | Fix A 影响所有使用 chapter 插件的 wiki；Fix B 仅影响 TOC.md |
| X 变更风险   | 2/2 | Fix A 低风险且有降级路径；Fix B 依赖 0023 实施后评估 |
| **总分**     | **9/10** | |

**决策**: accept-modified
**理由**: Fix A 独立可行，立即实施。Fix B 依赖 RFC-0023，延至其后再议。
**规范预检**: OK（Fix A 无需规范变更）
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/23

---

## ADM2 实施（2026-05-16）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| A1 | chapter/index.js 默认值 `'目录'` → `'_TOC_'` | ✅ | 语言无关通用约定 |
| A2 | plugins.json 补充 TOC_PAGE_ID 声明 | ✅ | source + dist 同步更新 |
| A3 | BIOS.spec.md 新增 chapter.config.js 步骤 | ✅ | 接 i18n.config.js 之后，按语言设值 |
| A4 | aima wiki chapter.config.js | ✅ | TOC_PAGE_ID = 'TOC' |
| B1-B4 | TOC.md 链接转换 | ⏳ | 待 RFC-0023 实现 |

**Commits**:
- `2124d0d`: implement RFC-aima-0022 Fix A (chapter 插件默认目录页 ID 改为 _TOC_)
- `ba26533` (aima-docs): add chapter.config.js with TOC_PAGE_ID

---

## ADM3 Review（2026-05-16）

**结论**: partial
**差异说明**: Fix B 依 ADM1 决策延至 RFC-0023 后。
**Issue 关闭**: 是
**RFC Status 更新**: partial-implemented
