# RFC-aima-0021-unify 处理日志

**RFC 标题**: 将通用 wiki 脚本统一化到 memex，通过 page_utils 消除同构副本
**Source wiki**: aima
**创建日期**: 2026-05-18
**GitHub issue**: https://github.com/baojie/memex/issues/59

---

## ADM1 评审（2026-05-18）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 11 个脚本同构重复，有具体 incident（fence protection 分叉） |
| R 根因准确性 | 2/2 | 脚本硬编码路径常量、缺乏统一路径发现机制，定位精准 |
| S 方案正确性 | 2/2 | 复用现有 page_utils 基础设施，argparse fallback 保持向后兼容 |
| I 影响范围   | 2/2 | 影响所有 wiki 实例及新 wiki 初始化流程（BIOS.spec.md） |
| X 变更风险   | 1/2 | memex 侧向后兼容；AIMA 脚本删除需与调用方协调更新，属中等风险 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: 方案直接解决"新 wiki 必须复制脚本"的痛点，充分利用已有 page_utils，风险可控，有明确实施路线图。
**规范预检**: OK
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/59

---

## ADM2 实施（2026-05-18）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | normalize_fig_blocks.py: page_utils + argparse + fence protection | ✅ | fence protection 从 AIMA 版回移植 |
| 2 | normalize_table_blocks.py: page_utils + argparse | ✅ | |
| 3 | normalize_pandoc_spans.py: page_utils + argparse | ✅ | |
| 4 | lint_list_spacing.py: page_utils + argparse | ✅ | |
| 5 | normalize_xhtml_links.py: 确认已有 page_utils | ✅ | 跳过（已完成）|
| 6 | normalize_page_links.py: 确认已有 page_utils | ✅ | 跳过（已完成）|
| 7 | build_page_map.py: 确认 epub 默认路径 | ✅ | 跳过（已完成）|
| 8 | normalize_toc_links.py: 从 AIMA 移植 | ✅ | 路径改用 get_pages/get_wiki_data |
| 9 | normalize_math_blank_lines.py: 从 AIMA 移植 | ✅ | 路径改用 get_pages |
| 10 | fix_pn_inside_math.py: 从 AIMA 移植 | ✅ | ASSIGN_PN 改为 $WIKI_ROOT/wiki/scripts/ 动态发现 |
| 11 | build_section_anchor_map.py: 从 AIMA 移植 | ✅ | epub 默认路径改为扫描 corpus/archive/*.epub |
| 12 | BIOS.spec.md: 去掉脚本复制步骤 | ✅ | 1-D 节 + Phase 3-B 流水线更新 |
| 13 | AIMA 侧脚本删除 | ⚠️ | 范围外，需在 aima wiki 另行处理 |

**Commits**:
- `42beb2c`: implement RFC-aima-0021 (通用 wiki 脚本统一化到 memex，通过 page_utils 消除同构副本)

---

## ADM3 Review（2026-05-18）

**结论**: faithful
**差异说明**: AIMA 侧脚本删除不在 memex 范围内，已在 issue 和 RFC 文件中说明
**Issue 关闭**: 是
**RFC Status 更新**: implemented
