// LocalSettings.js — wiki 本地配置
// 模板位于 $MEMEX_ROOT/docs/dist/LocalSettings.js，复制到 docs/wiki/local/ 后修改。

export const wgSiteName = 'Wiki Name';

// ─── 插件启用策略 ────────────────────────────────────────────────────────────
// localConfig: no   → 无需配置文件，默认全部启用（见下方列表）
// localConfig: optional → 已创建对应配置文件的启用，否则保持注释
// localConfig: required → 在 BIRTH 2-A 创建对应 .config.js 后逐一启用
// 地图插件（place-map / route-map / geomap）→ 需专项地理数据，保持注释
// core: true 的插件始终加载，此处列出仅供可见性参考，无需也不影响
// ─────────────────────────────────────────────────────────────────────────────

export const wgEnabledPlugins = [
  // ── localConfig: no（无需配置，全部默认启用）──────────────────────────────
  'anchor',           // 标题锚点链接
  'autolink',         // URL 自动转链接
  'backlinks',        // 反向链接（引用此页）
  'bold-terms',       // 词条名加粗
  'browse',           // 词条浏览导航
  'diff',             // 页面差异比较
  'export',           // 页面导出
  'footnote',         // 脚注
  'home',             // 首页展示
  'infobox',          // 信息框
  'math',             // 数学公式（KaTeX）
  'math-array',       // 数学公式数组环境
  'page-footer',      // 页面底部（类型标签 / 分类）
  'page-marker',      // 页面标记（质量 / 状态）
  'pn-citation',      // 段落编号引注
  'recent',           // 最近更改
  'search',           // 全文搜索
  'sealso',           // 另见关联词条
  'semantic-history', // 语义演化历史
  'sidebar',          // 侧边栏导航
  'source-view',      // 源码查看
  'toc',              // 目录
  'variable',         // 变量替换
  'want-button',      // 待建词条按钮

  // ── localConfig: optional（按需启用，需先创建对应配置文件）────────────────
  'category',         // 分类系统（需 category.config.js 或使用默认值）
  'chapter',          // 章节导航（需 chapter.config.js）
  'hero',             // 首页 Hero 区块（需 hero.config.js）
  // 'semantic-block',// 语义块（:::语法）— 按需启用
  // 'semantic-query',// 语义查询 — 按需启用

  // ── localConfig: required（在 BIRTH 2-A 创建配置文件后取消注释）───────────
  // 'i18n',          // 多语言（需 i18n.config.js）— BIRTH 2-A 创建后启用
  // 'event-linkify', // 事件链接（需 event-linkify.config.js）— 按需启用

  // ── 地图插件（需专项地理数据，通常保持注释）──────────────────────────────
  // 'place-map',
  // 'route-map',
  // 'geomap',
];

// 高级选项：强制禁用某个 core 插件时才需要。通常不用导出此项。
// export const wgDisabledPlugins = ['plugin-id'];
