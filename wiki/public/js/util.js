/* 纯工具函数。类型显示名由 local/config/types.js 统一定义。 */

export { TYPE_LABELS } from '../local/config/types.js';

export function escapeHtml(s) {
  return String(s).replace(/[&<>"']/g, (c) =>
    ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
}

export function escapeAttr(s) { return escapeHtml(s); }

export function setStatus(msg) {
  const el = document.getElementById('status');
  if (el) el.textContent = msg;
}

export function showFatal(msg) {
  const article = document.getElementById('article');
  if (article) {
    article.innerHTML = `<h1>错误</h1><p class="error">${escapeHtml(msg)}</p>`;
  }
  setStatus('');
}

export const QUALITY_BADGE = { premium: '旗舰', featured: '精品', standard: '标准' };

export function hideSidebar() {
  const sidebar = document.getElementById('sidebar');
  if (sidebar) sidebar.hidden = true;
  const ib = document.getElementById('infobox');
  if (ib) { ib.hidden = true; ib.innerHTML = ''; }
  const portrait = document.getElementById('sidebar-portrait');
  if (portrait) { portrait.hidden = true; portrait.innerHTML = ''; }
  const mapEl = document.getElementById('sidebar-map');
  if (mapEl) { mapEl.hidden = true; mapEl.innerHTML = ''; }
  const toc = document.getElementById('toc-sidebar');
  if (toc) {
    toc.hidden = true; toc.innerHTML = '';
    if (toc._scrollSpy) { window.removeEventListener('scroll', toc._scrollSpy); toc._scrollSpy = null; }
  }
}
