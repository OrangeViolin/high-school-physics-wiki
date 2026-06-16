# RFC-memex-0048: 首页 section 内建「展开/收起」能力，下沉服务层补丁

- **Status**: proposed
- **Date**: 2026-06-16
- **Issue**: https://github.com/baojie/memex/issues/289
- **Source wiki**: memex-server
- **Target**: wiki/public/plugins/home/index.js, wiki/public/plugins/home/（配套 CSS）

---

## Problem

引擎首页插件 `plugins/home/index.js` 在渲染每个 `HOME_SECTIONS` 区块时，用 `pool.slice(0, sec.limit ?? 10)`（index.js:92）对条目做硬截断（concept 8 / person 6 之类）。超出 limit 的条目在首页无法就地查看，只能通过 section 标题跳转 `Special:AllPages?type=X` 整页浏览。

在内容丰富的 wiki 上，这导致首页隐藏了绝大多数已建词条，用户感知不到 wiki 的真实体量，也缺少一个轻量的"看更多"入口。

服务层（memex-server）已为此实现了一个客户端补丁 `web/static/wiki_patch/home_more.{js,css}`，由 `preview_artifacts.py` 注入每个 wiki 的 `docs/wiki/index.html`：它在首页渲染后读取 `pages.json`，按 section 类型统计实际合格条目数，复用引擎自身的 card markup 在区块尾部追加「展开剩余 N 个 / 收起」内联开关。补丁自包含、幂等、无依赖，且在首页结构缺失或 pages.json 读取失败时静默降级为 no-op。

该补丁已在服务层验证可用，但本质上是在引擎之外打补丁，存在两个问题：

1. 每个 wiki 通过服务层注入，引擎自身用户（直接 `wiki.sh` 预览、静态部署）享受不到。
2. 补丁需要镜像引擎的 card markup、quality 排序、eligibility 规则（见 home_more.js 的 `cardHtml`/`scoreOf`/`eligible`），与引擎逻辑重复，引擎一旦改动 markup 就会漂移。

## Root cause

「展开/收起」是首页渲染的固有能力，却被实现在引擎之外的服务层补丁里。引擎 home 插件只暴露截断后的前 N 项，没有就地展开剩余条目的机制；服务层只能在客户端事后补救，并被迫复制引擎的渲染细节。

## Proposed change

**采纳「home 插件原生内建」方案**：将「展开/收起」能力直接做进 `plugins/home/index.js`，作为引擎默认行为，所有 wiki（含直接预览与静态部署）自动获得，服务层补丁随后可下线。

要点：

1. **渲染时生成开关**：在 `buildHomeSections` / section 渲染处，除前 `limit` 项外保留该 section 类型下的全部合格条目（或其计数），在区块尾部输出「展开剩余 N 个 / 收起」按钮。
2. **复用现有 markup**：展开项直接调用引擎自身的 featured-card 渲染函数，无需另写 `cardHtml`——这是相对服务层补丁的核心优势，杜绝 markup 漂移。
3. **复用现有 eligibility / 排序**：展开池沿用 `buildHomeSections` 已有的 `scoreOf` 与 `SKIP_TYPES`/stub 过滤，保证展开内容与首页其余部分口径一致。
4. **交互细节**：幂等、支持 `aria-expanded`、收起时滚回 section 头、遵守 `prefers-reduced-motion`（服务层补丁的这些行为可作为参考实现直接移植）。
5. **配套样式**：把 `home_more.css` 的按钮/淡入样式并入 home 插件的样式来源，使用引擎 design token（`--accent`/`--rule` 等）并提供保守 fallback。

实现可直接参考服务层补丁 `memex-server/src/memex/web/static/wiki_patch/home_more.{js,css}`，落地后删除该补丁及 `preview_artifacts.py` 中对应注入逻辑。

**待补充**：是否需要一个 local config 开关（如 `section.expandable` 或全局 `homeExpand`）让个别 wiki 关闭展开——本 RFC 倾向默认全局开启，如维护者认为应保守可在实现时增加开关。
