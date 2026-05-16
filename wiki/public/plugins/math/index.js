/**
 * math.js — KaTeX 数学公式渲染插件
 *
 * 支持:
 *   - 行内: \(...\)
 *   - 块级: \[...\]
 *
 * parser.js 已将这两种形式包裹为：
 *   <span class="math-inline">\(...\)</span>
 *   <div class="math-block">\[...\]</div>
 * 本插件在 onAfterRender hook 里直接对 HTML 字符串调用
 * katex.renderToString，无 DOM 时序问题。
 */

const PLUGIN_NAME = 'math';
const KATEX_CSS = 'https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css';
const KATEX_JS  = 'https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js';

async function loadKaTeX() {
  if (window.katex) return;
  if (!document.querySelector(`link[href="${KATEX_CSS}"]`)) {
    const link = document.createElement('link');
    link.rel = 'stylesheet'; link.href = KATEX_CSS;
    document.head.appendChild(link);
  }
  await new Promise((resolve, reject) => {
    const s = document.createElement('script');
    s.src = KATEX_JS; s.onload = resolve; s.onerror = reject;
    document.head.appendChild(s);
  });
}

function renderTeX(tex, display) {
  try {
    return window.katex.renderToString(tex, { displayMode: display, throwOnError: false });
  } catch (e) {
    return `<code>${tex}</code>`;
  }
}

export default {
  name: PLUGIN_NAME,
  version: '2.1.0',
  description: 'KaTeX 数学公式渲染（\\(...\\) 行内，\\[...\\] 块级）',

  async init(core) {
    await loadKaTeX();

    // onBeforeRender: 将非行首 $...$ 内的 \\ 翻倍为 \\\\，
    // 避免 markdown-it 将生成的 inline HTML 中 \\ 转义为 \
    core.hooks.onBeforeRender.add((body) => {
      return body.replace(/(?<![\\$])\$(?!\$)([\s\S]*?)(?<!\\)\$/g, (match, tex, offset) => {
        if (!/\\\\/.test(tex)) return match;
        if (offset === 0 || body[offset - 1] === '\n') return match;
        return '$' + tex.replace(/\\\\/g, '\\\\\\\\') + '$';
      });
    });

    core.hooks.onAfterRender.add((html) => {
      if (!window.katex) return html;

      // 块级：<div class="math-block">TeX内容</div>
      html = html.replace(
        /<div class="math-block">([\s\S]*?)<\/div>/g,
        (_, inner) => `<div class="math-block">${renderTeX(inner.trim(), true)}</div>`
      );

      // 行内：<span class="math-inline">TeX内容</span>
      html = html.replace(
        /<span class="math-inline">([\s\S]*?)<\/span>/g,
        (_, inner) => `<span class="math-inline">${renderTeX(inner.trim(), false)}</span>`
      );

      return html;
    });
  },
};
