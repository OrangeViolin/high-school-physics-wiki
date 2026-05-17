/**
 * recent — 修订历史插件
 *
 * 提供三个视图：
 *   Special:Recent          最近修订列表（分页）
 *   #?history=<page>        单页修订历史
 *   #?revision=<page>&rev=  查看某一历史版本
 *
 * 启用后在 core 上挂载：
 *   core.renderHistory(core, page)
 *   core.renderRevision(core, page, revId)
 *
 * 可配置项（local/config/recent.js）：
 *   DISPLAY_LIMIT   最多加载的修订条数，默认 500
 *   PAGE_SIZE       每页显示条数，默认 50
 */

import { escapeHtml, hideSidebar, historyAll, _historyBucket } from '../../js/util.js';
import { parseMarkdown } from '../../js/parser.js';
import { resolveLineHash, reconstructContentV2 } from './line-resolver.js';

export default {
  async init(core, cfg = {}) {
    const DISPLAY_LIMIT = cfg.DISPLAY_LIMIT ?? 500;
    const PAGE_SIZE     = cfg.PAGE_SIZE     ?? 50;

    core.registerSpecialPage({
      id: 'Special:Recent',
      async render(c, params) {
        const pageNum = parseInt(params?.get('page') || '1', 10);
        await renderRecent(c, pageNum, { DISPLAY_LIMIT, PAGE_SIZE });
      },
    });

    core.renderHistory  = (c, page)          => renderHistory(c, page);
    core.renderRevision = (c, page, revId)   => renderRevision(c, page, revId);
  },
};

// ── 辅助函数 ─────────────────────────────────────────────────────────────────

function fmtTimestamp(iso) {
  try {
    const d = new Date(iso);
    const pad = n => String(n).padStart(2, '0');
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ` +
      `${pad(d.getHours())}:${pad(d.getMinutes())}`;
  } catch { return iso; }
}

const _fmtAuthor = au => ({
  butler: '🤖 butler',
  baojie: 'baojie',
  baojie_cn: 'baojie',
})[au] || au;

function _fmtChangeDesc(e, t) {
  if (e.su) return `${e.t} (${e.su})`;
  const map = {
    snap:  t('rc_type_snap')  || 'snapshot',
    delta: t('rc_type_delta') || 'delta',
    mv:    t('rc_type_mv')    || 'move',
    rm:    t('rc_type_rm')    || 'delete',
    mk:    t('rc_type_mk')    || 'create',
  };
  return map[e.t] || e.t;
}

function _pageRef(id, label) {
  return `<a href="#${encodeURIComponent(id)}">${escapeHtml(label || id)}</a>`;
}

// ── 单页历史 ─────────────────────────────────────────────────────────────────

async function renderHistory(core, page) {
  const t = k => core.t?.(k) ?? k;
  const _bucket = _historyBucket(page, core.registry);
  const _hp = _bucket ? `history/${_bucket}/${page}.jsonl` : `history/${page}.jsonl`;

  let revs;
  try {
    revs = await historyAll(page, core.registry);
  } catch (e) {
    document.getElementById('article').innerHTML = `<p class="muted">${t('no_revisions')}</p>`;
    return;
  }

  // ── 渲染表格 ──
  const meta  = core.registry.pages[page];
  const label = meta?.label || page;
  const rows = revs.toReversed().map(e => {
    const revId = e.id || e.rev_id;
    return `<tr>
      <td class="rc-cell-wide"><a href="#?revision=${encodeURIComponent(page)}&rev=${encodeURIComponent(revId)}">${escapeHtml(revId)}</a></td>
      <td>${fmtTimestamp(e.ts)}</td>
      <td>${escapeHtml(_fmtAuthor(e.au))}</td>
      <td>${_fmtChangeDesc(e, t)}</td>
    </tr>`;
  }).join('');

  document.getElementById('article').innerHTML = `
    <h1>${escapeHtml(label)} <span class="src-view-badge">${t('rc_hist_badge')}</span></h1>
    <p><a href="#${encodeURIComponent(page)}">${t('rc_back_to_page')}</a></p>
    <table class="rc-table"><thead><tr>
      <th class="rc-cell-wide">${t('rc_col_revision')}</th>
      <th>${t('rc_col_date')}</th>
      <th>${t('rc_col_author')}</th>
      <th>${t('rc_col_change')}</th>
    </tr></thead><tbody>${rows}</tbody></table>`;
  hideSidebar();
  document.getElementById('crumb').textContent = label;
  document.title = `${label} · ${core.siteName}`;
  document.getElementById('src-info').innerHTML =
    `<a href="${escapeHtml(meta?.path || page + '.md')}" class="src-link" target="_blank">${t('source_file') ?? 'Source'}: ${escapeHtml(meta?.path || page + '.md')}</a>`;
  document.getElementById('src-info').innerHTML +=
    ` · <a href="${escapeHtml(_hp)}" class="src-link" target="_blank">History: ${escapeHtml(_hp)}</a>`;
}

// ── 按 ID 查看历史版本 ───────────────────────────────────────────────────────

async function renderRevision(core, page, revId) {
  const t = k => core.t?.(k) ?? k;
  const _bucket = _historyBucket(page, core.registry);

  let allEntries;
  try {
    allEntries = await historyAll(page, core.registry);
  } catch (e) {
    throw new Error(`historyAll: ${e.message}`);
  }

  const matchId = x => (x.rev_id || x.id) === revId;
  const rev = allEntries.find(matchId);
  if (!rev) {
    const meta  = core.registry.pages[page];
    const label = meta?.label || page;
    document.getElementById('article').innerHTML = `
      <h1>${escapeHtml(label)} <span class="src-view-badge">${t('rc_hist_badge')}</span></h1>
      <p class="muted"><a href="#${encodeURIComponent(page)}">${t('rc_back_to_page')}</a></p>
      <p class="muted">${t('no_revisions')}</p>`;
    document.getElementById('crumb').textContent = label;
    document.title = `${label} · ${core.siteName}`;
    return;
  }

  let content;
  if (rev.v === 2) {
    content = await reconstructContentV2(allEntries, revId);
  } else {
    if (rev.content == null) throw new Error(`rev missing content: ${revId}`);
    content = rev.content;
  }

  const meta = core.registry.pages[page] || { type: 'meta', label: page, path: '' };
  const { html } = await parseMarkdown(core, content, { pid: page, meta });

  const banner = `<div class="rev-banner">
    <strong>${t('rv_hist_version')}</strong> · ${t('rc_col_revision')} <code>${escapeHtml(revId)}</code> ·
    <a href="#${encodeURIComponent(page)}">${t('rv_current')}</a> ·
    <a href="#?history=${encodeURIComponent(page)}">${t('rv_all_revisions')}</a> ·
    <a href="#?diff=${encodeURIComponent(page)}&rev=${encodeURIComponent(revId)}">${t('rv_diff_prev')}</a>
  </div>`;

  document.getElementById('article').innerHTML = banner + html;
  hideSidebar();
  document.body.classList.add('is-home');
  document.getElementById('crumb').textContent = `${page} @ ${revId}`;
  document.title = `${page} @ ${revId} · ${core.siteName}`;
  document.getElementById('src-info').textContent = _bucket ? `history/${_bucket}/${page}/${revId}.md` : `history/${page}/${revId}.md`;
  document.getElementById('broken-info').textContent = '';
  window.scrollTo(0, 0);
}

// ── Special:Recent ──────────────────────────────────────────────────────────

async function renderRecent(core, pageNum, { DISPLAY_LIMIT, PAGE_SIZE }) {
  const t = k => core.t?.(k) ?? k;
  const pages = core.registry?.pages;
  if (!pages) {
    core.renderAllPagesList?.(core, pageNum, PAGE_SIZE);
    return;
  }
  const enableSemanticSearch = core.semanticHistorySearch;

  const article = document.getElementById('article');
  const perPage = PAGE_SIZE;
  let allRevs = [];
  let totalRevs = 0;

  // 收集所有页面的修订
  for (const [pid, meta] of Object.entries(pages)) {
    if (pid.startsWith('Special:')) continue;
    try {
      const revs = await historyAll(pid, core.registry);
      // 给每条修订附加 page 字段以便反向查找
      for (const r of revs) r._page = pid;
      allRevs.push(...revs);
    } catch { /* 跳过无历史的页面 */ }
    if (allRevs.length >= DISPLAY_LIMIT) break;
  }
  allRevs.sort((a, b) => (b.ts || 0) - (a.ts || 0));
  allRevs = allRevs.slice(0, DISPLAY_LIMIT);
  totalRevs = allRevs.length;

  const totalPages = Math.ceil(totalRevs / perPage) || 1;
  const idx = Math.min(Math.max(pageNum, 1), totalPages);

  const pagination = _paginationHtml(idx, totalPages, pid => `#?recent&page=${pid}`);

  const rows = allRevs.slice((idx - 1) * perPage, idx * perPage).map(e => {
    const revId = e.id || e.rev_id;
    const pid   = e._page;
    const meta  = pages[pid];
    return `<tr>
      <td>${_pageRef(pid, meta?.label)}</td>
      <td class="rc-cell-wide"><a href="#?revision=${encodeURIComponent(pid)}&rev=${encodeURIComponent(revId)}">${escapeHtml(revId)}</a></td>
      <td>${fmtTimestamp(e.ts)}</td>
      <td>${escapeHtml(_fmtAuthor(e.au))}</td>
      <td>${_fmtChangeDesc(e, t)}</td>
    </tr>`;
  }).join('');

  article.innerHTML = `<h1>${t('rc_title')}</h1>
    ${pagination}
    <table class="rc-table"><thead><tr>
      <th>${t('rc_col_page')}</th>
      <th class="rc-cell-wide">${t('rc_col_revision')}</th>
      <th>${t('rc_col_date')}</th>
      <th>${t('rc_col_author')}</th>
      <th>${t('rc_col_change')}</th>
    </tr></thead><tbody>${rows}</tbody></table>
    ${pagination}
    <p class="muted">${totalRevs} / ${DISPLAY_LIMIT} ${t('rc_display_limit')}</p>`;

  hideSidebar();
  document.getElementById('crumb').textContent = t('rc_title');
  document.title = `${t('rc_title')} (${idx}/${totalPages}) · ${core.siteName}`;
}

function _paginationHtml(cur, total, mkUrl) {
  if (total <= 1) return '';
  const pages = [];
  for (let i = 1; i <= total; i++) {
    pages.push(i === cur
      ? `<strong>${i}</strong>`
      : `<a href="${mkUrl(i)}">${i}</a>`);
  }
  return `<p class="pagination">${pages.join(' · ')}</p>`;
}
