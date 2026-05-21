/**
 * page-footer — 页面底部分类标签插件
 *
 * 监听 wiki:pageRendered 事件，在 <footer> 内注入分类标签：
 *   - type 标签（突出样式，链接到 #?type=<type>）
 *   - tags[] 自由标签（链接到 #?tag=<tag>）
 *
 * 注入位置在 src-info / broken-info 之后、footer-license 之前，
 * 使所有页脚信息统一在一个 <footer> 元素内，避免视觉上的双 footer。
 */

import { escapeHtml, TYPE_LABELS } from '../../js/util.js';

export default {
  init(core) {
    const t = k => core.t?.(k) ?? k;

    document.addEventListener('wiki:pageRendered', ({ detail }) => {
      const { meta, front } = detail;
      const footer = document.querySelector('footer');
      if (!footer) return;

      // 清除上一页的标签
      const old = footer.querySelector('.entity-tags');
      if (old) old.remove();

      const html = buildTagsFooter(front, meta, t);
      if (!html) return;

      // 注入到 footer-license 之前
      const license = footer.querySelector('.footer-license');
      if (license) {
        license.insertAdjacentHTML('beforebegin', html);
      } else {
        footer.querySelector('small')?.insertAdjacentHTML('beforeend', html);
      }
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

  let html = '<div class="entity-tags">';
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
      ).join(', ');
  }
  html += '</div>';
  return html;
}
