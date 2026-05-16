/* Markdown 解析主流水线。
 *
 * parseMarkdown(core, mdText, ctx) 做完整链路:
 *   1. splitFrontmatter  → {front, body}
 *   2. hook onBeforeRender(body)
 *   3. protectWikilinks  (避开 MD 表格 '|' 冲突)
 *   4. markdown-it 渲染
 *   5. expandWikilinks   (占位符 → <a>)
 *   6. hook onAfterRender(html)
 *
 * 返回: {front, html, broken[]}
 */

import { splitFrontmatter } from './frontmatter.js';
import { protectWikilinks, expandWikilinks } from './wikilink.js';
import { resolvePageId } from './registry.js';
import { escapeHtml } from './util.js';

export function createMarkdownIt() {
  if (!window.markdownit) {
    throw new Error('markdown-it 未加载');
  }
  const md = window.markdownit({
    html: true,
    linkify: true,
    typographer: false,
    breaks: false,
  });

  // 图片点击在新 tab 打开
  const defaultImageRender = md.renderer.rules.image || function(tokens, idx, options, env, self) {
    return self.renderToken(tokens, idx, options);
  };
  md.renderer.rules.image = function(tokens, idx, options, env, self) {
    const token = tokens[idx];
    const src = token.attrGet('src') || '';
    const alt = token.content || '';
    return `<a href="${src}" target="_blank" rel="noopener">${defaultImageRender(tokens, idx, options, env, self)}</a>`;
  };

  return md;
}

export async function parseMarkdown(core, mdText, ctx = {}) {
  const { pid, meta } = ctx;
  const { front, body: rawBody } = splitFrontmatter(mdText);

  // Hook: MD 源预处理 (e.g. semantic 插件展开 :::query)
  let body = await core.hooks.onBeforeRender.run(rawBody, { pid, meta, front });

  // H1 标题行去除 wikilink（章回标题等不做链接化）
  body = body.replace(/^# (.*)$/gm, (_, title) =>
    '# ' + title.replace(/\[\[([^\[\]|]+?)(?:\|[^\[\]]+?)?\]\]/g, '$1'));

  // autoWikilink 已移至 plugins/autolink/index.js（默认关闭）

  // 保护 LaTeX 数学块，防止 markdown-it 将 \[ \( 解析为转义括号
  // 提前剥除定界符，只存裸 TeX，避免 markdown-it 把 \( \) 转义为字面括号
  // $..$ / $$..$$ LaTeX 定界符（必须放在 \\[ \\( 之前，防止嵌套冲突）
  // 同时移除 math 内部的 PN 标记 [NNN-PPP]（有时因段落分割被误插入 math 块内）
  body = body.replace(/\$\$([\s\S]*?)\$\$/g, (_, tex) => `<div class="math-block">${tex.trim().replace(/\[\w+-\d+\]/g, '')}</div>`);
  body = body.replace(/\$([\s\S]*?)\$/g, (_, tex) => `<span class="math-inline">${tex.trim().replace(/\[\w+-\d+\]/g, '')}</span>`);
  body = body.replace(/\\\[([\s\S]*?)\\\]/g, (_, tex) => `<div class="math-block">${tex.trim()}</div>`);
  body = body.replace(/\\\(([\s\S]*?)\\\)/g, (_, tex) => `<span class="math-inline">${tex.trim()}</span>`);

  // 占位符保护 wikilink
  const { protectedText, tokens } = protectWikilinks(body);

  // 制表符 → &emsp;（TOC 缩进、源格式保留等场景）
  protectedText = protectedText.replace(/\t/g, '&emsp;');

  // MD → HTML
  let html = core.md.render(protectedText);

  // 展开 wikilink 占位符为 <a>
  const broken = [];
  html = expandWikilinks(html, tokens, {
    selfId: pid,
    resolve: (target) => resolvePageId(target, core.registry),
    onBroken: (t) => broken.push(t),
    escape: escapeHtml,
    t: k => core.t?.(k) ?? k,
  });

  // Hook: HTML 后处理
  html = await core.hooks.onAfterRender.run(html, { pid, meta, front });

  return { front, html, broken };
}
