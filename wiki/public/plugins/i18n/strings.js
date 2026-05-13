/**
 * i18n/strings.js — UI 字符串翻译表
 *
 * 新增语言：在 STRINGS 中增加对应语言代码的对象，并将语言代码加入 SUPPORTED_LANGS。
 * 新增字符串：在所有已有语言中同步添加对应翻译；漏掉的 key 降级显示中文（DEFAULT_LANG）。
 */

export const SUPPORTED_LANGS = ['zh', 'en'];
export const DEFAULT_LANG = 'zh';

export const STRINGS = {
  zh: {
    // ── 通用 ──────────────────────────────────────────────────────────────────
    loading:           '载入中…',
    not_found:         '未找到',
    error:             '加载失败',
    no_results:        '无匹配结果',
    copy_ok:           '✓ 已复制',

    // ── 导航 / topnav ─────────────────────────────────────────────────────────
    home:              '首页',
    all_pages:         '所有页面',
    special_pages:     '特殊页面',
    random:            '随机页面',
    recent:            '最近修订',
    about:             '关于',
    settings:          '设置',

    // ── 页面操作 ──────────────────────────────────────────────────────────────
    source:            '查看源码',
    history:           '修订历史',
    redirect_to:       '重定向至',

    // ── 质量标签 ──────────────────────────────────────────────────────────────
    quality_stub:      '存根',
    quality_basic:     '基础',
    quality_standard:  '标准',
    quality_featured:  '精品',

    // ── 侧边栏 / infobox ──────────────────────────────────────────────────────
    tags:              '标签',
    type:              '类型',
    see_also:          '参见',
    referenced_by:     '被以下页面引用',

    // ── 分类 / 浏览 ───────────────────────────────────────────────────────────
    filter_initial:    '按拼音首字母过滤',
    no_pages_in_cat:   '此分类下暂无页面。',
    type_filter:       '类型',
    tag_filter:        '标签',

    // ── 修订历史 ──────────────────────────────────────────────────────────────
    no_revisions:      '暂无修订记录。',
    latest_badge:      '最新',
    first_version:     '首个版本（无上一版），全部显示为新增',

    // ── 搜索 ──────────────────────────────────────────────────────────────────
    search_placeholder:      '搜索页面名称或别名…',
    search_placeholder_fts:  '全文检索…',
    fts_toggle:              '全文检索',

    // ── 特殊页面标题 ──────────────────────────────────────────────────────────
    special_all:        '所有页面',
    special_recent:     '最近修订记录',
    special_statistics: '统计 (Statistics)',
    special_plugins:    '已安装插件列表',
    special_settings:   '用户设置',
    special_sem_hist:   '语义历史',

    // ── 设置面板 ──────────────────────────────────────────────────────────────
    auto_wikilink:     '自动链接',
    lang_label:        '语言',
    lang_zh:           '中文',
    lang_en:           'English',

    // ── want-button ───────────────────────────────────────────────────────────
    want_button:       '⭐ 想要此页面',
    want_queued:       '✅ 已加入队列',
    want_failed:       '❌ 提交失败',

    // ── 地图 ──────────────────────────────────────────────────────────────────
    map_zoom:          '点击放大',
    no_coord:          '无可用坐标数据',
  },

  en: {
    // ── 通用 ──────────────────────────────────────────────────────────────────
    loading:           'Loading…',
    not_found:         'Not Found',
    error:             'Load failed',
    no_results:        'No results',
    copy_ok:           '✓ Copied',

    // ── 导航 / topnav ─────────────────────────────────────────────────────────
    home:              'Home',
    all_pages:         'All Pages',
    special_pages:     'Special Pages',
    random:            'Random Page',
    recent:            'Recent Changes',
    about:             'About',
    settings:          'Settings',

    // ── 页面操作 ──────────────────────────────────────────────────────────────
    source:            'View Source',
    history:           'History',
    redirect_to:       'Redirect to',

    // ── 质量标签 ──────────────────────────────────────────────────────────────
    quality_stub:      'Stub',
    quality_basic:     'Basic',
    quality_standard:  'Standard',
    quality_featured:  'Featured',

    // ── 侧边栏 / infobox ──────────────────────────────────────────────────────
    tags:              'Tags',
    type:              'Type',
    see_also:          'See Also',
    referenced_by:     'Referenced by',

    // ── 分类 / 浏览 ───────────────────────────────────────────────────────────
    filter_initial:    'Filter by first letter',
    no_pages_in_cat:   'No pages in this category.',
    type_filter:       'Type',
    tag_filter:        'Tag',

    // ── 修订历史 ──────────────────────────────────────────────────────────────
    no_revisions:      'No revision history.',
    latest_badge:      'Latest',
    first_version:     'First version (no previous), all shown as added',

    // ── 搜索 ──────────────────────────────────────────────────────────────────
    search_placeholder:      'Search pages or aliases…',
    search_placeholder_fts:  'Full-text search…',
    fts_toggle:              'Full-text search',

    // ── 特殊页面标题 ──────────────────────────────────────────────────────────
    special_all:        'All Pages',
    special_recent:     'Recent Changes',
    special_statistics: 'Statistics',
    special_plugins:    'Installed Plugins',
    special_settings:   'User Settings',
    special_sem_hist:   'Semantic History',

    // ── 设置面板 ──────────────────────────────────────────────────────────────
    auto_wikilink:     'Auto-wikilink',
    lang_label:        'Language',
    lang_zh:           '中文',
    lang_en:           'English',

    // ── want-button ───────────────────────────────────────────────────────────
    want_button:       '⭐ Want this page',
    want_queued:       '✅ Added to queue',
    want_failed:       '❌ Submission failed',

    // ── 地图 ──────────────────────────────────────────────────────────────────
    map_zoom:          'Click to enlarge',
    no_coord:          'No coordinate data available',
  },
};
