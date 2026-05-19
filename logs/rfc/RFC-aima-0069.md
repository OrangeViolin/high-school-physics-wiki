# RFC-aima-0069: Wiki UI 语言与编辑摘要语言不跟随用户语言设置

- **来源 wiki**: aima
- **创建日期**: 2026-05-20
- **GitHub issue**: https://github.com/baojie/memex/issues/89

---

## ADM1 评审（2026-05-20）

| 维度 | 得分 | 说明 |
|------|------|------|
| P 问题真实性 | 2/2 | 两个 bug 均明确可复现，影响所有英文界面用户 |
| R 根因准确性 | 1/2 | Bug 2 根因准确；Bug 1 错误引用 MediaWiki 概念（本系统为自定义 JS wiki，无 LocalSettings.php / $wgLanguageCode） |
| S 方案正确性 | 1/2 | Bug 2 方案正确；Bug 1 方案指向错误层（MediaWiki 配置），应改为 diff 插件 i18n 层 |
| I 影响范围   | 1/2 | 影响启用英文界面的 wiki，属中等范围 |
| X 变更风险   | 2/2 | 低风险，仅涉及显示字符串，不影响内容或数据 |
| **总分**     | **7/10** | |

**决策**: accept-modified 🔧
**理由**: Bug 2 可直接实施；Bug 1 根因分析有误，需将修复重定向至 diff 插件的 i18n 层，而非不存在的 MediaWiki 配置。
**规范预检**: 需注意——Bug 1 方案引用了本系统中不存在的 MediaWiki 术语，ADM2 实施时须修正方向。
**安全预检**: OK
**GitHub issue**: https://github.com/baojie/memex/issues/89

---

## ADM2 实施（2026-05-20）

**实施清单**：

| # | RFC 要求 | 状态 | 说明 |
|---|---------|------|------|
| 1 | Bug 1: history 页面 UI 字符串 i18n | ✅ | `recent/index.js`: 修复 3 处硬编码中文（`共 N 条修订`、`第 N/M 页`、`显示 N 条修订 · M 个页面`），改用 `t('sh_revisions')` 和 `core.lang` 判断 |
| 2 | Bug 2: edit summary 跟随 WIKI_LANG | ✅ | `add_page.py` + `edit_page.py`: 新增 `_detect_lang()` 读取 `local/config.md`，`WIKI_LANG=en` 时默认 summary 输出英文 |

**调整**：Bug 1 按 Evaluation Note 修正方向，修复位置从 MediaWiki 配置层改为 recent 插件 i18n 层。

**Commits**:
- `5a9a26e`: implement RFC-aima-0069: wiki UI/summary language follows WIKI_LANG

---

## ADM3 Review（2026-05-20）

**结果**: faithful ✅

| 要求 | 检查 |
|------|------|
| Bug 1 修复 history i18n | ✅ 完整，3 处均已修复，无遗漏 |
| Bug 2 读取 WIKI_LANG | ✅ 完整，add/edit 两脚本均已更新 |

**GitHub issue**: 已关闭（#89）
