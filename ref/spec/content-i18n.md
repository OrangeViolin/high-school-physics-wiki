# 插件 i18n 规范

所有共享引擎插件（`wiki/public/plugins/` 及 `wiki/public/js/`）必须遵守以下约定，确保英文 wiki 不会出现中文界面字符串。

---

## 1. 字符串资源

- **所有** UI 文字必须通过 `core.t(key)` 获取，**禁止**在插件 JS 里硬编码任何语言的 UI 字符串。
- 每个新 key 必须在 `plugins/i18n/strings.js` 中以 `{ zh: '...', en: '...' }` 形式添加。
- key 命名约定：`<插件前缀>_<含义>`，例如 `diff_title`、`want_submitting`。

`strings.js` 结构：

```js
export const STRINGS = {
  want_button: { zh: '⭐ 想要此页面', en: '⭐ Want this page' },
  want_queued: { zh: '✅ 已加入队列', en: '✅ Added to queue' },
  // ...
};
```

使用方式：

```js
// ✅ 正确
const t = k => core.t?.(k) ?? k;
btn.textContent = t('want_button');

// ❌ 禁止
btn.textContent = '⭐ 想要此页面';
```

---

## 2. 传递 t 给辅助函数

插件中的辅助函数如果生成 HTML，必须接收 `t`（或 `core`）作为参数，不能依赖模块级全局变量。

```js
// ✅ 正确：t 作为参数传入
function buildFilterBar(labels, pinyinInitial, t) { ... }

// ❌ 禁止：在 init() 外部访问 core（模块级闭包除外）
let _core;
export default { init(core) { _core = core; } };
```

**注意先后顺序**：`const t = k => core.t?.(k) ?? k;` 必须在所有使用 `t` 的语句之前声明。`const` 存在时间死区（TDZ），`use before declaration` 是静默 bug。

---

## 3. 含变量的字符串

`strings.js` 不支持插值（占位符）。对于含变量的字符串，在插件内用 `core.lang` 条件判断：

```js
// 两种语言格式差异较大时
const countText = core.lang === 'en'
  ? `${n} page${n !== 1 ? 's' : ''}`
  : `共 ${n} 个页面`;

// BCE 年份
const yr = core.lang === 'en' ? `${n} BCE` : `公元前 ${n} 年`;
```

---

## 4. 排序 locale

列表排序使用 `core.lang` 决定 locale，不硬写 `'zh'`：

```js
const locale = core.lang === 'en' ? 'en' : 'zh';
entries.sort((a, b) => a.label.localeCompare(b.label, locale));
```

---

## 5. document.title

所有 `document.title` 赋值必须使用 `core.siteName`，禁止硬编码 wiki 名称：

```js
// ✅ 正确
document.title = `${label} · ${core.siteName}`;

// ❌ 禁止
document.title = `${label} · 人工智能简史 Wiki`;
```

---

## 6. plugins.json 双语字段

`wiki/public/plugins.json` 中每个插件条目必须同时提供：

| 字段 | 说明 |
|------|------|
| `name` | 中文名称 |
| `name_en` | 英文名称 |
| `description_zh` | 中文描述（一句话，末尾加 `。`） |
| `description_en` | 英文描述（一句话） |

`special.js` 的 `renderSpecialPlugins` / `renderSpecialAll` 根据 `core.lang` 自动选择正确字段。

---

## 7. SPECIAL_PAGES 双语描述

`wiki/public/js/special.js` 中 `SPECIAL_PAGES` 数组每项需包含 `desc`（中文）和 `desc_en`（英文）两个字段。

---

## 8. 新插件合并检查清单

合并前逐项确认：

- [ ] 无硬编码中文 / 英文 UI 字符串（`grep "[一-鿿]" index.js` 只应出现注释）
- [ ] 所有 `document.title` 使用 `core.siteName`
- [ ] 所有 `document.getElementById('crumb')` 文字来自 `t()`
- [ ] `strings.js` 新增所有用到的 key（zh + en 双语）
- [ ] `plugins.json` 填写 `name_en` / `description_en`
- [ ] 辅助函数以参数形式接收 `t`，不使用全局变量
- [ ] `const t` 声明在函数体第一行（避免 TDZ）
