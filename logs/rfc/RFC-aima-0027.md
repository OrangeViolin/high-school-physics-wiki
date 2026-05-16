# RFC-aima-0027 处理日志

**RFC 标题**: TOC 页面设计标准与原子动作
**Source wiki**: aima
**创建日期**: 2026-05-17

---

## ADM1 评审（2026-05-17）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 三个 wiki 格式不统一的问题确实存在，表格有据可查 |
| R 根因准确性 | 2/2 | 根因明确：缺乏统一规范，aima 格式最完备但未被标准化 |
| S 方案正确性 | 1/2 | 方案逻辑完整，但缺少 `## Test case` 节，按规则扣 1 分 |
| I 影响范围   | 2/2 | 影响明确：新 wiki 受益、已有 wiki 可选迁移、BIOS 集成清晰 |
| X 变更风险   | 2/2 | 仅新增脚本和规范文档，不修改现有页面，风险极低 |
| **总分**     | **9/10** | |

**决策**: accept
**理由**: RFC 问题真实、方案完整、风险极低，总分 9/10 直接 accept。缺少 Test case 节，ADM2 实施时补充验证记录。
**GitHub issue**: https://github.com/baojie/memex/issues/28

---

## ADM2 实施（2026-05-17）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | 文件命名标准（en/zh/ja + fallback） | ✅ | `generate_toc.py` 内置 `LANG_DEFAULTS` 覆盖三语言 |
| 2 | Frontmatter 模板（type:overview, pn_prefix, aliases, quality:stub） | ✅ | 脚本生成完整符合规范的 frontmatter |
| 3 | 层级缩进（Part 0tab / Chapter 1tab / Section 2tab） | ✅ | 实现；Part 层级依赖 `--parts-config` 可选传入 |
| 4 | PN 前缀编号（流水 NNN，001 起步） | ✅ | `next_pn()` 实现，dry-run 验证正常 |
| 5 | 链接格式（Section 锚点 `a-secN-M`，Chapter 直链） | ✅ | anchor_id 加 `a-` 前缀处理正确 |
| 6 | PREFACE_IDS 注册说明 | ✅ | BIOS.spec.md Phase 3-C 已加示例 |
| 7 | 原子动作 `generate_toc.py`（CLI 入参、dry-run） | ✅ | 脚本已创建，语法验证通过 |
| 8 | BIOS.spec.md Phase 3-C 更新引用 generate_toc.py | ✅ | 已替换原手动创建说明 |
| 9 | 兼容性：已有 wiki 不强制迁移 | ✅ | 仅供新 wiki 初始化，现有 TOC.md 未改动 |

**Commits**:
- `d1dc03e` (aima): implement RFC-aima-0027: 新增 generate_toc.py 原子动作，标准化 TOC 页面生成
- `7b6ef2d` (memex): implement RFC-aima-0027: 更新 BIOS.spec.md Phase 3-C，新增 RFC-aima-0027 处理日志

---

## ADM3 Review（2026-05-17）

**结论**: faithful
**差异说明**: RFC 提到可在 CLAUDE.md 添加参考，实际判断为可选项，不影响 faithful 判定。
**Issue 关闭**: 是
**RFC Status 更新**: implemented
