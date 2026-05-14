/**
 * page-footer — 页面底部分类标签插件
 *
 * 通过 onAfterRender hook 在正文末尾注入分类标签 footer：
 *   - type 标签（突出样式，链接到 #?type=<type>）
 *   - tags[] 自由标签（链接到 #?tag=<tag>）
 */

import { escapeHtml, TYPE_LABELS } from '../../js/util.js';

export default {
  init(core) {
    core.hooks.onAfterRender.add((html, { meta, front }) => {
      const t = k => core.t?.(k) ?? k;
      const footerHtml = buildTagsFooter(front, meta, t);
      return footerHtml ? html + footerHtml : html;
    });
  },
};

function buildTagsFooter(front, meta, t) {
  const type = front.type || meta?.type || '';
  const typeLabel = TYPE_LABELS[type] || type;
  const tags = front.tags || [];
  const hasType = !!typeLabel;
  const hasTags = tags.length > 0;
  if (!hasType && !hasTags) return '';

  let html = '<footer class="entity-tags" role="contentinfo">';
  if (hasType) {
    html += `<span class="tag-label">${t('type')}</span> ` +
      `<a class="tag tag-type" rel="tag" data-kind="type"` +
      ` href="#?type=${encodeURIComponent(type)}">${escapeHtml(typeLabel)}</a>`;
  }
  if (hasTags) {
    if (hasType) html += '<br>';
    html += `<span class="tag-label">${t('tags')}</span> ` +
      tags.map(tag =>
        `<a class="tag" rel="tag" data-kind="tag"` +
        ` href="#?tag=${encodeURIComponent(tag)}">${escapeHtml(tag)}</a>`
      ).join(' ');
  }
  html += '</footer>';
  return html;
}
