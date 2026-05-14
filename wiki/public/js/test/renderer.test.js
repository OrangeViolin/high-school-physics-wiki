/**
 * renderer.js 测试
 *
 * 覆盖三个导出函数：
 *   - renderNotFound  — 同步，纯 DOM 操作
 *   - renderPage      — async，依赖 parseMarkdown + 多个 DOM 挂载步骤
 *   - renderHome      — async，两条渲染路径（全量重建 / 局部更新）
 *
 * parseMarkdown / util / hero / home 配置全部 mock，隔离 renderer 本身的逻辑。
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';

// ── 依赖 mock（声明必须在 import 被测模块之前）────────────────────────────

vi.mock('../util.js', () => ({
  escapeHtml:   s => String(s),
  TYPE_LABELS:  { person: '人物', concept: '概念', chapter: '章节' },
  QUALITY_BADGE: { premium: 'quality_premium', featured: 'quality_featured', standard: 'quality_standard', basic: 'quality_basic', stub: 'quality_stub' },
  hideSidebar:  vi.fn(),
}));

vi.mock('../parser.js', () => ({
  parseMarkdown: vi.fn(),
}));

// hero/home 配置：提供最小可用值，避免 buildHomeSections 抛错
vi.mock('../../local/config/hero.js', () => ({
  BOOK_META: [],
}));

vi.mock('../../local/config/home.js', () => ({
  PREFACE_IDS:   [],
  APPENDIX_IDS:  [],
  HOME_SECTIONS: [],
  SKIP_TYPES:    new Set(['chapter', 'overview', 'list']),
  DISCLAIMER:    '数据仅供参考',
}));

import { renderPage, renderHome, renderNotFound } from '../renderer.js';
import { parseMarkdown }                          from '../parser.js';
import { hideSidebar }                            from '../util.js';

// ── DOM 骨架 ──────────────────────────────────────────────────────────────

function setupDom() {
  document.body.innerHTML = `
    <div id="article"></div>
    <div id="infobox" hidden></div>
    <div id="status"></div>
    <div id="crumb"></div>
    <div id="src-info"></div>
    <div id="broken-info"></div>
    <div id="sidebar"></div>
    <nav class="topnav" style="height:56px"></nav>
  `;
}

// ── core 工厂 ─────────────────────────────────────────────────────────────

function makeCore(overrides = {}) {
  return {
    siteName:           'AI Wiki',
    hooks: {
      onBeforeRender: { run: vi.fn(v => Promise.resolve(v)) },
      onAfterRender:  { run: vi.fn(v => Promise.resolve(v)) },
    },
    renderInfobox:      null,
    renderSidebar:      null,
    stopHeroAnimation:  vi.fn(),
    startHeroAnimation: vi.fn(),
    buildHeroHtml:      vi.fn(() => ''),
    bindHomeSearch:     vi.fn(),
    fullRegistryReady:  null,
    registry:           { pages: {}, alias_index: {} },
    ...overrides,
  };
}

// ── 通用 setup ────────────────────────────────────────────────────────────

beforeEach(() => {
  setupDom();
  vi.clearAllMocks();
  // parseMarkdown 默认返回最小有效值
  parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>默认标题</h1>', broken: [] });
  // scrollTo 在 jsdom 中不存在，避免报错
  vi.spyOn(window, 'scrollTo').mockImplementation(() => {});
});

afterEach(() => {
  window.scrollTo.mockRestore?.();
  document.body.classList.remove('is-home');
});

// ══════════════════════════════════════════════════════════════════════════
// renderNotFound
// ══════════════════════════════════════════════════════════════════════════

describe('renderNotFound', () => {
  let core;
  beforeEach(() => { core = makeCore(); });

  it('article 中显示"页面不存在"', () => {
    renderNotFound(core, '不存在的页面');
    expect(document.getElementById('article').innerHTML).toContain('页面不存在');
  });

  it('article 中包含 target 名称', () => {
    renderNotFound(core, '某词条');
    expect(document.getElementById('article').innerHTML).toContain('某词条');
  });

  it('面包屑设为"未找到"', () => {
    renderNotFound(core, 'X');
    expect(document.getElementById('crumb').textContent).toBe('未找到');
  });

  it('document.title 含"未找到"和 siteName', () => {
    renderNotFound(core, 'X');
    expect(document.title).toBe('未找到 · AI Wiki');
  });

  it('清空 src-info 和 broken-info', () => {
    document.getElementById('src-info').textContent = '旧内容';
    document.getElementById('broken-info').textContent = '旧断链';
    renderNotFound(core, 'X');
    expect(document.getElementById('src-info').textContent).toBe('');
    expect(document.getElementById('broken-info').textContent).toBe('');
  });

  it('调用 hideSidebar', () => {
    renderNotFound(core, 'X');
    expect(hideSidebar).toHaveBeenCalled();
  });

  it('给 body 加 is-home class', () => {
    renderNotFound(core, 'X');
    expect(document.body.classList.contains('is-home')).toBe(true);
  });

  it('若 core.injectWantButton 存在，以 target 调用', () => {
    const injectWantButton = vi.fn();
    renderNotFound({ ...core, injectWantButton }, '某词条');
    expect(injectWantButton).toHaveBeenCalledWith('某词条');
  });

  it('若 core.injectWantButton 不存在，不抛错', () => {
    expect(() => renderNotFound(core, 'X')).not.toThrow();
  });
});

// ══════════════════════════════════════════════════════════════════════════
// renderPage
// ══════════════════════════════════════════════════════════════════════════

describe('renderPage', () => {
  let core;
  const pid  = '图灵';
  const meta = { label: '图灵', type: 'person', path: 'pages/图灵.md', quality: undefined };

  beforeEach(() => {
    core = makeCore();
    parseMarkdown.mockResolvedValue({ front: { label: '图灵', type: 'person' }, html: '<h1>图灵</h1><p>正文</p>', broken: [] });
  });

  // ── parseMarkdown 调用 ──────────────────────────────────────────────

  it('以正确参数调用 parseMarkdown', async () => {
    const mdText = '# 图灵\n正文';
    await renderPage(core, pid, meta, mdText);
    expect(parseMarkdown).toHaveBeenCalledWith(core, mdText, { pid, meta });
  });

  // ── article DOM ──────────────────────────────────────────────────────

  it('article.innerHTML 设为解析后的 html', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<p>解析结果</p>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.getElementById('article').innerHTML).toContain('解析结果');
  });

  it('article.dataset.type 取自 front.type', async () => {
    parseMarkdown.mockResolvedValue({ front: { type: 'concept' }, html: '<h1>X</h1>', broken: [] });
    await renderPage(core, pid, { ...meta, type: 'concept' }, '...');
    expect(document.getElementById('article').dataset.type).toBe('concept');
  });

  it('front.type 缺失时 dataset.type 为空字符串', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>X</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.getElementById('article').dataset.type).toBe('');
  });

  it('移除 body 的 is-home class', async () => {
    document.body.classList.add('is-home');
    await renderPage(core, pid, meta, '...');
    expect(document.body.classList.contains('is-home')).toBe(false);
  });

  // ── 面包屑与标题 ──────────────────────────────────────────────────────

  it('面包屑含类型标签和页面 label', async () => {
    parseMarkdown.mockResolvedValue({ front: { label: '艾伦·图灵', type: 'person' }, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    const crumb = document.getElementById('crumb').innerHTML;
    expect(crumb).toContain('人物');
    expect(crumb).toContain('艾伦·图灵');
  });

  it('document.title = label + siteName', async () => {
    parseMarkdown.mockResolvedValue({ front: { label: '图灵' }, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.title).toBe('图灵 · AI Wiki');
  });

  it('quality badge 写入面包屑（featured → 精品）', async () => {
    parseMarkdown.mockResolvedValue({ front: { label: 'X', quality: 'featured' }, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.getElementById('crumb').innerHTML).toContain('精品');
  });

  it('无 quality 时面包屑不含 badge', async () => {
    parseMarkdown.mockResolvedValue({ front: { label: 'X' }, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.getElementById('crumb').innerHTML).not.toContain('page-quality');
  });

  it('quality_score 写入面包屑', async () => {
    parseMarkdown.mockResolvedValue({ front: { label: 'X', quality_score: 42 }, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.getElementById('crumb').innerHTML).toContain('Q=42');
  });

  // ── h1 注入与 src-tab ─────────────────────────────────────────────────

  it('HTML 无 h1 时自动插入', async () => {
    parseMarkdown.mockResolvedValue({ front: { label: '无标题页' }, html: '<p>内容</p>', broken: [] });
    await renderPage(core, pid, { ...meta, label: '无标题页' }, '...');
    const h1 = document.getElementById('article').querySelector('h1');
    expect(h1).not.toBeNull();
    expect(h1.textContent).toContain('无标题页');
  });

  it('h1 上注入"查看源码"链接', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>标题</h1>', broken: [] });
    await renderPage(core, '某页面', meta, '...');
    const srcTab = document.getElementById('article').querySelector('.src-tab:not(.hist-tab)');
    expect(srcTab).not.toBeNull();
    expect(srcTab.getAttribute('href')).toContain('source=');
  });

  it('h1 上注入"修订历史"链接', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>标题</h1>', broken: [] });
    await renderPage(core, '某页面', meta, '...');
    const histTab = document.getElementById('article').querySelector('.hist-tab');
    expect(histTab).not.toBeNull();
    expect(histTab.getAttribute('href')).toContain('history=');
  });

  it('src-tab href 中的 pid 经过 encodeURIComponent', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, '中文页面', meta, '...');
    const srcTab = document.getElementById('article').querySelector('.src-tab');
    expect(srcTab.getAttribute('href')).toContain(encodeURIComponent('中文页面'));
  });

  // ── 状态栏 ────────────────────────────────────────────────────────────

  it('src-info 显示 meta.path 链接', async () => {
    await renderPage(core, pid, { ...meta, path: 'pages/图灵.md' }, '...');
    expect(document.getElementById('src-info').innerHTML).toContain('pages/图灵.md');
  });

  it('broken-info 显示去重后的断链', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>x</h1>', broken: ['链A', '链A', '链B'] });
    await renderPage(core, pid, meta, '...');
    const html = document.getElementById('broken-info').innerHTML;
    expect(html).toContain('断链 2');   // 去重后 2 个
    expect(html).toContain('链A');
    expect(html).toContain('链B');
  });

  it('无断链时清空 broken-info', async () => {
    document.getElementById('broken-info').textContent = '旧断链';
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>x</h1>', broken: [] });
    await renderPage(core, pid, meta, '...');
    expect(document.getElementById('broken-info').textContent).toBe('');
  });

  // ── 副作用 ────────────────────────────────────────────────────────────

  it('滚动到顶部', async () => {
    await renderPage(core, pid, meta, '...');
    expect(window.scrollTo).toHaveBeenCalledWith(0, 0);
  });

  it('dispatch wiki:pageRendered 自定义事件', async () => {
    const handler = vi.fn();
    document.addEventListener('wiki:pageRendered', handler);
    await renderPage(core, pid, meta, '...');
    document.removeEventListener('wiki:pageRendered', handler);
    expect(handler).toHaveBeenCalledTimes(1);
    expect(handler.mock.calls[0][0].detail).toMatchObject({ pid });
  });

  it('调用 core.stopHeroAnimation', async () => {
    await renderPage(core, pid, meta, '...');
    expect(core.stopHeroAnimation).toHaveBeenCalled();
  });

  // ── infobox ───────────────────────────────────────────────────────────

  it('renderInfobox 返回内容时显示 infobox', async () => {
    const renderInfobox = vi.fn().mockResolvedValue('<table>信息框</table>');
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>x</h1>', broken: [] });
    await renderPage({ ...core, renderInfobox }, pid, meta, '...');
    const ibEl = document.getElementById('infobox');
    expect(ibEl.hidden).toBe(false);
    expect(ibEl.innerHTML).toContain('信息框');
  });

  it('renderInfobox 返回 null 时隐藏 infobox', async () => {
    const renderInfobox = vi.fn().mockResolvedValue(null);
    document.getElementById('infobox').hidden = false;
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>x</h1>', broken: [] });
    await renderPage({ ...core, renderInfobox }, pid, meta, '...');
    expect(document.getElementById('infobox').hidden).toBe(true);
  });

  it('core.renderInfobox 不存在时 infobox 隐藏且不报错', async () => {
    parseMarkdown.mockResolvedValue({ front: {}, html: '<h1>x</h1>', broken: [] });
    document.getElementById('infobox').hidden = false;
    await expect(renderPage(core, pid, meta, '...')).resolves.not.toThrow();
    expect(document.getElementById('infobox').hidden).toBe(true);
  });

  it('core.renderSidebar 存在时被调用', async () => {
    const renderSidebar = vi.fn();
    parseMarkdown.mockResolvedValue({ front: { type: 'person' }, html: '<h1>x</h1>', broken: [] });
    await renderPage({ ...core, renderSidebar }, pid, meta, '...');
    expect(renderSidebar).toHaveBeenCalled();
  });
});

// ══════════════════════════════════════════════════════════════════════════
// renderHome
// ══════════════════════════════════════════════════════════════════════════

describe('renderHome', () => {
  let core;

  beforeEach(() => {
    core = makeCore();
    document.body.classList.remove('is-home');
    document.getElementById('article').innerHTML = '';
    vi.clearAllMocks();
    hideSidebar.mockImplementation(() => {});
  });

  // ── fullRegistryReady ─────────────────────────────────────────────────

  it('等待 core.fullRegistryReady 后才渲染', async () => {
    let resolve;
    core.fullRegistryReady = new Promise(r => { resolve = r; });

    const renderPromise = renderHome(core);
    // Promise 尚未 resolve → src-info 还未写入
    expect(document.getElementById('src-info').textContent).not.toBe('pages.json');

    resolve();
    await renderPromise;
    expect(document.getElementById('src-info').textContent).toBe('pages.json');
  });

  it('无 fullRegistryReady 时直接渲染', async () => {
    await expect(renderHome(core)).resolves.not.toThrow();
  });

  // ── 路径 B：全量重建（shell 未挂载）─────────────────────────────────

  it('路径B：给 body 加 is-home class', async () => {
    await renderHome(core);
    expect(document.body.classList.contains('is-home')).toBe(true);
  });

  it('路径B：面包屑设为"首页"', async () => {
    await renderHome(core);
    expect(document.getElementById('crumb').textContent).toBe('首页');
  });

  it('路径B：document.title 设为 siteName', async () => {
    await renderHome(core);
    expect(document.title).toBe('AI Wiki');
  });

  it('路径B：调用 hideSidebar', async () => {
    await renderHome(core);
    expect(hideSidebar).toHaveBeenCalled();
  });

  it('路径B：调用 core.startHeroAnimation', async () => {
    await renderHome(core);
    expect(core.startHeroAnimation).toHaveBeenCalled();
  });

  it('路径B：article 中写入 .wiki-home 结构', async () => {
    await renderHome(core);
    expect(document.getElementById('article').querySelector('.wiki-home')).not.toBeNull();
  });

  it('路径B：以 entityCount 调用 core.buildHeroHtml', async () => {
    core.registry.pages = {
      'PageA': { type: 'person' },
      'ChapA': { type: 'chapter' }, // SKIP_TYPES 中，不计入 entityCount
    };
    await renderHome(core);
    // entityCount = 1（只有 PageA）
    expect(core.buildHeroHtml).toHaveBeenCalledWith(1);
  });

  // ── 路径 A：局部更新（shell 已挂载）──────────────────────────────────

  function mountShell(article, heroCount = '0 个词条') {
    article.innerHTML = `
      <div class="wiki-home">
        <div class="home-hero">
          <span class="hero-count">${heroCount}</span>
        </div>
        <div class="home-body">旧内容</div>
      </div>`;
  }

  it('路径A：更新 hero-count 文本', async () => {
    const article = document.getElementById('article');
    mountShell(article, '旧数字');
    core.registry.pages = {
      'A': { type: 'person' },
      'B': { type: 'concept' },
      'C': { type: 'chapter' }, // 跳过
    };
    await renderHome(core);
    expect(document.querySelector('.hero-count').textContent).toBe('2 个词条');
  });

  it('路径A：刷新 home-body 内容', async () => {
    const article = document.getElementById('article');
    mountShell(article);
    await renderHome(core);
    // home-body 内容已替换，不含旧字符串
    expect(document.querySelector('.home-body').textContent).not.toContain('旧内容');
  });

  it('路径A：不调用 startHeroAnimation（动画保持连续）', async () => {
    const article = document.getElementById('article');
    mountShell(article);
    await renderHome(core);
    expect(core.startHeroAnimation).not.toHaveBeenCalled();
  });

  it('路径A：不调用 hideSidebar', async () => {
    const article = document.getElementById('article');
    mountShell(article);
    await renderHome(core);
    expect(hideSidebar).not.toHaveBeenCalled();
  });

  // ── 共同副作用 ────────────────────────────────────────────────────────

  it('src-info 设为"pages.json"', async () => {
    await renderHome(core);
    expect(document.getElementById('src-info').textContent).toBe('pages.json');
  });

  it('清空 broken-info', async () => {
    document.getElementById('broken-info').textContent = '旧断链';
    await renderHome(core);
    expect(document.getElementById('broken-info').textContent).toBe('');
  });

  it('调用 core.bindHomeSearch(core)', async () => {
    await renderHome(core);
    expect(core.bindHomeSearch).toHaveBeenCalledWith(core);
  });

  // ── entityCount / SKIP_TYPES ──────────────────────────────────────────

  it('SKIP_TYPES 中的页面类型不计入 entityCount', async () => {
    core.registry.pages = {
      'P1': { type: 'person' },
      'P2': { type: 'overview' },  // 跳过
      'P3': { type: 'list' },      // 跳过
      'P4': { type: 'chapter' },   // 跳过
    };
    await renderHome(core);
    // buildHeroHtml 以 entityCount 调用（路径B）
    expect(core.buildHeroHtml).toHaveBeenCalledWith(1);
  });

  it('空注册表时 entityCount = 0', async () => {
    await renderHome(core);
    expect(core.buildHeroHtml).toHaveBeenCalledWith(0);
  });
});
