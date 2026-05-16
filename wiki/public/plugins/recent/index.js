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

function buildPager(current, total, t) {
  const mk = (n, label, cls = '') =>
    n === current
      ? `<span class="pager-current">${label}</span>`
      : `<a class="pager-link${cls ? ' ' + cls : ''}" href="#${encodeURIComponent('Special:Recent')}?page=${n}">${label}</a>`;
  const parts = [];
  if (current > 1) parts.push(mk(current - 1, t('rc_prev_page'), 'prev'));
  const lo = Math.max(1, current - 2);
  const hi = Math.min(total, current + 2);
  if (lo > 1) parts.push(mk(1, '1'));
  if (lo > 2) parts.push('<span class="pager-gap">…</span>');
  for (let i = lo; i <= hi; i++) parts.push(mk(i, String(i)));
  if (hi < total - 1) parts.push('<span class="pager-gap">…</span>');
  if (hi < total) parts.push(mk(total, String(total)));
  if (current < total) parts.push(mk(current + 1, t('rc_next_page'), 'next'));
  return `<nav class="pager">${parts.join(' ')}</nav>`;
}

function sizeCell(added, removed) {
  if (added === null || added === undefined) return `<td class="rc-size rc-size-zero">—</td>`;
  if (added > 0 && removed === 0) return `<td class="rc-size rc-size-plus">+${added}</td>`;
  if (added === 0 && removed > 0) return `<td class="rc-size rc-size-minus">−${removed}</td>`;
  if (added > 0 && removed > 0)   return `<td class="rc-size rc-size-mixed"><span class="rc-plus">+${added}</span> <span class="rc-minus">−${removed}</span></td>`;
  return `<td class="rc-size rc-size-zero">±0</td>`;
}

function setPageMeta(core, crumb, title) {
  document.getElementById('crumb').textContent = crumb;
  document.title = title + ' · ' + core.siteName;
  document.getElementById('src-info').textContent = '';
  document.getElementById('broken-info').textContent = '';
}

// ── renderRecent ─────────────────────────────────────────────────────────────

async function renderRecent(core, pageNum = 1, { DISPLAY_LIMIT, PAGE_SIZE }) {
  const t = k => core.t?.(k) ?? k;
  const bust = `?v=${Math.floor(Date.now() / 60000)}`;
  const r = await fetch('recent.lite.jsonl' + bust);

  // 文件不存在（wiki 尚无修订记录）→ 优雅显示空状态，不抛出错误
  if (!r.ok) {
    if (r.status === 404) {
      document.getElementById('article').innerHTML =
        `<nav class="category-crumb"><a href="#">${t('rc_back_home')}</a></nav>
         <h1>${t('recent')}</h1>
         <p class="category-empty">${t('no_revisions')}</p>`;
      document.body.classList.add('is-home');
      hideSidebar();
      setPageMeta(core, t('recent'), t('recent'));
      document.getElementById('src-info').textContent = 'recent.lite.jsonl';
      window.scrollTo(0, 0);
      return;
    }
    throw new Error('HTTP ' + r.status);
  }

  const text = await r.text();
  const allEntries = text.split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
  const recent = allEntries.slice(-DISPLAY_LIMIT).reverse();

  const totalEntries = recent.length;
  const totalPages   = Math.max(1, Math.ceil(totalEntries / PAGE_SIZE));
  pageNum = Math.min(Math.max(1, pageNum), totalPages);

  const slice = recent.slice((pageNum - 1) * PAGE_SIZE, pageNum * PAGE_SIZE);

  const rows = slice.map(e => {
    const pageLink = `<a href="#${encodeURIComponent(e.page)}">${escapeHtml(e.page)}</a>`;
    const histLink = `<a href="#?history=${encodeURIComponent(e.page)}">${t('history')}</a>`;
    const revLink  = `<a href="#?revision=${encodeURIComponent(e.page)}&rev=${encodeURIComponent(e.rev_id)}">${escapeHtml(e.rev_id)}</a>`;
    const diffLink = `<a href="#?diff=${encodeURIComponent(e.page)}&rev=${encodeURIComponent(e.rev_id)}">diff</a>`;
    return `<tr>
      <td class="rc-time">${escapeHtml(fmtTimestamp(e.timestamp))}</td>
      <td class="rc-page">${pageLink}</td>
      <td class="rc-author">${escapeHtml(e.author)}</td>
      ${sizeCell(e.diff_add ?? null, e.diff_del ?? null)}
      <td class="rc-summary">${escapeHtml(e.summary || '')}</td>
      <td class="rc-rev">${revLink} · ${diffLink} · ${histLink}</td>
    </tr>`;
  }).join('');

  const uniquePages = new Set(recent.map(e => e.page)).size;
  const logNote = allEntries.length > DISPLAY_LIMIT
    ? `（${allEntries.length} total, showing latest ${DISPLAY_LIMIT}）` : '';

  const th = k => `<th>${t(k)}</th>`;
  const body = slice.length === 0
    ? `<p class="category-empty">${t('no_revisions')}</p>`
    : `<table class="recent-changes">
        <thead><tr>${th('rc_col_time')}${th('rc_col_page')}${th('rc_col_author')}${th('rc_col_size')}${th('rc_col_summary')}${th('rc_col_revision')}</tr></thead>
        <tbody>${rows}</tbody>
      </table>
      ${totalPages > 1 ? buildPager(pageNum, totalPages, t) : ''}`;

  document.getElementById('article').innerHTML =
    `<nav class="category-crumb"><a href="#">${t('rc_back_home')}</a></nav>
     <h1>${t('recent')} <small class="muted">${pageNum}/${totalPages}</small></h1>
     <p class="category-summary"><strong>${totalEntries}</strong> ${t('rc_col_revision').toLowerCase()}s · <strong>${uniquePages}</strong> ${t('rc_col_page').toLowerCase()}s ${escapeHtml(logNote)}</p>
     ${body}`;

  document.body.classList.add('is-home');
  hideSidebar();
  setPageMeta(core, t('recent'), t('recent'));
  document.getElementById('src-info').textContent = 'recent.lite.jsonl';
  window.scrollTo(0, 0);
}

// ── renderHistory ─────────────────────────────────────────────────────────────

async function renderHistory(core, page) {
  const t = k => core.t?.(k) ?? k;
  const _bucket = _historyBucket(page, core.registry);
  const probe = await fetch(
    _bucket
      ? `history/${_bucket}/${encodeURIComponent(page)}.jsonl`
      : `history/${encodeURIComponent(page)}.jsonl`
  );
  if (!probe.ok) {
    if (probe.status === 404) {
      const meta  = core.registry.pages[page];
      const label = meta?.label || page;
      document.getElementById('article').innerHTML = `
        <h1>${escapeHtml(label)} <span class="src-view-badge">${t('rc_hist_badge')}</span></h1>
        <p class="muted"><a href="#${encodeURIComponent(page)}">${t('rc_back_to_page')}</a></p>
        <p class="muted">${t('no_revisions')}</p>`;
      document.getElementById('crumb').textContent = `${t('rc_hist_badge')} / ${label}`;
      document.title = `${label} ${t('rc_hist_badge')} · ${core.siteName}`;
      document.getElementById('src-info').textContent = '';
      document.getElementById('broken-info').textContent = '';
      return;
    }
    throw new Error('HTTP ' + probe.status);
  }

  const allRevsAsc = await historyAll(page, core.registry);
  const revs       = allRevsAsc.slice().reverse();
  const v2         = revs.length > 0 && revs[0].v === 2;

  // Pre-resolve v2 summary hashes → plaintext (needed for display + semantic-history badges)
  const summaryMap = {};
  if (v2) {
    await Promise.all(revs.map(async rev => {
      summaryMap[rev.id] = rev.su ? await resolveLineHash(rev.su) : '';
    }));
  }

  const latestRevId   = revs.length ? (revs[0].id || revs[0].rev_id) : '';
  const revisionCount = revs.length;

  const rows = revs.map(rev => {
    const revId   = rev.id || rev.rev_id;
    const author  = rev.au  || rev.author  || '';
    const summary = v2 ? (summaryMap[rev.id] || '') : (rev.summary || '');
    const ts      = v2 ? new Date(rev.ts * 1000).toISOString() : rev.timestamp;
    const parentId = rev.parent || rev.parent_rev;

    const isLatest = revId === latestRevId;
    const tag      = isLatest ? ` <span class="rev-badge">${t('latest_badge')}</span>` : '';
    const revLink  = `<a href="#?revision=${encodeURIComponent(page)}&rev=${encodeURIComponent(revId)}">${escapeHtml(revId)}</a>`;
    const diffLink = parentId
      ? `<a href="#?diff=${encodeURIComponent(page)}&rev=${encodeURIComponent(revId)}">diff</a>`
      : '<span class="muted">diff</span>';

    let hLines, hadd, hrem;
    if (v2) {
      hLines = rev.lc ?? '—';
      hadd   = rev.la ?? null;
      hrem   = rev.lr ?? null;
    } else {
      hLines = rev.content ? rev.content.split('\n').length : '—';
      hadd   = rev.diff ? rev.diff.filter(d => d[0] === '+').length : null;
      hrem   = rev.diff ? rev.diff.filter(d => d[0] === '-').length : null;
    }

    return `<tr data-rev="${escapeHtml(revId)}" data-summary="${escapeHtml(summary)}">
      <td class="rc-time">${escapeHtml(fmtTimestamp(ts))}${tag}</td>
      <td class="rc-author">${escapeHtml(author)}</td>
      <td class="rc-summary">${escapeHtml(summary)}</td>
      <td class="rc-size">${hLines}</td>
      ${sizeCell(hadd, hrem)}
      <td class="rc-diff">${diffLink}</td>
      <td class="rc-rev">${revLink}${tag}</td>
    </tr>`;
  }).join('');

  const th = k => `<th>${t(k)}</th>`;
  document.getElementById('article').innerHTML =
    `<nav class="category-crumb">
       <a href="#">${t('rc_back_home')}</a> ·
       <a href="#${encodeURIComponent(page)}">← ${escapeHtml(page)}</a>
     </nav>
     <h1>${escapeHtml(page)} · ${t('rc_hist_badge')}</h1>
     <p class="category-summary"><strong>${revisionCount}</strong> ${t('rc_col_revision').toLowerCase()}s</p>
     <table class="recent-changes">
       <thead><tr>${th('rc_col_time')}${th('rc_col_author')}${th('rc_col_summary')}${th('rc_col_lines')}${th('rc_col_changes')}diff${th('rc_col_revision')}</tr></thead>
       <tbody>${rows}</tbody>
     </table>`;

  document.body.classList.add('is-home');
  hideSidebar();
  document.getElementById('crumb').textContent = `${t('rc_hist_badge')} / ${page}`;
  document.title = `${page} ${t('rc_hist_badge')} · ${core.siteName}`;
  document.getElementById('src-info').textContent = _bucket ? `history/${_bucket}/${page}.jsonl` : `history/${page}.jsonl`;
  document.getElementById('broken-info').textContent = '';
  window.scrollTo(0, 0);
  document.dispatchEvent(new CustomEvent('wiki:historyRendered'));
}

// ── renderRevision ────────────────────────────────────────────────────────────

async function renderRevision(core, page, revId) {
  const t = k => core.t?.(k) ?? k;
  const _bucket = _historyBucket(page, core.registry);
  const probe = await fetch(
    _bucket
      ? `history/${_bucket}/${encodeURIComponent(page)}.jsonl`
      : `history/${encodeURIComponent(page)}.jsonl`
  );
  if (!probe.ok) {
    if (probe.status === 404) {
      const meta  = core.registry.pages[page];
      const label = meta?.label || page;
      document.getElementById('article').innerHTML = `
        <h1>${escapeHtml(label)} <span class="src-view-badge">${t('rc_hist_badge')}</span></h1>
        <p class="muted"><a href="#${encodeURIComponent(page)}">${t('rc_back_to_page')}</a></p>
        <p class="muted">${t('no_revisions')}</p>`;
      return;
    }
    throw new Error('HTTP ' + probe.status);
  }

  const mainText = await probe.text();
  const mainRevs = mainText.split('\n').filter(l => l.trim()).map(l => JSON.parse(l));
  const matchId = x => (x.rev_id || x.id) === revId;
  let rev = mainRevs.find(matchId);
  const allRevsAsc = rev ? null : await historyAll(page, core.registry);
  if (!rev) rev = allRevsAsc.find(matchId);
  if (!rev) throw new Error(`rev not found: ${revId}`);

  let content;
  if (rev.v === 2) {
    const entries = allRevsAsc || await historyAll(page, core.registry);
    content = await reconstructContentV2(entries, revId);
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
