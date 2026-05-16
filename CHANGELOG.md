# Changelog

All notable changes to Memex are documented here.

Format: `YYYY-MM-DD | type | description`
Types: `init` `feat` `fix` `refactor` `docs` `skill` `harness` `meta`

---

## 2026-05-16

- `feat` line-hash v2 history 引入 memex 插件系统（RFC-tongjian-0001）：新建 `plugins/recent/line-resolver.js`，提供 hashBucket / resolveLineHash / applyDelta / reconstructContentV2
- `feat` plugins/recent、plugins/diff 支持 v0/v2 双格式自动检测；renderHistory 新增 `data-rev`/`data-summary` 属性及 `wiki:historyRendered` 事件 dispatch
- `fix` plugins/semantic-history：修复 `parseChangeType` 错误动态 import bug，badge 注入现在正常工作
- `feat` record_revision.py 默认格式改为 v2 line-hash；新增 `--public` 参数支持外部 wiki；`--line-index-dir` 默认为 `<public>/line_index`
- `feat` 新建 `wiki/scripts/build_line_index.py`：全量重建 992 桶 line_index（从 tongjian 移植）
- `feat` aima wiki 启用 v2 history：38 页初始快照 + 966 桶 line_index
- `docs` RFC 规范新增插件测试用例要求：插件 RFC 必填 `## Test case`，ADM2 须真实实例验证，ADM3 须核实
- `docs` plugins/recent README 补充 v2 格式说明；plugins/diff 新建 README；plugins/semantic-history README 更新数据源说明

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
- `docs` CONSTITUTION.md 补充：pn/event_ids 独立规则（1.5）、`:::` 块空行规则（3.3）、单字禁链+消歧义后缀表（4.5）、五类链接禁忌（4.6）、历史人物必链（4.7）、frontmatter 页面类型总表/YAML 引号规则/项目特定字段（5.1-5.5）
- `feat` 新增原子动作 IMG9-historical-map（历史地图裁切）+ QUO20-entity-citation-search（实体标注引文检索），移植对应脚本到 scripts/atomic/
- `feat` 创建 templates/settings.json 作为新 wiki 权限模板
- `feat` 记忆系统：汇总各 wiki memory 文件 → memex memory（multi_wiki_architecture + memory_sources）
- `fix` 原子动作统计从 278 → 280，classical-chinese 从 62 → 64

## 2026-05-06

- `init` Project scaffolded: README.md establishing core framework derived from three-body, shiji-kb, honglou wikis
- `docs` Defined six design principles: bottom-up ontology, reflection cycles, semantic schema evolution, PN system, harness safety, SKILL methodology
- `docs` Documented Butler agent protocol: perpetual loop, six invariants, periodic triggers (N%11 discover / N%17 publish / N%29 reflect)
- `docs` Documented quality tier system (stub → basic → standard → featured → flagship) and W5 reflection protocol
- `docs` Recorded methodology lineage: shiji-kb (exploration) → three-body (refinement) → honglou (maturity) → memex (generalization)
