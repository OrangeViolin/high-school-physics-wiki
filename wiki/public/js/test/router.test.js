/**
 * router.js 集成测试
 *
 * 策略：mock 所有外部依赖，通过 setupRouter + hashchange 事件驱动路由，
 * 断言各场景下正确的渲染函数被调用。
 *
 * 注意：resolvePageId 在每次路由中被调用两次——
 *   1. anchor vs page 判断（router.js 锚点检测块）
 *   2. 主路由 resolve
 * 所以凡需要精确控制返回值的测试，均使用 mockImplementation 按参数分派，
 * 而非 mockReturnValueOnce（调用顺序敏感，容易因消耗次序不同而出错）。
 */
import { describe, it, expect, vi, beforeAll, beforeEach, afterEach } from 'vitest';

// ── 依赖 mock（必须在 import router 之前声明）─────────────────────────────

vi.mock('../registry.js', () => ({
  resolvePageId: vi.fn(),
}));

vi.mock('../renderer.js', () => ({
  renderPage:     vi.fn().mockResolvedValue(undefined),
  renderHome:     vi.fn(),
  renderNotFound: vi.fn(),
}));

vi.mock('../special.js', () => ({
  renderSpecialSettings:   vi.fn(),
  renderSpecialPlugins:    vi.fn(),
  renderSpecialAll:        vi.fn(),
  renderSpecialStatistics: vi.fn(),
}));

vi.mock('../util.js', () => ({
  setStatus:  vi.fn(),
  showFatal:  vi.fn(),
  escapeHtml: s => String(s),
}));

import { setupRouter }                                    from '../router.js';
import { resolvePageId }                                  from '../registry.js';
import { renderPage, renderHome, renderNotFound }         from '../renderer.js';
import {
  renderSpecialSettings, renderSpecialPlugins,
  renderSpecialAll, renderSpecialStatistics,
} from '../special.js';
import { setStatus, showFatal }                           from '../util.js';

// ── DOM 骨架 ──────────────────────────────────────────────────────────────

function setupDom() {
  document.body.innerHTML = `
    <div id="article"></div>
    <div id="status"></div>
    <div id="crumb"></div>
    <div id="src-info"></div>
    <div id="broken-info"></div>
    <nav class="topnav" style="height:56px"></nav>
  `;
}

// ── 辅助：core 对象 ───────────────────────────────────────────────────────

function makeCore(overrides = {}) {
  return {
    registry: { pages: {}, alias_index: {} },
    hooks: { onRoute: { run: vi.fn().mockResolvedValue(undefined) } },
    specialPages: [],
    renderCategory:     vi.fn(),
    renderHistory:      vi.fn().mockResolvedValue(undefined),
    renderDiff:         vi.fn().mockResolvedValue(undefined),
    renderRevision:     vi.fn().mockResolvedValue(undefined),
    renderSource:       vi.fn().mockResolvedValue(undefined),
    renderAllPagesList: vi.fn(),
    ...overrides,
  };
}

// ── 辅助：触发导航并等待异步完成 ─────────────────────────────────────────

/**
 * 修改 hash 并触发 hashchange，然后连续 flush microtask 队列。
 * 多次 await 是为了穿透嵌套的 async/await 链（fetch→text→render）。
 */
async function navigate(hash) {
  location.hash = hash;
  window.dispatchEvent(new HashChangeEvent('hashchange'));
  for (let i = 0; i < 6; i++) await Promise.resolve();
}

/** 构造成功的 fetch mock，返回指定 markdown 文本 */
function mockFetch(mdText, status = 200) {
  global.fetch = vi.fn().mockResolvedValue({
    ok: status >= 200 && status < 300,
    status,
    text: () => Promise.resolve(mdText),
  });
}

// ── 测试套件 ─────────────────────────────────────────────────────────────

describe('router.js', () => {
  let core;

  beforeAll(() => {
    setupDom();
    core = makeCore();
    // 注册一次 hashchange 监听器（setupRouter 的副作用）
    setupRouter(core);
  });

  beforeEach(async () => {
    vi.clearAllMocks();
    // clearAllMocks 不重置 mockImplementation，需显式恢复默认值
    core.hooks.onRoute.run.mockResolvedValue(undefined);
    core.renderHistory.mockResolvedValue(undefined);
    core.renderDiff.mockResolvedValue(undefined);
    core.renderRevision.mockResolvedValue(undefined);
    core.renderSource.mockResolvedValue(undefined);
    renderPage.mockResolvedValue(undefined);
    core.specialPages = [];
    setupDom();
  });

  afterEach(() => {
    location.hash = '';
  });

  // ── 首页 ─────────────────────────────────────────────────────────────

  describe('空 hash → 首页', () => {
    it('调用 renderHome', async () => {
      await navigate('');
      expect(renderHome).toHaveBeenCalledWith(core);
    });

    it('setStatus 最终被清空', async () => {
      await navigate('');
      expect(setStatus).toHaveBeenLastCalledWith('');
    });
  });

  // ── 查询参数路由（#?…） ───────────────────────────────────────────────

  describe('#?type= → renderCategory', () => {
    it('调用 core.renderCategory 并传入 type', async () => {
      await navigate('?type=person');
      expect(core.renderCategory).toHaveBeenCalledWith(core, 'type', 'person');
    });
  });

  describe('#?tag= → renderCategory', () => {
    it('调用 core.renderCategory 并传入 tag', async () => {
      await navigate('?tag=ml');
      expect(core.renderCategory).toHaveBeenCalledWith(core, 'tag', 'ml');
    });
  });

  describe('#?all → 重定向 Special:AllPages', () => {
    it('location.hash 被设为 Special:AllPages', async () => {
      await navigate('?all');
      expect(decodeURIComponent(location.hash.slice(1))).toBe('Special:AllPages');
    });
  });

  describe('#?recent → 重定向 Special:Recent', () => {
    it('无 page 参数时默认 page=1', async () => {
      await navigate('?recent');
      expect(location.hash).toContain('Special%3ARecent');
      expect(location.hash).toContain('page=1');
    });

    it('携带 page 参数时保留', async () => {
      await navigate('?recent&page=3');
      expect(location.hash).toContain('page=3');
    });
  });

  describe('#?history=<page>', () => {
    it('调用 core.renderHistory', async () => {
      await navigate('?history=foo');
      expect(core.renderHistory).toHaveBeenCalledWith(core, 'foo');
    });

    it('renderHistory 抛错时调用 showFatal', async () => {
      core.renderHistory.mockRejectedValueOnce(new Error('net'));
      await navigate('?history=bad');
      expect(showFatal).toHaveBeenCalledWith(expect.stringContaining('bad'));
    });
  });

  describe('#?diff=<page>&rev=<id>', () => {
    it('调用 core.renderDiff', async () => {
      await navigate('?diff=foo&rev=abc123');
      expect(core.renderDiff).toHaveBeenCalledWith(core, 'foo', 'abc123');
    });

    it('renderDiff 抛错时调用 showFatal', async () => {
      core.renderDiff.mockRejectedValueOnce(new Error('fail'));
      await navigate('?diff=foo&rev=x');
      expect(showFatal).toHaveBeenCalledWith(expect.stringContaining('foo'));
    });
  });

  describe('#?revision=<page>&rev=<id>', () => {
    it('调用 core.renderRevision', async () => {
      await navigate('?revision=bar&rev=r99');
      expect(core.renderRevision).toHaveBeenCalledWith(core, 'bar', 'r99');
    });
  });

  describe('#?source=<page>', () => {
    it('页面存在时调用 core.renderSource', async () => {
      const meta = { label: '深度学习', path: 'pages/深度学习.md' };
      resolvePageId.mockReturnValue(['深度学习', meta]);
      await navigate('?source=深度学习');
      expect(core.renderSource).toHaveBeenCalledWith(core, '深度学习', meta);
    });

    it('页面不存在时调用 renderNotFound', async () => {
      resolvePageId.mockReturnValue(null);
      await navigate('?source=未知页');
      expect(renderNotFound).toHaveBeenCalledWith(core, '未知页');
    });
  });

  // ── Special 页路由 ────────────────────────────────────────────────────

  describe('Special:Settings', () => {
    it('调用 renderSpecialSettings', async () => {
      await navigate(encodeURIComponent('Special:Settings'));
      expect(renderSpecialSettings).toHaveBeenCalledWith(core);
    });
  });

  describe('Special:Plugins', () => {
    it('调用 renderSpecialPlugins', async () => {
      await navigate(encodeURIComponent('Special:Plugins'));
      expect(renderSpecialPlugins).toHaveBeenCalledWith(core);
    });
  });

  describe('Special:All', () => {
    it('调用 renderSpecialAll', async () => {
      await navigate(encodeURIComponent('Special:All'));
      expect(renderSpecialAll).toHaveBeenCalledWith(core);
    });
  });

  describe('Special:Statistics', () => {
    it('调用 renderSpecialStatistics', async () => {
      await navigate(encodeURIComponent('Special:Statistics'));
      expect(renderSpecialStatistics).toHaveBeenCalledWith(core);
    });
  });

  describe('Special:知识量（统计页别名）', () => {
    it('调用 renderSpecialStatistics', async () => {
      await navigate(encodeURIComponent('Special:知识量'));
      expect(renderSpecialStatistics).toHaveBeenCalledWith(core);
    });
  });

  describe('Special:Random', () => {
    it('从非 chapter、非 Special 页中随机选一个并重定向', async () => {
      core.registry.pages = {
        'PageA':         { type: 'person' },
        'PageB':         { type: 'chapter' },         // 应被排除
        'Special:Recent': { type: 'special' },         // 应被排除
      };
      await navigate(encodeURIComponent('Special:Random'));
      const target = decodeURIComponent(location.hash.slice(1));
      expect(target).toBe('PageA');
    });
  });

  describe('动态注册 Special 页（插件）', () => {
    it('调用 dynPage.render 并传 URLSearchParams', async () => {
      const render = vi.fn().mockResolvedValue(undefined);
      core.specialPages = [{ id: 'Special:MyPlugin', render }];
      await navigate(encodeURIComponent('Special:MyPlugin') + '?foo=bar');
      expect(render).toHaveBeenCalledWith(core, expect.any(URLSearchParams));
      const [, params] = render.mock.calls[0];
      expect(params.get('foo')).toBe('bar');
    });

    it('dynPage.render 抛错时调用 showFatal', async () => {
      const render = vi.fn().mockRejectedValue(new Error('crash'));
      core.specialPages = [{ id: 'Special:Broken', render }];
      await navigate(encodeURIComponent('Special:Broken'));
      expect(showFatal).toHaveBeenCalledWith(expect.stringContaining('Special:Broken'));
    });
  });

  // ── 普通页面 ──────────────────────────────────────────────────────────

  describe('已知页面 → fetch + renderPage', () => {
    it('调用 renderPage 并传入 md 文本', async () => {
      const meta = { label: '深度学习', path: 'pages/深度学习.md' };
      resolvePageId.mockReturnValue(['深度学习', meta]);
      mockFetch('# 深度学习\n\n正文内容');

      await navigate(encodeURIComponent('深度学习'));

      expect(global.fetch).toHaveBeenCalledWith(
        'pages/深度学习.md',
        expect.objectContaining({ signal: expect.any(AbortSignal) }),
      );
      expect(renderPage).toHaveBeenCalledWith(core, '深度学习', meta, '# 深度学习\n\n正文内容');
    });
  });

  describe('未知页面 → renderNotFound', () => {
    it('resolvePageId 返回 null 时调用 renderNotFound', async () => {
      resolvePageId.mockReturnValue(null);
      await navigate('UnknownPage');
      expect(renderNotFound).toHaveBeenCalledWith(core, 'UnknownPage');
    });
  });

  describe('fetch 失败 → showFatal', () => {
    it('HTTP 404 时调用 showFatal', async () => {
      const meta = { label: 'X', path: 'pages/X.md' };
      resolvePageId.mockReturnValue(['X', meta]);
      mockFetch('', 404);

      await navigate('X');

      expect(showFatal).toHaveBeenCalledWith(expect.stringContaining('HTTP 404'));
    });
  });

  // ── Redirect ──────────────────────────────────────────────────────────

  describe('Frontmatter redirect（type: redirect）', () => {
    it('渲染重定向提示而非调用 renderPage', async () => {
      // resolvePageId 在本路由中被调用 3 次：
      //   1. anchor vs page 判断  → 源页面
      //   2. 主路由 resolve       → 源页面
      //   3. renderFmRedirect     → 目标页面
      // 使用 mockImplementation 按参数分派，避免 once 顺序依赖。
      const srcMeta = { label: '旧名', path: 'pages/旧名.md' };
      const dstMeta = { label: '新名', path: 'pages/新名.md' };
      resolvePageId.mockImplementation((raw) => {
        if (raw === '旧名') return ['旧名', srcMeta];
        if (raw === '新名') return ['新名', dstMeta];
        return null;
      });
      mockFetch('---\ntype: redirect\nredirect: 新名\n---\n');

      await navigate(encodeURIComponent('旧名'));

      expect(renderPage).not.toHaveBeenCalled();
      const html = document.getElementById('article').innerHTML;
      expect(html).toContain('重定向至');
      expect(html).toContain('新名');
    });
  });

  describe('Body REDIRECT 语法', () => {
    it('调用 renderPage 并将 REDIRECT 行替换为页面标题', async () => {
      // 同上：resolvePageId 被调用 3 次（anchor check + main + target）
      const srcMeta = { label: '旧', path: 'pages/旧.md' };
      const dstMeta = { label: '新', path: 'pages/新.md' };
      resolvePageId.mockImplementation((raw) => {
        if (raw === '旧') return ['旧', srcMeta];
        if (raw === '新') return ['新', dstMeta];
        return null;
      });
      mockFetch('#REDIRECT [[新]]\n');

      await navigate(encodeURIComponent('旧'));

      expect(renderPage).toHaveBeenCalled();
      const [, , , strippedMd] = renderPage.mock.calls[0];
      // "#REDIRECT [[新]]" 应被替换为 "# 旧"（源页面标题）
      expect(strippedMd).toContain('# 旧');
    });
  });

  // ── Plugin hook ───────────────────────────────────────────────────────

  describe('onRoute hook 返回 null → 路由中止', () => {
    it('不调用任何渲染函数', async () => {
      core.hooks.onRoute.run.mockResolvedValue(null);
      resolvePageId.mockReturnValue(null);
      await navigate('AnyPage');
      expect(renderPage).not.toHaveBeenCalled();
      expect(renderNotFound).not.toHaveBeenCalled();
      expect(renderHome).not.toHaveBeenCalled();
    });
  });

  describe('onRoute hook 返回 string → 改写目标', () => {
    it('路由到改写后的页面', async () => {
      const meta = { label: '新目标', path: 'pages/新目标.md' };
      core.hooks.onRoute.run.mockResolvedValue('新目标');
      resolvePageId.mockReturnValue(['新目标', meta]);
      mockFetch('# 新目标');

      await navigate('原始页面');

      expect(renderPage).toHaveBeenCalledWith(core, '新目标', meta, '# 新目标');
    });
  });

  // ── 竞态防护（AbortController）────────────────────────────────────────

  describe('快速连续导航 → 只有最后一次生效', () => {
    it('第一次 fetch 被 abort，最终只渲染第二次页面', async () => {
      const meta1 = { label: '慢页面', path: 'pages/慢页面.md' };
      const meta2 = { label: '快页面', path: 'pages/快页面.md' };

      // 按参数分派，不依赖调用顺序
      resolvePageId.mockImplementation((raw) => {
        if (raw === '慢页面') return ['慢页面', meta1];
        if (raw === '快页面') return ['快页面', meta2];
        return null;
      });

      let resolveSlow;
      const slowFetch = new Promise(r => { resolveSlow = r; });

      global.fetch = vi.fn()
        .mockReturnValueOnce(slowFetch)  // 第一次（慢）
        .mockResolvedValueOnce({ ok: true, status: 200, text: () => Promise.resolve('# 快页面') });

      // 第一次导航（不 await，让 fetch 挂起）
      location.hash = encodeURIComponent('慢页面');
      window.dispatchEvent(new HashChangeEvent('hashchange'));

      // 立刻第二次导航（abort 第一次）
      location.hash = encodeURIComponent('快页面');
      window.dispatchEvent(new HashChangeEvent('hashchange'));
      for (let i = 0; i < 6; i++) await Promise.resolve();

      // 释放第一次 fetch（信号已 abort，应被静默忽略）
      resolveSlow({ ok: true, status: 200, text: () => Promise.resolve('# 慢页面') });
      for (let i = 0; i < 6; i++) await Promise.resolve();

      // renderPage 只被调用一次，且是快页面
      expect(renderPage).toHaveBeenCalledTimes(1);
      expect(renderPage.mock.calls[0][1]).toBe('快页面');
    });
  });

  // ── hash 参数解析 ─────────────────────────────────────────────────────

  describe('?pn= 参数解析', () => {
    it('合法 pn 格式被提取，不影响页面 id', async () => {
      const meta = { label: '某章', path: 'pages/某章.md' };
      resolvePageId.mockReturnValue(['某章', meta]);
      mockFetch('# 某章');

      await navigate(encodeURIComponent('某章') + '?pn=001-007');

      expect(renderPage).toHaveBeenCalledWith(core, '某章', meta, '# 某章');
    });

    it('非法 pn 格式被忽略，页面照常加载', async () => {
      const meta = { label: '某章', path: 'pages/某章.md' };
      resolvePageId.mockReturnValue(['某章', meta]);
      mockFetch('# 某章');

      await navigate(encodeURIComponent('某章') + '?pn=bad-fmt');

      expect(renderPage).toHaveBeenCalled();
    });
  });

  describe('#pageId#section 双 hash 解析', () => {
    it('提取 section anchor，页面 id 仍正确', async () => {
      const meta = { label: '页面', path: 'pages/页面.md' };
      resolvePageId.mockReturnValue(['页面', meta]);
      mockFetch('# 页面\n## 章节A');

      // %23 是 '#' 的编码；浏览器 hash 只以第一个 # 为分隔符
      await navigate(encodeURIComponent('页面') + '%23' + encodeURIComponent('章节A'));

      expect(renderPage).toHaveBeenCalledWith(core, '页面', meta, '# 页面\n## 章节A');
    });
  });

  describe('#pageId$section $锚点解析（RFC-aima-0032）', () => {
    it('新格式 #PageId$anchor 提取 anchor，页面 id 仍正确', async () => {
      const meta = { label: '页面', path: 'pages/页面.md' };
      resolvePageId.mockReturnValue(['页面', meta]);
      mockFetch('# 页面\n## 章节A');

      await navigate(encodeURIComponent('页面') + '$' + encodeURIComponent('章节A'));

      expect(renderPage).toHaveBeenCalledWith(core, '页面', meta, '# 页面\n## 章节A');
    });

    it('旧格式 #PageId#anchor 仍向后兼容', async () => {
      const meta = { label: '页面', path: 'pages/页面.md' };
      resolvePageId.mockReturnValue(['页面', meta]);
      mockFetch('# 页面\n## 章节A');

      await navigate(encodeURIComponent('页面') + '%23' + encodeURIComponent('章节A'));

      expect(renderPage).toHaveBeenCalledWith(core, '页面', meta, '# 页面\n## 章节A');
    });

    it('#$anchor 同页锚点路由到页面', async () => {
      const meta = { label: '页面', path: 'pages/页面.md' };
      resolvePageId.mockReturnValue(['页面', meta]);
      mockFetch('# 页面');

      await navigate('$' + encodeURIComponent('some-anchor'));

      expect(renderPage).toHaveBeenCalledWith(core, '页面', meta, '# 页面');
    });
  });
});
