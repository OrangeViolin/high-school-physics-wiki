/**
 * math-array — 将含 \\ 换行的 $...$ 行内公式自动提升为 $$...$$ 块级公式
 *
 * 问题：KaTeX displayMode=false 不支持 \\ 换行。当行内公式包含 array/matrix
 * 等环境时，\\ 不渲染。本插件在 onBeforeRender hook 中检测并提升定界符。
 *
 * 依赖：math 插件 v2.1.0+（提供 \\ 转义保护，需在 math-array 之前执行）
 *
 * Hook: onBeforeRender
 */

const PLUGIN_NAME = 'math-array';

const RE_INLINE_MATH = /(?<![\\$])\$(?!\$)([\s\S]*?)(?<!\\)\$/g;

export default {
  name: PLUGIN_NAME,
  version: '1.0.0',
  description: 'Promote $...$ to $$...$$ when LaTeX contains \\\\ line breaks',

  init(core) {
    core.hooks.onBeforeRender.add((body, ctx) => {
      let count = 0;
      const result = body.replace(RE_INLINE_MATH, (match, tex) => {
        if (/\\\\/.test(tex)) {
          count++;
          return "$$" + tex + "$$";
        }
        return match;
      });
      if (count > 0) {
        console.log(`[math-array] promoted ${count} blocks (page=${ctx?.pid})`);
      }
      return result;
    });
  },
};
