/**
 * category — 分类页与全部页面列表插件
 *
 * 在 core 上挂载：
 *   core.renderCategory(core, kind, value)  渲染 #?type= / #?tag= 分类页
 *   core.renderAllPagesList(core)           渲染 Special:AllPages 简单列表（browse 插件降级回退）
 *
 * 拼音首字母映射由 local/config/category.js 的 PINYIN_INITIAL 配置。
 */

import { escapeHtml, TYPE_LABELS, hideSidebar } from '../../js/util.js';

export default {
  init(core, localConfig) {
    const pinyinInitial = localConfig.PINYIN_INITIAL ?? {};

    core.renderCategory = (c, kind, value) =>
      renderCategory(c, kind, value, pinyinInitial);

    core.renderAllPagesList = (c) =>
      renderAllPagesList(c, pinyinInitial);
  },
};

// ── 分类页 ────────────────────────────────────────────────────────────────────

function renderCategory(core, kind, value, pinyinInitial) {
  const pages = core.registry.pages;
  const matches = [];
  for (const [pid, entry] of Object.entries(pages)) {
    if (kind === 'type' && entry.type === value) matches.push({ pid, ...entry });
    else if (kind === 'tag' && (entry.tags || []).includes(value)) matches.push({ pid, ...entry });
  }
  matches.sort((a, b) => {
    const ra = a.total_refs || 0, rb = b.total_refs || 0;
    if (ra !== rb) return rb - ra;
    return a.pid.localeCompare(b.pid, 'zh');
  });

  const titleKind = kind === 'type' ? '类型' : '标签';
  const displayValue = kind === 'type' ? (TYPE_LABELS[value] || value) : value;

  const itemsHtml = matches.map((p) => {
    const life = p.lifespan;
    let lifeS = '';
    if (life && life.birth != null && life.death != null) {
      const b = life.birth < 0 ? `前 ${-life.birth}` : String(life.birth);
      const d = life.death < 0 ? `前 ${-life.death}` : String(life.death);
      lifeS = `<span class="cat-life">${b}—${d}</span>`;
    }
    const meta = p.total_refs != null
      ? `<span class="cat-meta">${p.total_refs} 次 / ${p.total_chapters} 篇</span>` : '';
    return `<li data-alpha="${getPinyinInitial(p.label, pinyinInitial)}">
      <a href="#${encodeURIComponent(p.pid)}" class="cat-link">${escapeHtml(p.label)}</a>
      ${lifeS}${meta}
    </li>`;
  }).join('');

  const filterBar = matches.length > 100
    ? buildFirstCharBarHtml(matches.map(p => p.label || p.pid), pinyinInitial) : '';
  const body = matches.length > 0
    ? `<div class="category-filterable">${filterBar}<ol class="category-list">${itemsHtml}</ol></div>`
    : '<p class="category-empty">此分类下暂无页面。</p>';

  document.getElementById('article').innerHTML =
    `<nav class="category-crumb"><a href="#">← 首页</a></nav>
     <h1>${escapeHtml(titleKind)}：${escapeHtml(displayValue)}</h1>
     <p class="category-summary">共 <strong>${matches.length}</strong> 个页面</p>
     ${body}`;

  const filterable = document.querySelector('.category-filterable');
  if (filterable) setupFirstCharFilter(filterable);

  document.body.classList.add('is-home');
  hideSidebar();
  document.getElementById('crumb').textContent = `${titleKind}：${displayValue}`;
  document.title = `${titleKind} ${displayValue} · 人工智能简史 Wiki`;
  document.getElementById('src-info').textContent = `pages.json (筛选: ${kind}=${value})`;
  document.getElementById('broken-info').textContent = '';
  window.scrollTo(0, 0);
}

// ── AllPages 简单列表 ─────────────────────────────────────────────────────────

function renderAllPagesList(core, pinyinInitial) {
  const pages = core.registry.pages;
  const entries = Object.entries(pages)
    .filter(([id]) => !id.startsWith('Special:'))
    .map(([id, p]) => ({ id, label: p.label || id, type: p.type || '' }))
    .sort((a, b) => String(a.label).localeCompare(String(b.label), 'zh'));

  const itemsHtml = entries.map(p =>
    `<li data-alpha="${getPinyinInitial(p.label, pinyinInitial)}">
      <a href="#${encodeURIComponent(p.id)}" class="cat-link">${escapeHtml(p.label)}</a>
      ${p.type ? `<span class="cat-meta">${escapeHtml(TYPE_LABELS[p.type] || p.type)}</span>` : ''}
    </li>`
  ).join('');

  const filterBar = entries.length > 100
    ? buildFirstCharBarHtml(entries.map(e => e.label), pinyinInitial) : '';
  const body = `<div class="category-filterable">${filterBar}<ol class="category-list">${itemsHtml}</ol></div>`;

  document.getElementById('article').innerHTML =
    `<nav class="category-crumb"><a href="#">← 首页</a></nav>
     <h1>全部页面</h1>
     <p class="category-summary">共 <strong>${entries.length}</strong> 个页面</p>
     ${body}`;

  const filterable = document.querySelector('.category-filterable');
  if (filterable) setupFirstCharFilter(filterable);

  document.body.classList.add('is-home');
  hideSidebar();
  document.getElementById('crumb').textContent = '全部页面';
  document.title = '全部页面 · 人工智能简史 Wiki';
  document.getElementById('src-info').textContent = `共 ${entries.length} 页`;
  document.getElementById('broken-info').textContent = '';
  window.scrollTo(0, 0);
}

// ── 拼音首字过滤工具 ──────────────────────────────────────────────────────────

function getPinyinInitial(label, pinyinInitial) {
  const ch = label && label[0];
  if (!ch) return '#';
  for (const [letter, chars] of Object.entries(pinyinInitial)) {
    if (chars.includes(ch)) return letter;
  }
  return '#';
}

function buildFirstCharBarHtml(labels, pinyinInitial) {
  const used = new Set(labels.map(l => getPinyinInitial(l, pinyinInitial)).filter(c => c !== '#'));
  const ordered = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').filter(l => used.has(l));
  if (ordered.length <= 2) return '';
  const btns = ['全', ...ordered].map((c, i) =>
    `<button class="firstchar-btn${i === 0 ? ' active' : ''}" data-char="${c}">${c}</button>`
  ).join('');
  return `<div class="firstchar-bar" role="group" aria-label="按拼音首字母过滤">${btns}</div>`;
}

function setupFirstCharFilter(container) {
  const bar = container.querySelector('.firstchar-bar');
  if (!bar) return;
  bar.addEventListener('click', e => {
    const btn = e.target.closest('.firstchar-btn');
    if (!btn) return;
    const ch = btn.dataset.char;
    bar.querySelectorAll('.firstchar-btn').forEach(b => b.classList.toggle('active', b === btn));
    container.querySelectorAll('li[data-alpha]').forEach(li => {
      li.hidden = ch !== '全' && li.dataset.alpha !== ch;
    });
  });
}
