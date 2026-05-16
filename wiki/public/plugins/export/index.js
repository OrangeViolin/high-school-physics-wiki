/**
 * export — 页面及区块元数据多格式导出插件
 *
 * 在 topnav 添加"⬇ 导出"下拉按钮，支持 JSON / RDF/Turtle / Markdown 三种格式。
 * 监听 wiki:pageRendered 获取当前页 frontmatter、PN 区块和 wikilink 数据。
 *
 * RFC: https://github.com/baojie/memex/issues/38
 */

const NS_RDF = 'https://memium.com/rdf/';

export default {
  init(core) {
    document.addEventListener('wiki:pageRendered', (e) => {
      const { pid, front, articleEl } = e.detail;
      addExportButton(core, pid, front, articleEl);
    });
  },
};

function addExportButton(core, pid, front, articleEl) {
  // 避免重复注入
  const existing = document.getElementById('export-btn-wrap');
  if (existing) existing.remove();

  const data = collectData(pid, front, articleEl);
  if (!data) return;

  const wrap = document.createElement('span');
  wrap.id = 'export-btn-wrap';
  wrap.className = 'settings-wrap';
  wrap.style.cssText = 'position:relative;display:inline-block';

  const btn = document.createElement('button');
  btn.className = 'topnav-link topnav-btn';
  btn.textContent = '⬇ 导出';
  btn.title = '导出页面元数据';

  const menu = document.createElement('div');
  menu.className = 'settings-panel';
  menu.hidden = true;
  menu.style.cssText = 'right:0;min-width:140px;white-space:nowrap';

  const formats = [
    { label: 'JSON', ext: '.json', fn: () => exportJSON(data) },
    { label: 'RDF/Turtle', ext: '.ttl', fn: () => exportTurtle(data) },
    { label: 'Markdown', ext: '.md', fn: () => exportMarkdown(data) },
  ];

  formats.forEach(({ label, ext, fn }) => {
    const item = document.createElement('div');
    item.className = 'setting-item';
    item.style.cssText = 'cursor:pointer;padding:4px 8px';
    item.textContent = label;
    item.addEventListener('click', (e) => {
      e.stopPropagation();
      menu.hidden = true;
      fn();
      download(data, ext);
    });
    menu.appendChild(item);
  });

  btn.addEventListener('click', (e) => {
    e.stopPropagation();
    menu.hidden = !menu.hidden;
  });
  document.addEventListener('click', () => { menu.hidden = true; });

  wrap.appendChild(btn);
  wrap.appendChild(menu);

  // 插入到 topnav 的 spacer 之后、settings 之前
  const spacer = document.querySelector('.topnav .spacer');
  if (spacer && spacer.parentNode) {
    spacer.parentNode.insertBefore(wrap, spacer.nextSibling);
  }
}

function collectData(pid, front, articleEl) {
  if (!front) return null;

  // frontmatter
  const { id, type, label, aliases, tags, description } = front;

  // PN 区块：查找 article 内含 pn- 前缀 id 的标题元素
  const pnBlocks = [];
  const headings = articleEl?.querySelectorAll('h2[id^="pn-"], h3[id^="pn-"], h4[id^="pn-"]') || [];
  headings.forEach((h) => {
    const pn = h.id.replace(/^pn-/, '');
    pnBlocks.push({ pn, heading: h.textContent.trim() });
  });

  // wikilink 引用
  const wikilinks = [];
  const links = articleEl?.querySelectorAll('a.wikilink') || [];
  links.forEach((a) => {
    const href = a.getAttribute('href') || '';
    const target = href.replace(/^#/, '');
    wikilinks.push({ target, label: a.textContent.trim() });
  });

  return { front, pnBlocks, wikilinks };
}

function exportJSON(data) {
  const { front, pnBlocks, wikilinks } = data;
  return JSON.stringify({
    id: front.id,
    type: front.type,
    label: front.label,
    aliases: front.aliases || [],
    tags: front.tags || [],
    description: front.description || '',
    pnBlocks,
    wikilinks,
  }, null, 2);
}

function exportTurtle(data) {
  const { front, pnBlocks, wikilinks } = data;
  const pageUri = 'https://memium.com/page/' + encodeURIComponent(front.id || '');
  const lines = [];

  lines.push('@prefix wiki: <' + NS_RDF + '> .');
  lines.push('@prefix schema: <https://schema.org/> .');
  lines.push('');

  lines.push('<' + pageUri + '> a wiki:Page ;');

  if (front.label) {
    const escaped = front.label.replace(/"/g, '\\"');
    lines.push('  schema:name "' + escaped + '" ;');
  }
  if (front.type) {
    lines.push('  wiki:type "' + front.type + '" ;');
  }
  (front.aliases || []).forEach((a) => {
    const escaped = a.replace(/"/g, '\\"');
    lines.push('  wiki:alias "' + escaped + '" ;');
  });
  if (front.description) {
    const escaped = front.description.replace(/"/g, '\\"');
    lines.push('  schema:description "' + escaped + '" ;');
  }

  pnBlocks.forEach((b) => {
    const escaped = b.heading.replace(/"/g, '\\"');
    lines.push('  wiki:hasBlock [ wiki:pn "' + b.pn + '" ; schema:name "' + escaped + '" ] ;');
  });

  wikilinks.forEach((w) => {
    const escaped = w.label.replace(/"/g, '\\"');
    lines.push('  wiki:hasWikilink [ wiki:target "' + w.target + '" ; schema:name "' + escaped + '" ] ;');
  });

  // 去掉最后一个 "; "，用 "."
  lines.push('  .');
  return lines.join('\n');
}

function exportMarkdown(data) {
  const { front, pnBlocks, wikilinks } = data;
  const lines = [];

  lines.push('# ' + (front.label || front.id || ''));
  lines.push('');
  lines.push('**ID**: ' + (front.id || ''));
  lines.push('**Type**: ' + (front.type || ''));
  lines.push('**Aliases**: ' + ((front.aliases || []).join(', ') || '(none)'));
  lines.push('**Tags**: ' + ((front.tags || []).join(', ') || '(none)'));
  lines.push('**Description**: ' + (front.description || ''));
  lines.push('');

  lines.push('## PN Blocks');
  lines.push('');
  if (pnBlocks.length === 0) {
    lines.push('(none)');
  } else {
    lines.push('| PN | Heading |');
    lines.push('|----|---------|');
    pnBlocks.forEach((b) => {
      lines.push('| ' + b.pn + ' | ' + b.heading.replace(/\|/g, '\\|') + ' |');
    });
  }
  lines.push('');

  lines.push('## Wikilinks');
  lines.push('');
  if (wikilinks.length === 0) {
    lines.push('(none)');
  } else {
    wikilinks.forEach((w) => {
      lines.push('- [[' + w.target + '|' + w.label + ']]');
    });
  }
  lines.push('');

  return lines.join('\n');
}

function download(content, ext) {
  const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'export' + ext;
  a.style.display = 'none';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}
