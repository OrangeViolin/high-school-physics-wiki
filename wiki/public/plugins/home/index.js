/* home-plugin — 首页渲染
 *
 * 从 renderer.js 拆出的独立插件。
 * 在 plugins.json 中声明为 core: true，随核心一起加载。
 */

import { escapeHtml, TYPE_LABELS, hideSidebar } from '../../js/util.js';
import { BOOK_META } from '@wiki/local/config/hero.js';
import { CORE_FEATURED, PREFACE_IDS, APPENDIX_IDS, HOME_SECTIONS, SKIP_TYPES, DISCLAIMER } from '@wiki/local/config/home.js';

const QUALITY_RANK = { premium: 1000, featured: 500, standard: 100, basic: 10, stub: 0 };

export function init(core) {
  core.renderHome = renderHome;
  core.buildHeroHtml ??= () => '';
  core.startHeroAnimation ??= () => {};
  core.stopHeroAnimation ??= () => {};
  core.bindHomeSearch ??= () => {};
  log('home-plugin loaded');
}

// ── renderHome ────────────────────────────────────────────────────────────────

export async function renderHome(core) {
  // 首页精选卡片需要 featured/quality 全量字段，等待完整注册表加载
  if (core.fullRegistryReady) await core.fullRegistryReady;

  const { bookCardsHtml, sections, entityCount, totalPages } = buildHomeSections(core.registry.pages);
  const personCount = Object.values(core.registry.pages).filter(p => p.type === 'person').length;

  const article      = document.getElementById('article');
  const existingBody = article.querySelector('.wiki-home > .home-body');
  const hasHero      = article.querySelector('.home-hero');

  const t = k => core.t?.(k) ?? k;

  if (existingBody && hasHero) {
    const countEl = article.querySelector('.hero-count');
    if (countEl) countEl.textContent = `${totalPages} ${t('all_pages').toLowerCase()} · ${entityCount} entries · ${personCount} ${t('person').toLowerCase()}s`;
    existingBody.innerHTML = buildHomeBodyHtml(bookCardsHtml, sections, totalPages, t);
  } else {
    const heroHtml = core.buildHeroHtml?.(entityCount, totalPages, personCount) ?? '';
    article.innerHTML = `<div class="wiki-home">
      ${heroHtml}
      <div class="home-body">${buildHomeBodyHtml(bookCardsHtml, sections, totalPages, t)}</div>
    </div>`;
    document.body.classList.add('is-home');
    hideSidebar();
    document.getElementById('crumb').textContent = t('home');
    document.title = core.siteName || document.title;
    core.startHeroAnimation?.();
  }

  document.getElementById('src-info').textContent = 'pages.json';
  document.getElementById('broken-info').textContent = '';
  core.bindHomeSearch?.(core);
}

// ── 首页数据构建 ───────────────────────────────────────────────────────────────

function buildHomeSections(pages) {
  const ids      = Object.keys(pages);
  const allPages = ids.map(id => ({ id, ...pages[id] }));
  const scoreOf  = p => (QUALITY_RANK[p.quality] || 0) + (p.quality_score || 0) + (p.featured ? 500 : 0);

  const candidates = allPages
    .filter(p => !SKIP_TYPES.has(p.type || ''))
    .filter(p => p.featured || (p.quality || 'stub') !== 'stub')
    .sort((a, b) => scoreOf(b) - scoreOf(a));

  // CORE_FEATURED 精选列表（来自 local config），供 featuredOnly 区使用
  const coreFeaturedIds = new Set(CORE_FEATURED);
  const coreFeatured    = candidates.filter(p => coreFeaturedIds.has(p.id));
  const normal          = candidates.filter(p => !coreFeaturedIds.has(p.id));

  const sections = HOME_SECTIONS.flatMap(sec => {
    let pool = sec.featuredOnly ? coreFeatured : normal;
    if (sec.types) pool = pool.filter(p => sec.types.includes(p.type || ''));
    if (sec.requireImage) pool = pool.filter(p => p.image || p.img);
    if (!pool.length) return [];
    const items = sec.limit ? pool.slice(0, sec.limit) : pool;
    return [{ title: sec.title, subtitle: sec.subtitle, cardsHtml: items.map(renderFeaturedCard).join('') }];
  });

  return {
    bookCardsHtml: BOOK_META.map(m => renderBookCard(m, pages)).join(''),
    sections,
    entityCount: allPages.filter(p => !SKIP_TYPES.has(p.type || '')).length,
    totalPages: ids.length,
  };
}

// ── 首页 HTML 模板 ────────────────────────────────────────────────────────────

function buildHomeBodyHtml(bookCardsHtml, sections, totalPages, t = k => k) {
  const sectionHtml = sections.map(({ title, subtitle, cardsHtml }) => {
    if (!cardsHtml) return '';
    const subHtml = subtitle ? `<span class="home-section-sub">${escapeHtml(subtitle)}</span>` : '';
    return `<div class="home-section-header">
        <h2 class="home-section-title">${escapeHtml(title)}</h2>
        ${subHtml}
      </div>
      <div class="featured-grid">${cardsHtml}</div>`;
  }).join('');

  return `<div class="home-books">${bookCardsHtml}</div>
    ${sectionHtml}
    <nav class="home-links">
      <a href="#${encodeURIComponent('Special:AllPages')}" class="home-link">${t('all_pages')} (${totalPages}) →</a>
      <a href="#${encodeURIComponent('Special:Recent')}"   class="home-link">${t('home_more_recent')}</a>
      <a href="#${encodeURIComponent('Special:Random')}"   class="home-link">${t('home_random')}</a>
    </nav>
    <p class="home-disclaimer">${DISCLAIMER}</p>`;
}

function renderBookCard({ label, subtitle, min, max }, pages) {
  const chapNum = id => parseInt(id.replace(/\D/g, '')) || 0;
  const chapters = Object.entries(pages)
    .filter(([id, m]) => m.type === 'chapter' && /^第\d+章/.test(id) && chapNum(id) >= min && chapNum(id) <= max)
    .sort(([ia], [ib]) => chapNum(ia) - chapNum(ib));

  const firstId = chapters[0]?.[0] ?? null;
  const href    = firstId ? `#${encodeURIComponent(firstId)}` : '#';

  const prefaceHtml = PREFACE_IDS.filter(id => pages[id]).map(id =>
    `<a class="bc-chap bc-chap--pre" href="#${encodeURIComponent(id)}" title="${escapeHtml(pages[id].description || '')}">${id}</a>`
  ).join('');

  const chapListHtml = chapters.map(([id, m]) => {
    const tip = m.description ? m.description.replace(/^第\d+章：?/, '') : '';
    return `<a class="bc-chap" href="#${encodeURIComponent(id)}" title="${escapeHtml(tip)}">第${chapNum(id)}章</a>`;
  }).join('');

  const appendixHtml = APPENDIX_IDS.filter(id => pages[id]).map(id =>
    `<a class="bc-chap bc-chap--app" href="#${encodeURIComponent(id)}" title="${escapeHtml(pages[id].description || '')}">${id}</a>`
  ).join('');

  return `<div class="book-card">
    <a class="bc-icon" href="${href}" aria-label="${escapeHtml(label)}">AI</a>
    <div class="bc-body">
      <div class="bc-head">
        <a class="bc-title" href="${href}">${escapeHtml(label)}</a>
        <span class="bc-sub">${escapeHtml(subtitle)}</span>
      </div>
      <div class="bc-chapters">${prefaceHtml}${chapListHtml}${appendixHtml}</div>
    </div>
  </div>`;
}

function renderFeaturedCard(p) {
  const typeLabel    = TYPE_LABELS[p.type] || p.type || '';
  const qualityClass = p.quality ? ` card-q-${p.quality}` : '';
  const typeClass    = p.type    ? ` card-t-${p.type}`    : '';
  const eyebrow      = typeLabel     ? `<div class="card-eyebrow">${escapeHtml(typeLabel)}</div>`                                                    : '';
  const imgHtml      = p.image       ? `<div class="card-thumb"><img src="${escapeHtml(p.image)}" alt="${escapeHtml(p.label)}" loading="lazy"></div>` : '';
  const descHtml     = p.description ? `<div class="card-desc">${escapeHtml(p.description)}</div>`                                                   : '';
  return `<a class="featured-card entity-card${qualityClass}${typeClass}" href="#${encodeURIComponent(p.id)}">
    ${imgHtml}<div class="card-header"><h3>${escapeHtml(p.label)}</h3>${eyebrow}</div>${descHtml}
  </a>`;
}
