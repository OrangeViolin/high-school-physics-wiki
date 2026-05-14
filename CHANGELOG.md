# Changelog

All notable changes to Memex are documented here.

Format: `YYYY-MM-DD | type | description`
Types: `init` `feat` `fix` `refactor` `docs` `skill` `harness` `meta`

---

## 2026-05-14

- `feat` i18n 引擎完整国际化：strings.js 重构为 key-first 格式，支持中文/英文/日文三语切换
- `feat` DEFAULT_LANG 改为 `en`，新增日语 (`ja`) 为第三支持语言，SUPPORTED_LANGS = `['zh','en','ja']`
- `feat` plugins.json 所有插件添加 `name_en`、`name_ja`、`description_zh`、`description_en`、`description_ja` 字段
- `feat` special.js 添加 `desc_en`/`desc_ja` 字段 + `pickDesc()` 通用语言回退辅助函数
- `fix` i18n 插件 `onBoot.tap` → `onBoot.add`，修复语言选择器无法注入设置面板的 bug
- `refactor` QUERY_FIELD_LABELS / QUERY_TYPE_LABELS / META_FIELD_LABELS / CHANGE_TYPE_LABELS 全部转为 `{ zh, en }` 双语格式
- `refactor` sidebar 插件传入 `core` 以支持 `t()` 翻译；wikilink 断链 tooltip 通过 `t('wl_unresolved')` 翻译
- `refactor` chapter 插件 TOC 页 ID 从硬编码 `#目录` 改为 `localConfig.TOC_PAGE_ID` 可配置
- `fix` 全面消除 `wiki/public/js/` 和 `plugins/` 中所有硬编码 UI 字符串（28 个文件）

## 2026-05-06

- `init` Project scaffolded: README.md establishing core framework derived from three-body, shiji-kb, honglou wikis
- `docs` Defined six design principles: bottom-up ontology, reflection cycles, semantic schema evolution, PN system, harness safety, SKILL methodology
- `docs` Documented Butler agent protocol: perpetual loop, six invariants, periodic triggers (N%11 discover / N%17 publish / N%29 reflect)
- `docs` Documented quality tier system (stub → basic → standard → featured → flagship) and W5 reflection protocol
- `docs` Recorded methodology lineage: shiji-kb (exploration) → three-body (refinement) → honglou (maturity) → memex (generalization)
