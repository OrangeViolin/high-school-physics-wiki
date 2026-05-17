# RFC-aima-0043 处理日志

**RFC 标题**: 全面迁移脚本路径——wiki/public → docs/wiki
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）【已修正】

> 初次评审前提有误（误以为 memex 自身未迁移），用户确认后重新评估。

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 所有 wiki 实例（包括 aima）使用 `docs/wiki/`，脚本硬编码 `wiki/public` 造成路径完全错误 |
| R 根因准确性 | 2/2 | 根因准确：`ROOT = parents[N]` 固定指向 memex，且默认路径 `wiki/public` 不符合实际规范 |
| S 方案正确性 | 1/2 | 方向正确（WIKI_ROOT 环境变量 + `docs/wiki` 默认值）；缺 Test case 节 |
| I 影响范围   | 2/2 | 受影响脚本清单准确（10 个 A 类），优先级分析正确 |
| X 变更风险   | 1/2 | 10+ 脚本改动，但模式机械统一；区分 WIKI_ROOT（目标 wiki）与 _MEMEX（脚本路径）可控风险 |
| **总分**     | **8/10** | |

**决策**: accept
**理由**: 所有 wiki 实例使用 `docs/wiki/`，脚本路径迁移有必要且方案正确。用 `WIKI_ROOT` env var 区分"目标 wiki 根"和"memex 脚本路径"，兼顾可配置性与正确性。
**GitHub issue**: https://github.com/baojie/memex/issues/57

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | 脚本 | 状态 | 说明 |
|---|------|------|------|
| A1 | `edit_page.py` | ✅ | WIKI_ROOT env var + docs/wiki/pages |
| A2 | `add_page.py` | ✅ | 同上 |
| A3 | `record_revision.py` | ✅ | PUBLIC/PAGES/HIST/RECENT 全迁移 |
| A4 | `hooks/auto_record_revision.py` | ✅ | docs/wiki/pages |
| A5 | `build_line_index.py` | ✅ | PUBLIC = docs/wiki |
| A6 | `link_name_list.py` | ✅ | PAGES = docs/wiki/pages |
| A7 | `butler/build_wanted_pages.py` | ✅ | PAGES_DIR/JSON/OUT_JSON 全迁移 |
| A8 | `butler/bulk_wikilink.py` | ✅ | PAGES + REG_PATH 迁移 |
| A9 | `batch_person_rebuild.py` | ✅ | 含 rebuild_registry cwd 修正 |
| A10 | `create_person_pages.py` | ✅ | 含 rebuild_registry + record_revision |
| A11 | `build_fts_index.py` | ✅ | DEFAULT_CONFIG pagesDir/outputPath |
| + | `build_sentence_index.py` | ✅ | 顺带修正默认页面目录 |

**Commits**:
- `d993fbb`: fix(scripts): 迁移脚本路径 wiki/public → docs/wiki（RFC-aima-0043）

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: 12 个脚本（含 build_sentence_index.py 顺带修正）均完整迁移；B 类 docstring/注释按 RFC 优先级留待后续
**Issue 关闭**: 是
**RFC Status 更新**: implemented
