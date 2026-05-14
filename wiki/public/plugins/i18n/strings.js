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
    quality_premium:   '旗舰',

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

    // ── 页面状态 ──────────────────────────────────────────────────────────────
    page_not_found:     '页面不存在',
    page_not_found_msg: '未找到页面 %s。',
    back_to_home:       '回到首页',
    broken_links:       '断链',
    source_file:        '源文件',
    route_error:        '路由错误',

    // ── special 页面标签（Special:All 列表用）────────────────────────────────
    sp_recent:          '最近修订',
    sp_all_pages:       '所有页面',
    sp_statistics:      '统计',
    sp_settings:        '设置',
    sp_plugins:         '插件列表',
    sp_all:             '所有特殊页面',
    sp_random:          '随机页',
    sp_variables:       '模板变量',
    sp_sem_hist:        '语义历史',

    // ── 统计页 ────────────────────────────────────────────────────────────────
    stat_current_k:        '当前 K 值',
    stat_total_pages:      '总页数',
    stat_premium_pages:    '旗舰页',
    stat_link_hit_rate:    '链接命中率',
    stat_k_chart:          'K 值增长曲线',
    stat_premium_chart:    '旗舰页增长',
    stat_quality_time:     '质量分布随时间变化',
    stat_quality_current:  '当前质量分布',
    stat_top10:            'Top 10 页面',

    // ── 插件列表页 ────────────────────────────────────────────────────────────
    plugin_core_title:    '核心插件',
    plugin_core_badge:    '🔒 核心',
    plugin_enabled_badge: '✅ 已启用',
    plugin_optional_title:'可选插件',
    plugin_col_plugin:    '插件',
    plugin_col_id:        'ID',
    plugin_col_status:    '状态',
    plugin_col_desc:      '说明',

    // ── Special:All 列表头 ────────────────────────────────────────────────────
    sp_col_id:            '页面 ID',
    sp_col_title:         '标题',
    sp_col_desc:          '说明',

    // ── Settings 页 ───────────────────────────────────────────────────────────
    settings_note:        '所有插件默认启用，无需手动配置。',
    settings_special:     '特殊页面',

    // ── 首页 ──────────────────────────────────────────────────────────────────
    home_more_recent:     '更多修订记录 →',
    home_random:          '随机词条 →',

    // ── 修订历史列表列头 ──────────────────────────────────────────────────────
    rc_col_time:          '时间',
    rc_col_page:          '页面',
    rc_col_author:        '作者',
    rc_col_size:          '大小',
    rc_col_summary:       '摘要',
    rc_col_revision:      '修订',
    rc_col_changes:       '变化',
    rc_col_lines:         '行数',
    rc_back_home:         '← 首页',
    rc_prev_page:         '← 上一页',
    rc_next_page:         '下一页 →',
    rc_hist_badge:        '修订历史',
    rc_back_to_page:      '← 返回阅读页',
    rv_hist_version:      '历史版本',
    rv_current:           '→ 当前版本',
    rv_all_revisions:     '→ 全部修订',
    rv_diff_prev:         '→ vs 上版 diff',

    // ── Infobox 固定字段标签 ──────────────────────────────────────────────────
    ib_canonical_name:    '规范名',
    ib_birth_ce:          '生',
    ib_death_ce:          '卒',

    // ── 源码查看 ──────────────────────────────────────────────────────────────
    source_badge:         '源码',

    // ── diff 视图 ─────────────────────────────────────────────────────────────
    diff_title:           '版本差异',
    diff_all_revisions:   '全部修订',
    diff_view_rev:        '查看该版',
    diff_cur_rev:         '本版',
    diff_prev_rev:        '上版',
    diff_first_version:   '首个版本（无上版），全部显示为新增',
    diff_no_summary:      '（无）',

    // ── browse ────────────────────────────────────────────────────────────────
    browse_all_types:       '全部类型',
    browse_all_volumes:     '全部书册',
    browse_quality:         '内容质量',

    // ── search ────────────────────────────────────────────────────────────────
    search_no_match:        '没有匹配',
    search_no_fts_match:    '原文中没有匹配',
    search_view_all:        '查看全部结果 →',
    chap_preface:           '前言',
    chap_first:             '已是第一章',
    chap_last:              '已是最后一章',

    // ── semantic-history ─────────────────────────────────────────────────────
    sh_major:               '重大',
    sh_minor:               '轻微',
    sh_no_results:          '无匹配修订。',
    sh_prev_page:           '← 上页',
    sh_next_page:           '下页 →',
    sh_all_types:           '所有类型',
    sh_all_authors:         '所有作者',
    sh_all_changes:         '所有变更类型',
    sh_any_scale:           '任意规模',
    sh_filter:              '过滤',
    sh_reset:               '重置',
    sh_col_page:            '页面',
    sh_col_change:          '变更类型',
    sh_col_delta:           '大小变化',

    // ── statistics empty states ───────────────────────────────────────────────
    stat_no_data:           '（暂无历史数据）',
    stat_no_premium_data:   '（暂无旗舰页历史数据）',

    // ── backlinks / misc ──────────────────────────────────────────────────────
    bl_other:               '其他',
    bool_yes:               '是',
    bool_no:                '否',
    seealso_see:            '📖 详细参见',
    collapse:               '折叠',
    expand:                 '展开',
    map_missing_coords:     '坐标缺失',

    // ── 目录 / 首字过滤 ───────────────────────────────────────────────────────
    toc_title:            '章节目录',
    firstchar_all:        '全',

    // ── want-button ───────────────────────────────────────────────────────────
    want_submitting:      '提交中…',
    want_exists:          '已在队列中',
    want_title:           '标记此页面待改进',

    // ── 模板变量页 ────────────────────────────────────────────────────────────
    var_col_name:         '变量名',
    var_col_value:        '当前值',
    var_col_source:       '来源',
    var_page_level:       '（页面级）',
    var_eval_failed:      '（求值失败）',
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
    quality_premium:   'Premium',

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

    // ── page state ────────────────────────────────────────────────────────────
    page_not_found:     'Page Not Found',
    page_not_found_msg: 'Page %s not found.',
    back_to_home:       'Back to Home',
    broken_links:       'Broken links',
    source_file:        'Source file',
    route_error:        'Routing error',

    // ── special page labels ───────────────────────────────────────────────────
    sp_recent:          'Recent Changes',
    sp_all_pages:       'All Pages',
    sp_statistics:      'Statistics',
    sp_settings:        'Settings',
    sp_plugins:         'Installed Plugins',
    sp_all:             'All Special Pages',
    sp_random:          'Random Page',
    sp_variables:       'Template Variables',
    sp_sem_hist:        'Semantic History',

    // ── statistics page ───────────────────────────────────────────────────────
    stat_current_k:        'Current K Score',
    stat_total_pages:      'Total Pages',
    stat_premium_pages:    'Premium Pages',
    stat_link_hit_rate:    'Link Hit Rate',
    stat_k_chart:          'K Score Growth',
    stat_premium_chart:    'Premium Page Growth',
    stat_quality_time:     'Quality Distribution Over Time',
    stat_quality_current:  'Current Quality Distribution',
    stat_top10:            'Top 10 Pages',

    // ── plugins page ──────────────────────────────────────────────────────────
    plugin_core_title:    'Core Plugins',
    plugin_core_badge:    '🔒 Core',
    plugin_enabled_badge: '✅ Enabled',
    plugin_optional_title:'Optional Plugins',
    plugin_col_plugin:    'Plugin',
    plugin_col_id:        'ID',
    plugin_col_status:    'Status',
    plugin_col_desc:      'Description',

    // ── Special:All columns ───────────────────────────────────────────────────
    sp_col_id:            'Page ID',
    sp_col_title:         'Title',
    sp_col_desc:          'Description',

    // ── Settings page ─────────────────────────────────────────────────────────
    settings_note:        'All plugins are enabled by default.',
    settings_special:     'Special Pages',

    // ── Home page ─────────────────────────────────────────────────────────────
    home_more_recent:     'More recent changes →',
    home_random:          'Random entry →',

    // ── Revision history column headers ──────────────────────────────────────
    rc_col_time:          'Time',
    rc_col_page:          'Page',
    rc_col_author:        'Author',
    rc_col_size:          'Size',
    rc_col_summary:       'Summary',
    rc_col_revision:      'Revision',
    rc_col_changes:       'Changes',
    rc_col_lines:         'Lines',
    rc_back_home:         '← Home',
    rc_prev_page:         '← Prev',
    rc_next_page:         'Next →',
    rc_hist_badge:        'Revision History',
    rc_back_to_page:      '← Back to article',
    rv_hist_version:      'Historical version',
    rv_current:           '→ Current version',
    rv_all_revisions:     '→ All revisions',
    rv_diff_prev:         '→ diff vs prev',

    // ── Infobox fixed field labels ────────────────────────────────────────────
    ib_canonical_name:    'Canonical Name',
    ib_birth_ce:          'Born',
    ib_death_ce:          'Died',

    // ── Source view ───────────────────────────────────────────────────────────
    source_badge:         'Source',

    // ── diff view ─────────────────────────────────────────────────────────────
    diff_title:           'Diff',
    diff_all_revisions:   'All revisions',
    diff_view_rev:        'View revision',
    diff_cur_rev:         'Current',
    diff_prev_rev:        'Parent',
    diff_first_version:   'First version (no parent), all shown as added',
    diff_no_summary:      '(none)',

    // ── browse ────────────────────────────────────────────────────────────────
    browse_all_types:       'All types',
    browse_all_volumes:     'All volumes',
    browse_quality:         'Quality',

    // ── search ────────────────────────────────────────────────────────────────
    search_no_match:        'No match',
    search_no_fts_match:    'No match in source',
    search_view_all:        'View all results →',
    chap_preface:           'Preface',
    chap_first:             'First chapter',
    chap_last:              'Last chapter',

    // ── semantic-history ─────────────────────────────────────────────────────
    sh_major:               'Major',
    sh_minor:               'Minor',
    sh_no_results:          'No matching revisions.',
    sh_prev_page:           '← Prev',
    sh_next_page:           'Next →',
    sh_all_types:           'All types',
    sh_all_authors:         'All authors',
    sh_all_changes:         'All change types',
    sh_any_scale:           'Any scale',
    sh_filter:              'Filter',
    sh_reset:               'Reset',
    sh_col_page:            'Page',
    sh_col_change:          'Change Type',
    sh_col_delta:           'Size Change',

    // ── statistics empty states ───────────────────────────────────────────────
    stat_no_data:           'No historical data yet',
    stat_no_premium_data:   'No premium page history yet',

    // ── backlinks / misc ──────────────────────────────────────────────────────
    bl_other:               'Other',
    bool_yes:               'Yes',
    bool_no:                'No',
    seealso_see:            '📖 See also',
    collapse:               'Collapse',
    expand:                 'Expand',
    map_missing_coords:     'Missing coordinates',

    // ── TOC / first-char filter ───────────────────────────────────────────────
    toc_title:            'Contents',
    firstchar_all:        'All',

    // ── want-button ───────────────────────────────────────────────────────────
    want_submitting:      'Submitting…',
    want_exists:          'Already queued',
    want_title:           'Mark for improvement',

    // ── template variables page ───────────────────────────────────────────────
    var_col_name:         'Variable',
    var_col_value:        'Value',
    var_col_source:       'Source',
    var_page_level:       '(page-level)',
    var_eval_failed:      '(failed)',
  },
};
