# RFC-aima-0022-unify 处理日志

**RFC 标题**: 将剩余 4 个通用脚本迁入 memex（TOC 生成、锚点注入、引用链接）
**Source wiki**: aima
**创建日期**: 2026-05-18
**GitHub issue**: https://github.com/baojie/memex/issues/60

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 4 个脚本在 AIMA 实际存在且有硬编码路径，与 RFC-0021 同源问题 |
| R 根因准确性 | 2/2 | hardcoded PROJECT_ROOT 常量阻止跨 wiki 复用，根因定位精准 |
| S 方案正确性 | 2/2 | 严格复用 RFC-0021 已验证模式（page_utils + argparse --wiki-root） |
| I 影响范围   | 2/2 | generate_toc/inject_anchors 高通用性，所有 wiki 受益 |
| X 变更风险   | 1/2 | AIMA 删除脚本后需验证 BIOS 调用链；link_bib 学术格式约定需接受 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 完全延续 RFC-0021 模式，page_utils 基础设施已就位，风险可控，有明确实施路线图。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/60

---

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | inject_section_anchors.py: page_utils + --wiki-root | ✅ | |
| 2 | inject_page_markers.py: page_utils + --wiki-root | ✅ | |
| 3 | link_bib_citations.py: page_utils + --wiki-root | ✅ | |
| 4 | generate_toc.py: page_utils + --wiki-root，默认路径用 get_wiki_data() | ✅ | |
| 5 | AIMA 侧删除 4 个脚本 | ⚠️ | 范围外，需在 aima wiki 另行处理 |

**Commit**: d05d01e

---

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: AIMA 侧脚本删除不在 memex 范围内，与 RFC-0021 处理方式一致
**Issue 关闭**: 是
**RFC Status 更新**: implemented
