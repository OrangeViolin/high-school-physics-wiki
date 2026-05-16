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
