// LocalSettings.js — wiki 本地配置
// 模板位于 $MEMEX_ROOT/docs/dist/LocalSettings.js，复制到 docs/wiki/local/ 后修改。

export const wgSiteName = 'Wiki Name';

// ─── 插件启用策略 ────────────────────────────────────────────────────────────
// ⚠️  插件按 plugins.json 中的声明顺序加载，顺序影响依赖关系，不得随意调整。
// localConfig: no       → 无需配置文件，默认全部启用（地图插件除外）
// localConfig: optional → 已创建对应配置文件的启用，否则保持注释
// localConfig: required → 在 BIRTH 2-A 创建对应 .config.js 后加入
// 地图插件              → 需专项地理数据，保持注释（且依赖 semantic-block）
// core: true 的插件始终加载，此处列出仅供可见性参考
// ─────────────────────────────────────────────────────────────────────────────

export const wgEnabledPlugins = [
  // ── localConfig: required（在 BIRTH 2-A 创建配置文件后取消注释）───────────
  // 'i18n',           // 多语言（需 i18n.config.js）— BIRTH 2-A 创建后启用

  // ── localConfig: no（core，始终加载）──────────────────────────────────────
  'variable',         // 变量替换
  'recent',           // 最近更改
  'diff',             // 页面差异比较
  'browse',           // 词条浏览导航
  'sidebar',          // 侧边栏导航
  'bold-terms',       // 词条名加粗

  // ── localConfig: required（在 BIRTH 2-A 创建配置文件后取消注释）───────────
  // 'event-linkify',  // 事件链接（需 event-linkify.config.js）— 按需启用

  // ── localConfig: optional（按需启用，需先创建对应配置文件）────────────────
  'category',         // 分类系统（有合理默认值，可直接启用）
  // ── localConfig: no（core）
  'page-footer',      // 页面底部（类型标签 / 分类）
  // ── localConfig: optional
  'chapter',          // 章节导航（需 chapter.config.js）
  // ── localConfig: no（core）
  'toc',              // 目录
  'infobox',          // 信息框
  // ── localConfig: optional
  'hero',             // 首页 Hero 区块（需 hero.config.js）
  // ── localConfig: no（core）
  'search',           // 全文搜索
  'home',             // 首页展示

  // ── localConfig: no（非 core）─────────────────────────────────────────────
  'autolink',         // URL 自动转链接
  'pn-citation',      // 段落编号引注
  'footnote',         // 脚注

  // ── localConfig: optional（semantic-query 依赖 semantic-block，顺序不可调）
  // 'semantic-block', // 语义块（:::语法）— 按需启用
  // 'semantic-query', // 语义查询（依赖 semantic-block）— 按需启用

  // ── localConfig: no（非 core）
  'backlinks',        // 反向链接（引用此页）
  'sealso',           // 另见关联词条

  // ── 地图插件（依赖 semantic-block，需专项地理数据，通常保持注释）──────────
  // 'place-map',
  // 'route-map',      // 依赖 semantic-block
  // 'geomap',         // 依赖 semantic-block

  // ── localConfig: no（core / 非 core）──────────────────────────────────────
  'source-view',      // 源码查看
  'want-button',      // 待建词条按钮
  'math',             // 数学公式（KaTeX）
  'semantic-history', // 语义演化历史
  'page-marker',      // 页面标记（质量 / 状态）
  'math-array',       // 数学公式数组环境
  'anchor',           // 标题锚点链接
  'export',           // 页面导出
];

// 高级选项：强制禁用某个 core 插件时才需要。通常不用导出此项。
// export const wgDisabledPlugins = ['plugin-id'];
