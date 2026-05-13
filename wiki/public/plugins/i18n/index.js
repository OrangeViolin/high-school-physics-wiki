/**
 * i18n — 国际化插件
 *
 * 在 core 上挂载：
 *   core.lang              当前语言代码（'zh' | 'en' | ...）
 *   core.t(key)            返回当前语言的翻译字符串；key 不存在时降级至 DEFAULT_LANG，再降级返回 key 本身
 *   core.setLang(lang)     切换语言，持久化到 localStorage，触发页面重渲染
 *
 * 本地配置（local/config/i18n.config.js）：
 *   export const defaultLang = 'zh';   // 'zh' | 'en'
 *
 * 语言优先级：localStorage（用户上次选择）> i18n.config.js（项目默认）> 'zh'（全局兜底）
 */

import { STRINGS, SUPPORTED_LANGS, DEFAULT_LANG } from './strings.js';

export default {
  init(core, localConfig) {
    // ── 确定初始语言 ─────────────────────────────────────────────────────────
    const stored   = core.settings.lang;
    const fromConf = localConfig.defaultLang;
    const lang     = SUPPORTED_LANGS.includes(stored)   ? stored
                   : SUPPORTED_LANGS.includes(fromConf) ? fromConf
                   : DEFAULT_LANG;

    core.lang = lang;

    // ── 翻译函数 ──────────────────────────────────────────────────────────────
    core.t = (key) =>
      STRINGS[core.lang]?.[key] ??
      STRINGS[DEFAULT_LANG]?.[key] ??
      key;

    // ── 切换语言 ──────────────────────────────────────────────────────────────
    core.setLang = (newLang) => {
      if (!SUPPORTED_LANGS.includes(newLang) || newLang === core.lang) return;
      core.lang = newLang;
      core.setSetting('lang', newLang);
      // 触发重渲染：重放当前 hash
      window.dispatchEvent(new HashChangeEvent('hashchange'));
    };

    // ── 注入 topnav 语言选择器 ────────────────────────────────────────────────
    core.hooks.onBoot.tap(() => {
      const panel = document.getElementById('settings-panel');
      if (!panel) return;

      const label = document.createElement('label');
      label.className = 'setting-item';
      label.innerHTML =
        `<span data-i18n="lang_label">${core.t('lang_label')}</span>` +
        `<select id="setting-lang">` +
        SUPPORTED_LANGS.map(l =>
          `<option value="${l}"${l === core.lang ? ' selected' : ''}>${core.t('lang_' + l)}</option>`
        ).join('') +
        `</select>`;
      panel.appendChild(label);

      document.getElementById('setting-lang').addEventListener('change', (e) => {
        core.setLang(e.target.value);
      });
    });
  },
};
